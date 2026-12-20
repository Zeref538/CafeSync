"""Draw the three figures on docs/case-study.html from the committed source files.

    python docs/make_figures.py   ->  docs/img/code.png, docs/img/rules.png, docs/img/audit.png

Everything is counted from files git tracks (git ls-files), so node_modules and
build output are never read. Nothing here is typed in by hand except labels.
"""
import re
import subprocess
from collections import Counter
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "img"

COFFEE, GREY = "#7a4a1f", "#808080"
PAPER, INK, MUTED, GRID = "#ffffff", "#1c1917", "#6b645f", "#e7e5e4"

from matplotlib import font_manager
for f in (ROOT / "docs" / "fonts").glob("*.ttf"):
    font_manager.fontManager.addfont(str(f))

plt.rcParams.update({
    "font.family": "Instrument Sans", "font.size": 11, "text.color": INK,
    "axes.facecolor": PAPER, "figure.facecolor": PAPER, "savefig.facecolor": PAPER,
    "axes.edgecolor": GRID, "axes.labelcolor": MUTED, "axes.spines.top": False,
    "axes.spines.right": False, "axes.spines.left": False, "axes.grid": True,
    "axes.grid.axis": "x", "grid.color": GRID, "grid.linewidth": 0.8,
    "xtick.color": MUTED, "ytick.color": MUTED, "axes.axisbelow": True,
})

# ---- read what git tracks ------------------------------------------------
tracked = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True,
                         check=True).stdout.splitlines()
mods = [p for p in tracked if "node_modules/" in p]
mine = [p for p in tracked if "node_modules/" not in p]


def read(p):
    return (ROOT / p).read_text(encoding="utf-8", errors="replace")


def lines(p):
    return len(read(p).splitlines())


SRC = (".ts", ".tsx", ".js", ".jsx", ".py")
code = [p for p in mine if p.endswith(SRC) and not p.endswith("package-lock.json")]

areas = Counter()
for p in code:
    n = lines(p)
    if p.startswith("client/src/pages/"):
        areas["Screens\n(client pages)"] += n
    elif p.startswith("client/src/"):
        areas["Shared UI, state, utils\n(client)"] += n
    elif p == "functions/index.js":
        areas["functions/index.js\n(the whole API)"] += n
    elif p.startswith("functions/"):
        areas["Other functions files"] += n
    elif p.startswith("server/"):
        areas["Local dev server"] += n
    elif p.startswith("ai-services/"):
        areas["Python AI service"] += n

# ---- recommendation rules: live path vs code behind `if (false && ...)` ----
api = read("functions/index.js")
cut = api.index("if (false && path === '/analytics/recommendations')")
push = re.compile(r"recommendations\.push\(\{\s*type:\s*'(\w+)'")
live = Counter(push.findall(api[:cut]))
dead = Counter(push.findall(api[cut:]))
n_live, n_dead = sum(live.values()), sum(dead.values())

# ---- audit numbers ---------------------------------------------------------
app_tsx = read("client/src/App.tsx")
routes = [(r, c) for r, c in re.findall(r'<Route path="([^"]+)" element=\{<(\w+)', app_tsx) if c != "Navigate"]
roles = re.search(r"role: ((?:'\w+'(?: \| )?)+);", read("client/src/contexts/AuthContext.tsx")).group(1)
n_roles = len(re.findall(r"'\w+'", roles))
flask_routes = len(re.findall(r"@app\.route", read("ai-services/app.py")))
flask_calls = sum(len(re.findall(r"/predict/demand|/optimize/inventory|/analyze/sales", read(p)))
                  for p in mine if p.startswith(("client/src/", "functions/index.js", "server/")))
tests = [p for p in mine if re.search(r"(^|/)(__tests__|tests?)/|\.(test|spec)\.", p)]
client_files = [p for p in mine if p.startswith("client/src/")]
snap = sum(read(p).count("onSnapshot(") for p in client_files if p.endswith((".ts", ".tsx", ".js")))
sock = sum(len(re.findall(r"socket\.on\(", read(p))) for p in client_files if p.endswith((".ts", ".tsx")))
poll = sum(len(re.findall(r"setInterval\(", read(p))) for p in client_files if p.endswith((".ts", ".tsx")))
paymongo = sum(read(p).lower().count("paymongo") for p in mine
               if p.endswith((".ts", ".tsx", ".js", ".py", ".json", ".md")) and "package-lock" not in p)
open_rules = "allow read, write: if true" in read("firestore.rules")
api_lines = lines("functions/index.js")
seeder = "Math.random()" in api[api.index("'/analytics/seed-orders'"):api.index("'/analytics/seed-orders'") + 9000]

FACTS = dict(routes=len(routes), roles=n_roles, live=n_live, dead=n_dead, flask_routes=flask_routes,
             flask_calls=flask_calls, tests=len(tests), onSnapshot=snap, socket_on=sock, setInterval=poll,
             paymongo=paymongo, open_rules=open_rules, tracked=len(tracked), node_modules=len(mods),
             api_lines=api_lines, code_lines=sum(areas.values()))


def head(ax, title, sub):
    ax.set_title(title, loc="left", fontsize=14, fontweight="bold", pad=26)
    ax.text(0, 1.03, sub, transform=ax.transAxes, fontsize=9.5, color=MUTED)


