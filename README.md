# LLM Doc Chatbot with Role-Based Access Control

## Overview

A production-ready chatbot application with role-based access control (RBAC), featuring separate interfaces for end-users and technical teams. The system supports multiple user roles with granular permission management and comprehensive compliance/data privacy frameworks.

## Features

### User Roles & Permissions

- **End User**: Basic chatbot interaction
- **Tester**: Testing capabilities and compliance viewing
- **Developer**: Template management and format updates
- **Program Manager**: Policy approval and compliance management
- **Admin**: Full system access

### Core Features

✅ JWT-based authentication with refresh tokens
✅ Role-Based Access Control (RBAC)
✅ Template management system
✅ Compliance framework management
✅ Data privacy policy configuration (GDPR, CCPA)
✅ Audit logging
✅ Responsive React UI
✅ RESTful API with FastAPI
✅ PostgreSQL database

## Architecture

```
llm-doc-chatbot/
├── backend/
│   ├── app.py                 # FastAPI application
│   ├── config.py              # Configuration settings
│   ├── database.py            # Database setup
│   ├── auth/
│   │   ├── roles.py           # Role definitions
│   │   ├── permissions.py     # Permission checks
│   │   └── jwt_handler.py     # JWT management
│   ├── models/
│   │   ├── user.py            # User model
│   │   ├── template.py        # Template model
│   │   └── compliance.py      # Compliance models
│   └── routes/
│       ├── auth.py            # Authentication endpoints
│       ├── chatbot.py         # Chatbot endpoints
│       ├── admin.py           # Admin endpoints
│       └── compliance.py      # Compliance endpoints
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── EndUserChat.jsx        # User chat interface
│   │   │   ├── AdminPanel.jsx         # Admin dashboard
│   │   │   ├── ProtectedRoute.jsx     # Route protection
│   │   │   └── RoleBasedAccess.jsx    # Component-level RBAC
│   │   ├── pages/
│   │   │   ├── Login.jsx
│   │   │   ├── Register.jsx
│   │   │   └── Dashboard.jsx
│   │   ├── store/
│   │   │   └── authStore.js          # Zustand auth store
│   │   ├── api/
│   │   │   └── client.js             # Axios API client
│   │   └── App.jsx
│   ├── package.json
│   └── vite.config.js
├── requirements.txt
└── README.md
```

## Setup & Installation

### Backend Setup

1. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\\Scripts\\activate
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Setup database**
   ```bash
   # Create PostgreSQL database
   createdb llm_chatbot
   ```

4. **Configure environment**
   ```bash
   cp .env.example .env
   # Edit .env with your settings
   ```

5. **Run backend**
   ```bash
   python -m backend.app
   # Or using uvicorn directly:
   uvicorn backend.app:app --reload
   ```

### Frontend Setup

1. **Install dependencies**
   ```bash
   cd frontend
   npm install
   ```

2. **Run development server**
   ```bash
   npm run dev
   ```

3. **Build for production**
   ```bash
   npm run build
   ```

## API Documentation

### Authentication Endpoints

- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login user
- `POST /api/auth/refresh` - Refresh access token

### Chatbot Endpoints

- `POST /api/chatbot/send-message` - Send message to chatbot
- `GET /api/chatbot/history` - Get user's chat history

### Admin Endpoints

- `POST /api/admin/templates` - Create template
- `GET /api/admin/templates` - List templates
- `PUT /api/admin/templates/{id}` - Update template
- `POST /api/admin/templates/{id}/approve` - Approve template

### Compliance Endpoints

- `POST /api/compliance/frameworks` - Create compliance framework
- `GET /api/compliance/frameworks` - List frameworks
- `POST /api/compliance/privacy-policies` - Create privacy policy
- `GET /api/compliance/privacy-policies` - List policies
- `GET /api/compliance/audit-logs` - Get audit logs

## Security Features

- **Password Hashing**: bcrypt password hashing
- **JWT Tokens**: Access and refresh tokens with expiration
- **RBAC**: Fine-grained role-based permissions
- **CORS**: Configurable cross-origin resource sharing
- **Audit Logging**: Track all administrative actions
- **Data Encryption**: Configurable encryption for sensitive data
- **GDPR/CCPA Compliance**: Built-in compliance frameworks

## Deployment

### Backend (Gunicorn + Nginx)

```bash
# Install gunicorn
pip install gunicorn

# Run with gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 backend.app:app
```

### Frontend (Docker)

```dockerfile
FROM node:18-alpine as build
WORKDIR /app
COPY package*.json ./
RUN npm install
COPY . .
RUN npm run build

FROM nginx:alpine
COPY --from=build /app/dist /usr/share/nginx/html
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
```

## Support

For issues and support, please visit: https://github.com/rakdevops/llm-doc-chatbot/issues
