# CryptoCypher Automation System (CCAS)

## Overview

The CryptoCypher Automation System is a Flask-based web application designed as a 64th-century automation platform. It provides both administrative and client interfaces for managing and monitoring external automation services. The system serves as a centralized dashboard for real-time system monitoring, external API integrations, and automation control management.

The application is structured around a three-panel interface (campus layout) with matrix-themed styling, emphasizing a futuristic aesthetic while providing practical functionality for system administration and client data management.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture
- **Template Engine**: Jinja2 templates with Bootstrap 5 for responsive UI
- **Styling**: Custom matrix-themed CSS with green-on-black color scheme and digital rain effects
- **Layout Pattern**: Three-panel campus layout (sidebar navigation, channel tree, main content)
- **JavaScript Architecture**: Modular ES6 classes for real-time data management, matrix effects, and campus navigation
- **Responsive Design**: Mobile-friendly with collapsible navigation panels

### Backend Architecture
- **Framework**: Flask with blueprint-based modular design
- **Application Structure**: Factory pattern for app creation with three main blueprints:
  - Admin Blueprint (`/admin`) - System administration and monitoring
  - Client Blueprint (`/client`) - Client data and external integrations
  - API Blueprint (`/api`) - REST API endpoints for data exchange
- **Configuration Management**: Environment variable-based configuration with missing credential detection
- **Error Handling**: Comprehensive error responses with user-friendly messages for missing configurations

### Service Layer
- **System Monitor Service**: Real-time system metrics using psutil (CPU, memory, disk, network, processes)
- **External API Service**: HTTP client for authenticated requests to external automation services
- **Real-time Updates**: JavaScript-based polling mechanism for live data updates every 5 seconds

### Security and Middleware
- **CORS**: Enabled for API endpoints
- **Proxy Support**: ProxyFix middleware for deployment behind reverse proxies
- **Session Management**: Configurable secret key for session security
- **API Authentication**: Bearer token authentication for external service calls

## External Dependencies

### Required External Services
The system requires configuration of four external API services via environment variables:

1. **Automation API** - Core automation platform controls
   - `AUTOMATION_API_KEY` - Bearer token for authentication
   - `AUTOMATION_API_URL` - Base URL for automation service

2. **Monitoring API** - System monitoring and integration status
   - `MONITORING_API_KEY` - Authentication token
   - `MONITORING_API_URL` - Monitoring service endpoint

3. **System Control API** - System control operations
   - `SYSTEM_CONTROL_API_KEY` - Control API authentication
   - `SYSTEM_CONTROL_API_URL` - Control service base URL

4. **Client API** - Client data management
   - `CLIENT_API_KEY` - Client service authentication
   - `CLIENT_API_URL` - Client data service endpoint

### Python Dependencies
- **Flask** - Web framework and routing
- **Flask-CORS** - Cross-origin resource sharing
- **Werkzeug** - WSGI utilities and middleware
- **psutil** - System and process monitoring
- **requests** - HTTP client for external API calls

### Frontend Dependencies
- **Bootstrap 5** - CSS framework and responsive components
- **Font Awesome 6** - Icon library for UI elements
- **Vanilla JavaScript** - No additional frontend frameworks required

### Deployment Considerations
- Environment variable configuration required before production use
- System designed for containerized deployment (0.0.0.0 bind address)
- Real-time monitoring requires sufficient system permissions for psutil
- External API timeouts set to 30 seconds for reliability