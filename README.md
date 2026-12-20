# CafeSync - Smart Coffee Shop Management System

[Read the case study](docs/case-study.html): what works, what does not, and how it is built.

A comprehensive full-stack web application designed for coffee shop operations management. Built with React.js and TypeScript for the frontend, Firebase Cloud Functions for the backend, and Firebase Firestore for real-time data synchronization.

## Overview

CafeSync streamlines coffee shop operations through intelligent automation, real-time order processing, comprehensive analytics, and data-driven insights. The platform integrates point-of-sale functionality, inventory management, staff performance tracking, and AI-powered recommendations to optimize business operations.

## Quick Links

- **[CAFESYNC_SUMMARY.md](./CAFESYNC_SUMMARY.md)** - Complete feature documentation and functionality overview
- **[SETUP_GUIDE.md](./SETUP_GUIDE.md)** - Comprehensive setup and deployment instructions
- **[TECHNICAL_PRESENTATION.md](./TECHNICAL_PRESENTATION.md)** - Technical documentation for developers

## Features

### Core Functionality

- **Order Management**: Real-time order processing with multi-station coordination (Front Counter, Kitchen, Order Station)
- **Inventory Management**: Automated stock tracking, low stock alerts, and inventory optimization
- **Menu Management**: Complete menu item management with image uploads, pricing, and availability controls
- **Analytics & Reporting**: Period-based analytics (Today, Week, Month) with sales trends and performance metrics
- **Staff Performance**: Comprehensive staff tracking with sales performance, order counts, and efficiency metrics
- **AI-Powered Recommendations**: Data-driven business insights and recommendations with feedback calibration
- **Real-Time Notifications**: Customizable notification system with history tracking
- **Weather Integration**: Weather widget for operational planning

### Technical Features

- **Real-Time Synchronization**: WebSocket-based real-time updates across all stations
- **Period-Based Filtering**: Dynamic data filtering by Today, This Week, or This Month
- **Role-Based Access Control**: Manager, Barista, Cashier, and Kitchen staff roles
- **Theme Support**: Light and dark mode with theme persistence
- **Responsive Design**: Tablet-optimized interface with touch-friendly controls
- **Authentication**: Multiple authentication methods (Email/Password, Google OAuth, Passwordless)

## Technology Stack

### Frontend

- React.js 18.2.0
- TypeScript 4.9.5
- Material-UI (MUI) 5.15.1
- React Router DOM 6.20.1
- Socket.io-client 4.7.4
- Recharts 2.8.0

### Backend

- Node.js 22
- Firebase Functions v2
- Express.js
- Firebase Admin SDK
- Socket.io

### Database & Services

- Firebase Firestore
- Firebase Authentication
- Firebase Hosting
- Firebase Storage
- Google Cloud Run

## Quick Start

### Prerequisites

- Node.js (v16 or higher)
- Python (v3.8 or higher) - Optional, for AI services
- Firebase CLI - Install via: `npm install -g firebase-tools`
- Git

### Installation

1. **Clone the repository**

   ```bash
   git clone https://github.com/Zeref538/CafeSync.git
   cd CafeSync
   ```

2. **Install dependencies**

   ```bash
   npm run install-all
   ```

3. **Set up environment variables**

   - Copy `env.example` to `.env` in the root directory
   - Copy environment template to `client/.env`
   - Configure Firebase credentials (see [SETUP_GUIDE.md](./SETUP_GUIDE.md))

4. **Start development servers**

   ```bash
   npm run dev
   ```

5. **Access the application**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:5000

### Individual Service Start

```bash
npm run server    # Backend server only
npm run client    # Frontend client only
npm run ai        # AI services (optional)
```

## Project Structure

```
CafeSync/
├── client/                 # React frontend application
│   ├── src/
│   │   ├── components/    # Reusable React components
│   │   ├── pages/         # Page components
│   │   ├── contexts/      # React Context providers
│   │   └── utils/         # Utility functions
│   └── public/            # Static assets
├── functions/              # Firebase Cloud Functions (backend)
│   ├── index.js          # Main functions file
│   ├── server.js         # Express wrapper for Cloud Run
│   └── Dockerfile        # Container definition
├── server/                 # Development server (optional)
├── ai-services/           # Python AI services (optional)
├── CAFESYNC_SUMMARY.md    # Feature documentation
├── SETUP_GUIDE.md         # Setup and deployment guide
└── TECHNICAL_PRESENTATION.md # Technical documentation
```

## Documentation

### For Users and Managers

- **[CAFESYNC_SUMMARY.md](./CAFESYNC_SUMMARY.md)** - Complete overview of all features, functionality, and business benefits

### For Developers

- **[SETUP_GUIDE.md](./SETUP_GUIDE.md)** - Detailed setup instructions, Firebase configuration, authentication setup, and deployment guide
- **[TECHNICAL_PRESENTATION.md](./TECHNICAL_PRESENTATION.md)** - Technical architecture, technology stack, code structure, API documentation, and development practices

## Deployment

### Frontend Deployment

```bash
cd client
npm run build
cd ..
firebase deploy --only hosting
```

### Backend Deployment

```bash
firebase deploy --only functions
```

Or using Google Cloud Run directly:

```bash
gcloud run deploy api --source functions --region us-central1 --allow-unauthenticated
```

For detailed deployment instructions, see [SETUP_GUIDE.md](./SETUP_GUIDE.md).

## Production URLs

- **Application**: https://cafesync-3b25a.web.app
- **API Endpoint**: https://api-rr3ogyefda-uc.a.run.app

## Scripts

- `npm run dev` - Start all development servers
- `npm run dev:emulator` - Start with Firebase emulators
- `npm run build` - Build production frontend
- `npm run deploy` - Deploy frontend to Firebase Hosting
- `npm run install-all` - Install all dependencies
- `npm run emulator` - Start Firebase emulators only

## Environment Variables

Key environment variables required:

### Root `.env`

- Firebase project credentials
- Server configuration
- Google OAuth credentials

### `client/.env`

- Firebase client configuration
- API endpoints
- Google OAuth client ID

See `env.example` for template or refer to [SETUP_GUIDE.md](./SETUP_GUIDE.md) for detailed configuration.

## Contributing

This project follows modern development practices:

- TypeScript for type safety
- ESLint for code quality
- Component-based architecture
- Modular function design
- Comprehensive error handling

## License

MIT License - see LICENSE file for details

## Support

For setup and configuration help, refer to:

- **[SETUP_GUIDE.md](./SETUP_GUIDE.md)** - Setup and troubleshooting
- **[CAFESYNC_SUMMARY.md](./CAFESYNC_SUMMARY.md)** - Feature documentation
- **[TECHNICAL_PRESENTATION.md](./TECHNICAL_PRESENTATION.md)** - Technical reference

## Contact

For questions or issues, please create an issue in the GitHub repository.

---

_CafeSync - Streamlining coffee shop operations through intelligent automation and data-driven insights._