def hbars(ax, labels, vals, colours, fmt="{:,}"):
    y = range(len(labels))[::-1]
    ax.barh(list(y), vals, 0.6, color=colours, edgecolor=PAPER, linewidth=2)
    ax.set_yticks(list(y), labels)
    ax.tick_params(axis="y", length=0)
    top = max(vals)
    for yi, v in zip(y, vals):
        ax.text(v + top * 0.012, yi, fmt.format(v), va="center", fontsize=10.5)
    ax.set_xlim(0, top * 1.14)


def fig_code():
    order = sorted(areas.items(), key=lambda kv: -kv[1])
    fig, ax = plt.subplots(figsize=(11, 4.3))
    fig.subplots_adjust(left=0.24, right=0.97, top=0.78, bottom=0.1)
    cols = [COFFEE if "whole API" in k else GREY for k, _ in order]
    hbars(ax, [k for k, _ in order], [v for _, v in order], cols)
    head(ax, "Where the code lives",
         f"Lines of .ts .tsx .js .jsx .py tracked by git, node_modules excluded ({sum(areas.values()):,} in total)")
    fig.savefig(OUT / "code.png", dpi=150)
    plt.close(fig)


def fig_rules():
    types = sorted(set(live) | set(dead), key=lambda t: -(live[t] + dead[t]))
    fig, ax = plt.subplots(figsize=(11, 4.0))
    fig.subplots_adjust(left=0.2, right=0.97, top=0.76, bottom=0.14)
    y = list(range(len(types)))[::-1]
    ax.barh(y, [live[t] for t in types], 0.6, color=COFFEE, edgecolor=PAPER, linewidth=2, label="runs on every request")
    ax.barh(y, [dead[t] for t in types], 0.6, left=[live[t] for t in types], color=GREY,
            edgecolor=PAPER, linewidth=2, label="older copy behind if (false && ...), never runs")
    ax.set_yticks(y, types)
    ax.tick_params(axis="y", length=0)
    for yi, t in zip(y, types):
        ax.text(live[t] + dead[t] + 0.25, yi, f"{live[t]} + {dead[t]}", va="center", fontsize=10.5)
    ax.set_xlim(0, max(live[t] + dead[t] for t in types) * 1.15)
    ax.set_xlabel("rule blocks that can emit a recommendation")
    ax.legend(frameon=False, loc="lower right", fontsize=9.5)
    head(ax, "Recommendation rules, by type",
         f"{n_live} live rule blocks and {n_dead} dead ones in functions/index.js. Counted by regex on recommendations.push.")
    fig.savefig(OUT / "rules.png", dpi=150)
    plt.close(fig)


def fig_audit():
    rows = [
        ("Screens (routes in App.tsx)", f"{len(routes)} routes, {len({c for _, c in routes})} pages", "Real. Two stations share one page"),
        ("Staff roles in the sign-in code", str(n_roles), "manager, barista, cashier, kitchen"),
        ("Live recommendation rules", str(n_live), "Plain if-statements on order data"),
        ("Flask AI endpoints", str(flask_routes), "Present in ai-services/app.py"),
        ("Calls to those endpoints from the app", str(flask_calls), "The deployed app never calls them"),
        ("Test files", str(len(tests)), "None in the repo"),
        ("Firestore onSnapshot listeners", str(snap), "Not the live-sync mechanism"),
        ("Socket.io listeners (dev server only)", str(sock), "Connect only in development"),
        ("setInterval polls in the client", str(poll), "Periodic refresh, e.g. analytics every 30 s"),
        ("Mentions of PayMongo", str(paymongo), "No payment integration in this repo"),
        ("Firestore rules open to everyone", "yes" if open_rules else "no", "allow read, write: if true"),
        ("Files git tracks inside node_modules", f"{len(mods):,} of {len(tracked):,}", "Listed in .gitignore, tracked anyway"),
    ]
    fig, ax = plt.subplots(figsize=(12.5, 6.4)); ax.axis("off")
    fig.suptitle("What the repository actually contains", fontsize=16, fontweight="bold", y=0.97)
    t = ax.table(cellText=rows, colLabels=["Check (counted from the files)", "Result", "What it means"],
                 loc="center", cellLoc="left", colWidths=[0.36, 0.24, 0.40])
    t.auto_set_font_size(False); t.set_fontsize(11.5); t.scale(1, 1.95)
    for (i, j), cell in t.get_celld().items():
        cell.set_edgecolor(GRID)
        if i == 0:
            cell.set_facecolor("#1c1917"); cell.set_text_props(color="white", fontweight="bold")
        else:
            cell.set_facecolor("#f1e4d4" if j == 1 else "white")
            if j == 1:
                cell.set_text_props(fontweight="bold")
    fig.text(0.5, 0.03, "Counted from git ls-files at the commit this page was built on. "
             "Reproduce: python docs/make_figures.py", ha="center", fontsize=9.5, color=MUTED)
    fig.savefig(OUT / "audit.png", dpi=150, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    fig_code()
    fig_rules()
    fig_audit()
    print("live rules by type:", dict(live), "dead:", dict(dead))
    print("areas:", dict(areas))
    print("facts:", FACTS, "seeder_random:", seeder)
    print(f"wrote code.png, rules.png, audit.png in {OUT}")
