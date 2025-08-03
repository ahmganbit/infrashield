# InfraShield - Infrastructure Monitoring & Payment Processing Platform

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104.1-009688.svg)](https://fastapi.tiangolo.com)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28.1-FF4B4B.svg)](https://streamlit.io)

InfraShield is a comprehensive platform that combines infrastructure monitoring with specialized payment processing capabilities. It provides businesses with real-time monitoring of their infrastructure while supporting multiple payment gateways including cryptocurrency payments through NowPayments and African payment methods through Flutterwave.

## 🚀 Quick Start

### Option 1: Docker Deployment (Recommended)

```bash
# Clone or extract the package
cd infrashield-package

# Copy environment template and configure
cp .env.example .env
# Edit .env with your configuration

# Deploy with Docker
./deploy.sh docker
```

### Option 2: Local Development

```bash
# Clone or extract the package
cd infrashield-package

# Deploy locally
./deploy.sh local
```

After deployment, access:
- **API Documentation**: http://localhost:8000/docs
- **Web Dashboard**: http://localhost:8501
- **Default Login**: Username: `admin`, Password: `admin123`

## 📋 Table of Contents

1. [Features](#-features)
2. [Architecture](#-architecture)
3. [System Requirements](#-system-requirements)
4. [Installation Guide](#-installation-guide)
5. [Configuration](#-configuration)
6. [Deployment Options](#-deployment-options)
7. [API Documentation](#-api-documentation)
8. [Web Dashboard](#-web-dashboard)
9. [Payment Gateway Setup](#-payment-gateway-setup)
10. [Monitoring Setup](#-monitoring-setup)
11. [Security Configuration](#-security-configuration)
12. [Troubleshooting](#-troubleshooting)
13. [Performance Optimization](#-performance-optimization)
14. [Contributing](#-contributing)
15. [License](#-license)

## ✨ Features

### Infrastructure Monitoring
- **Multi-protocol Support**: HTTP/HTTPS, SSH, and Ping monitoring
- **Real-time Monitoring**: Live status updates and response time tracking
- **Security Assessment**: SSL certificate validation and security headers analysis
- **Risk Scoring**: Automated risk calculation based on monitoring results
- **Uptime Tracking**: Comprehensive uptime percentage calculations
- **Alert System**: Configurable alerts for critical infrastructure issues
- **Historical Data**: Long-term monitoring data storage and analysis

### Payment Processing
- **Multi-Gateway Support**: Integration with NowPayments and Flutterwave
- **Cryptocurrency Payments**: Support for 50+ cryptocurrencies via NowPayments
- **African Payment Methods**: Mobile money, USSD, and bank transfers via Flutterwave
- **Subscription Management**: Recurring payment handling and subscription lifecycle management
- **Refund Processing**: Automated refund generation and processing
- **Multi-currency Support**: USD, EUR, GBP, NGN, KES, GHS, and cryptocurrencies
- **Payment Analytics**: Comprehensive payment reporting and analytics

### Security & Compliance
- **JWT Authentication**: Secure token-based authentication system
- **Role-based Access Control**: Granular permission system for different user roles
- **Data Encryption**: Encryption at rest and in transit
- **Audit Logging**: Comprehensive activity logging for compliance
- **HIPAA Compliance**: Healthcare industry compliance features
- **API Rate Limiting**: Protection against abuse and DDoS attacks

### User Interface
- **Web Dashboard**: Intuitive Streamlit-based user interface
- **Real-time Updates**: Live monitoring data and payment status updates
- **Mobile Responsive**: Optimized for all device sizes
- **Dark Mode Support**: Eye-friendly interface for extended use
- **Data Export**: CSV export functionality for reports and analytics
- **Interactive Charts**: Plotly-powered visualizations and analytics

## 🏗️ Architecture

InfraShield follows a microservices architecture pattern with clear separation of concerns:

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Web Dashboard  │    │     API Server   │    │   Payment APIs   │
│   (Streamlit)     │◄──►│   (FastAPI)      │◄──►│ (NowPayments,   │
└─────────────────┘    └─────────────────┘    │  Flutterwave)   │
         │                      │                └─────────────────┘
         │                      │                       │
         ▼                      ▼                       ▼
┌─────────────────────────────────────────────────────────────────────┐
│                     Application Layer                              │
└─────────────────────────────────────────────────────────────────────┘
         │
         ▼
┌─────────────────────────────────────────────────────────────────────┐
│                    Business Logic Layer                             │
│  - Monitoring Service  - Payment Processing  - User Management   │
└─────────────────────────────────────────────────────────────────────┘
         │
         ▼
┌─────────────────────────────────────────────────────────────────────┐
│                      Data Layer                                     │
│                PostgreSQL Database / SQLite                        │
└─────────────────────────────────────────────────────────────────────┘
```

### Component Overview

- **API Service**: FastAPI-based REST API handling all HTTP requests and business logic
- **Web Dashboard**: Streamlit-based user interface providing visualization and interaction
- **Monitoring Service**: Custom infrastructure monitoring with multi-protocol support
- **Payment Service**: Multi-gateway payment processing with subscription management
- **Database Service**: PostgreSQL for production or SQLite for development
- **Authentication Service**: JWT-based authentication with role-based access control

## 💻 System Requirements

### Development Environment
- **Python**: 3.9 or higher
- **pip**: Latest version (comes with Python)
- **Git**: For version control
- **Virtual Environment**: venv or virtualenv
- **Operating System**: Linux, macOS, or Windows

### Production Environment
- **Server**: Linux server (Ubuntu 20.04+ recommended)
- **Database**: PostgreSQL 13+ for production workloads
- **Container Runtime**: Docker 20.10+ and Docker Compose 1.29+
- **SSL Certificate**: For HTTPS in production
- **Memory**: Minimum 2GB RAM, 4GB+ recommended
- **Storage**: Minimum 10GB free space
- **Network**: Stable internet connection for payment gateway integration

### Payment Gateway Requirements
- **NowPayments**: API key from [NowPayments Dashboard](https://nowpayments.io/)
- **Flutterwave**: API keys from [Flutterwave Dashboard](https://flutterwave.com/)
- **Webhook URLs**: Publicly accessible URLs for payment callbacks

## 📦 Installation Guide

### Prerequisites Installation

#### Ubuntu/Debian
```bash
# Update package list
sudo apt update

# Install Python 3.9+
sudo apt install python3 python3-pip python3-venv

# Install PostgreSQL (optional, for production)
sudo apt install postgresql postgresql-contrib

# Install Docker (optional, for containerized deployment)
sudo apt install docker.io docker-compose

# Add user to docker group
sudo usermod -aG docker $USER
newgrp docker
```

#### CentOS/RHEL
```bash
# Install Python 3.9+
sudo yum install python3 python3-pip

# Install PostgreSQL (optional)
sudo yum install postgresql postgresql-server

# Install Docker (optional)
sudo yum install docker docker-compose

# Start and enable Docker
sudo systemctl start docker
sudo systemctl enable docker
```

#### macOS
```bash
# Install Homebrew if not already installed
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install Python
brew install python

# Install PostgreSQL (optional)
brew install postgresql

# Install Docker (optional)
brew install docker docker-compose
```

### Step-by-Step Installation

#### 1. Extract and Navigate to Package
```bash
# Extract the package (if received as archive)
unzip infrashield-package.zip
cd infrashield-package

# Or clone from repository
git clone <repository-url>
cd infrashield
```

#### 2. Environment Configuration
```bash
# Copy environment template
cp .env.example .env

# Edit configuration file
nano .env  # or use your preferred editor
```

#### 3. Database Setup (PostgreSQL)

**For Production with PostgreSQL:**
```bash
# Start PostgreSQL service
sudo service postgresql start

# Create database and user
sudo -u postgres createuser --interactive infrashield
sudo -u postgres createdb infrashield
sudo -u postgres psql -c "ALTER USER infrashield PASSWORD 'your_secure_password';"

# Grant privileges
sudo -u postgres psql -c "GRANT ALL PRIVILEGES ON DATABASE infrashield TO infrashield;"
```

**For Development with SQLite:**
```bash
# Create data directory
mkdir -p data

# SQLite database will be created automatically
# Update .env to use SQLite:
# DATABASE_URL=sqlite:///./data/infrashield.db
```

#### 4. Virtual Environment Setup
```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate  # Linux/macOS
# or
venv\Scripts\activate  # Windows

# Upgrade pip
pip install --upgrade pip

# Install dependencies
pip install -r requirements.txt
```

#### 5. Database Initialization
```bash
# For PostgreSQL, run initialization script
psql -h localhost -U infrashield -d infrashield -f config/init.sql

# For SQLite, the database will be initialized automatically on first run
```

## ⚙️ Configuration

### Environment Variables

The `.env` file contains all configuration options. Here's a detailed explanation of each section:

#### API Configuration
```bash
# API server settings
API_HOST=0.0.0.0          # Listen on all interfaces
API_PORT=8000             # API server port
API_DEBUG=False           # Enable debug mode (development only)
```

#### Database Configuration
```bash
# PostgreSQL (Production)
DATABASE_URL=postgresql://infrashield:password@localhost:5432/infrashield

# SQLite (Development)
DATABASE_URL=sqlite:///./data/infrashield.db

# Database password for Docker Compose
DB_PASSWORD=infrashield_password
```

#### Security Configuration
```bash
# JWT settings
SECRET_KEY=your-secret-key-here  # Generate with: openssl rand -hex 32
ALGORITHM=HS256                  # JWT algorithm
ACCESS_TOKEN_EXPIRE_MINUTES=30   # Token expiration time
```

#### Payment Gateway Configuration
```bash
# NowPayments (Cryptocurrency)
NOWPAYMENTS_API_KEY=your_nowpayments_api_key

# Flutterwave (African Payments)
FLUTTERWAVE_SECRET_KEY=your_flutterwave_secret_key
FLUTTERWAVE_PUBLIC_KEY=your_flutterwave_public_key
```

#### Monitoring Configuration
```bash
# Monitoring settings
DEFAULT_TIMEOUT=5           # Default timeout for monitoring requests
MAX_TIMEOUT=30             # Maximum allowed timeout
MAX_MONITORS_PER_USER=10   # Maximum monitors per user
```

#### Web Dashboard Configuration
```bash
# Web dashboard settings
WEB_HOST=0.0.0.0           # Listen on all interfaces
WEB_PORT=8501              # Web dashboard port
API_BASE_URL=http://localhost:8000  # API server URL
```

### Security Best Practices

#### Secret Key Generation
```bash
# Generate a secure secret key
python3 -c "import secrets; print(secrets.token_urlsafe(32))"

# Or use OpenSSL
openssl rand -hex 32
```

#### Database Security
```bash
# Create strong database password
python3 -c "import secrets; print(secrets.token_urlsafe(16))"

# Set proper PostgreSQL permissions
sudo -u postgres psql -c "REVOKE ALL ON DATABASE infrashield FROM PUBLIC;"
sudo -u postgres psql -c "GRANT CONNECT ON DATABASE infrashield TO infrashield;"
```

#### SSL/TLS Configuration
For production deployments, always use HTTPS:

```bash
# Generate self-signed certificate (development only)
openssl req -x509 -newkey rsa:4096 -keyout key.pem -out cert.pem -days 365 -nodes

# For production, use Let's Encrypt or commercial certificates
```

## 🚀 Deployment Options

### Option 1: Docker Deployment (Recommended)

Docker deployment provides the easiest and most reliable way to deploy InfraShield with all dependencies properly configured.

#### Prerequisites
- Docker 20.10 or higher
- Docker Compose 1.29 or higher
- 4GB+ RAM available
- 10GB+ free disk space

#### Deployment Steps
```bash
# 1. Configure environment
cp .env.example .env
# Edit .env with your settings

# 2. Deploy with Docker
./deploy.sh docker

# 3. Verify deployment
./deploy.sh status

# 4. View logs if needed
./deploy.sh logs
```

#### Docker Services
The Docker deployment includes:
- **API Service**: FastAPI application on port 8000
- **Web Service**: Streamlit dashboard on port 8501
- **Database Service**: PostgreSQL on port 5432
- **Redis Service**: Caching layer on port 6379

#### Docker Management Commands
```bash
# Start services
docker-compose up -d

# Stop services
docker-compose down

# View logs
docker-compose logs -f

# Rebuild services
docker-compose build --no-cache

# Scale API service
docker-compose up -d --scale api=3
```

### Option 2: Local Development Deployment

Local deployment is ideal for development, testing, and small-scale production environments.

#### Deployment Steps
```bash
# 1. Deploy locally
./deploy.sh local

# 2. Check status
./deploy.sh status

# 3. View logs
./deploy.sh logs

# 4. Stop services
./deploy.sh stop
```

#### Manual Local Deployment
If you prefer manual control:

```bash
# 1. Activate virtual environment
source venv/bin/activate

# 2. Set environment variables
export $(cat .env | grep -v '^#' | xargs)

# 3. Start API server
python -m uvicorn src.api.app:app --host 0.0.0.0 --port 8000 &

# 4. Start web dashboard
streamlit run src/web/dashboard.py --server.port 8501 --server.address 0.0.0.0 &
```

### Option 3: Production Deployment

For production environments, additional considerations are required:

#### Reverse Proxy Setup (Nginx)
```nginx
# /etc/nginx/sites-available/infrashield
server {
    listen 80;
    server_name your-domain.com;
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name your-domain.com;

    ssl_certificate /path/to/cert.pem;
    ssl_certificate_key /path/to/key.pem;

    # API proxy
    location /api/ {
        proxy_pass http://localhost:8000/;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    # Web dashboard proxy
    location / {
        proxy_pass http://localhost:8501/;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        
        # WebSocket support for Streamlit
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
    }
}
```

#### Systemd Service Configuration
```ini
# /etc/systemd/system/infrashield-api.service
[Unit]
Description=InfraShield API Service
After=network.target postgresql.service

[Service]
Type=simple
User=infrashield
WorkingDirectory=/opt/infrashield
Environment=PATH=/opt/infrashield/venv/bin
EnvironmentFile=/opt/infrashield/.env
ExecStart=/opt/infrashield/venv/bin/python -m uvicorn src.api.app:app --host 0.0.0.0 --port 8000
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

```ini
# /etc/systemd/system/infrashield-web.service
[Unit]
Description=InfraShield Web Dashboard
After=network.target infrashield-api.service

[Service]
Type=simple
User=infrashield
WorkingDirectory=/opt/infrashield
Environment=PATH=/opt/infrashield/venv/bin
EnvironmentFile=/opt/infrashield/.env
ExecStart=/opt/infrashield/venv/bin/streamlit run src/web/dashboard.py --server.port 8501 --server.address 0.0.0.0
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

#### Service Management
```bash
# Enable and start services
sudo systemctl enable infrashield-api infrashield-web
sudo systemctl start infrashield-api infrashield-web

# Check status
sudo systemctl status infrashield-api infrashield-web

# View logs
sudo journalctl -u infrashield-api -f
sudo journalctl -u infrashield-web -f
```

### Option 4: Cloud Platform Deployment

#### Render.com Deployment
Create `render.yaml` in the project root:

```yaml
services:
  - type: web
    name: infrashield-api
    runtime: docker
    dockerfilePath: ./Dockerfile
    envVars:
      - key: DATABASE_URL
        fromDatabase:
          name: infrashield-db
          property: connectionString
      - key: SECRET_KEY
        generateValue: true
      - key: NOWPAYMENTS_API_KEY
        sync: false
      - key: FLUTTERWAVE_SECRET_KEY
        sync: false

  - type: web
    name: infrashield-web
    runtime: docker
    dockerfilePath: ./Dockerfile.web
    envVars:
      - key: API_BASE_URL
        fromService:
          type: web
          name: infrashield-api
          property: url

databases:
  - name: infrashield-db
    databaseName: infrashield
    user: infrashield
```

#### Heroku Deployment
```bash
# Install Heroku CLI
curl https://cli-assets.heroku.com/install.sh | sh

# Login and create app
heroku login
heroku create infrashield-app

# Add PostgreSQL addon
heroku addons:create heroku-postgresql:hobby-dev

# Set environment variables
heroku config:set SECRET_KEY=$(python3 -c "import secrets; print(secrets.token_urlsafe(32))")
heroku config:set NOWPAYMENTS_API_KEY=your_key
heroku config:set FLUTTERWAVE_SECRET_KEY=your_key

# Deploy
git push heroku main
```

#### AWS Elastic Beanstalk Deployment
```bash
# Install EB CLI
pip install awsebcli

# Initialize application
eb init infrashield

# Create environment
eb create production

# Deploy
eb deploy

# Open application
eb open
```

## 📚 API Documentation

### Authentication

All API endpoints except `/token` and `/health` require authentication using JWT tokens.

#### Obtain Access Token
```bash
curl -X POST "http://localhost:8000/token" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=admin&password=admin123"
```

Response:
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

#### Use Access Token
```bash
curl -X GET "http://localhost:8000/users/me" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### Core Endpoints

#### Health Check
```bash
GET /health
```
Returns system health status and version information.

#### User Management
```bash
# Get current user information
GET /users/me
Authorization: Bearer <token>

# Response
{
  "id": 1,
  "username": "admin",
  "email": "admin@infrashield.com"
}
```

#### Infrastructure Monitoring
```bash
# Monitor a target
POST /monitor
Authorization: Bearer <token>
Content-Type: application/json

{
  "target": "https://example.com",
  "timeout": 5
}

# Response
{
  "target": "https://example.com",
  "status": "online",
  "response_time": 0.245,
  "timestamp": "2024-01-15T10:30:00Z",
  "details": {
    "status_code": 200,
    "headers": {...},
    "ssl_valid": true
  }
}
```

```bash
# Get monitoring history
GET /monitor/history?target=example.com&limit=100
Authorization: Bearer <token>

# Response
[
  {
    "target": "https://example.com",
    "status": "online",
    "response_time": 0.245,
    "timestamp": "2024-01-15T10:30:00Z",
    "details": {...}
  }
]
```

#### Payment Processing
```bash
# Process cryptocurrency payment (NowPayments)
POST /payments/process
Authorization: Bearer <token>
Content-Type: application/json

{
  "gateway": "nowpayments",
  "amount": 0.01,
  "currency": "USD",
  "payment_method": {
    "id": "crypto_payment_1",
    "email": "customer@example.com",
    "cryptocurrency": "BTC"
  }
}

# Response
{
  "payment_id": "pay_1642248600_1",
  "status": "pending",
  "amount": 0.01,
  "currency": "USD",
  "gateway": "nowpayments",
  "payment_url": "https://nowpayments.io/payment/..."
}
```

```bash
# Process African payment (Flutterwave)
POST /payments/process
Authorization: Bearer <token>
Content-Type: application/json

{
  "gateway": "flutterwave",
  "amount": 100.00,
  "currency": "NGN",
  "payment_method": {
    "id": "card_payment_1",
    "email": "customer@example.com",
    "name": "John Doe",
    "payment_options": "card,banktransfer,ussd"
  }
}

# Response
{
  "payment_id": "pay_1642248600_2",
  "status": "pending",
  "amount": 100.00,
  "currency": "NGN",
  "gateway": "flutterwave",
  "payment_url": "https://checkout.flutterwave.com/..."
}
```

```bash
# Get payment history
GET /payments/history?limit=50
Authorization: Bearer <token>

# Response
[
  {
    "payment_id": "pay_1642248600_1",
    "gateway": "nowpayments",
    "amount": 0.01,
    "currency": "USD",
    "status": "completed",
    "created_at": "2024-01-15T10:30:00Z"
  }
]
```

### Error Handling

The API uses standard HTTP status codes and returns detailed error messages:

```json
{
  "detail": "Could not validate credentials",
  "status_code": 401
}
```

Common status codes:
- `200`: Success
- `201`: Created
- `400`: Bad Request
- `401`: Unauthorized
- `403`: Forbidden
- `404`: Not Found
- `422`: Validation Error
- `500`: Internal Server Error

### Rate Limiting

API endpoints are rate-limited to prevent abuse:
- Authentication endpoints: 5 requests per minute
- Monitoring endpoints: 60 requests per minute
- Payment endpoints: 10 requests per minute
- General endpoints: 100 requests per minute

### API Versioning

The API uses URL versioning. Current version is v1:
```
http://localhost:8000/v1/monitor
```

Future versions will be available at:
```
http://localhost:8000/v2/monitor
```



## 🖥️ Web Dashboard

The InfraShield web dashboard provides an intuitive interface for managing infrastructure monitoring and payment processing. Built with Streamlit, it offers real-time updates and comprehensive analytics.

### Dashboard Features

#### Main Dashboard
The main dashboard provides an overview of your entire InfraShield deployment:

- **Metrics Overview**: Key performance indicators including total monitors, online services, average response time, and payment statistics
- **Status Distribution**: Visual representation of service status using pie charts and bar graphs
- **Recent Activity**: Timeline of recent monitoring checks and payment transactions
- **Real-time Updates**: Live data refresh every 30 seconds
- **Interactive Charts**: Plotly-powered visualizations with zoom, pan, and hover capabilities

#### Infrastructure Monitoring Page
Comprehensive monitoring management interface:

- **Quick Monitor**: Add new monitoring targets with customizable timeout settings
- **Target Management**: Support for HTTP/HTTPS URLs, IP addresses, and domain names
- **Real-time Results**: Immediate feedback on monitoring requests with detailed status information
- **Historical Analysis**: Trend analysis with response time charts and uptime calculations
- **Filtering Options**: Filter monitoring history by target, status, and time range
- **Data Export**: Download monitoring data as CSV for external analysis

#### Payment Processing Page
Complete payment management interface:

- **Multi-Gateway Support**: Process payments through NowPayments (cryptocurrency) and Flutterwave (African payments)
- **Payment Forms**: User-friendly forms with validation and real-time feedback
- **Transaction History**: Comprehensive payment history with search and filter capabilities
- **Payment Analytics**: Visual analytics showing payment distribution by gateway and currency
- **Status Tracking**: Real-time payment status updates and completion notifications
- **Refund Management**: Process refunds directly from the dashboard interface

#### User Management
Secure user account management:

- **Profile Management**: Update user information and preferences
- **Security Settings**: Change passwords and manage API keys
- **Session Management**: View active sessions and logout from all devices
- **Audit Logs**: View account activity and security events

### Dashboard Navigation

#### Sidebar Navigation
The sidebar provides quick access to all major sections:

```
🛡️ InfraShield
├── 📊 Dashboard (Overview)
├── 🔍 Infrastructure Monitoring
├── 💳 Payment Processing
├── 📜 History
└── ⚙️ Settings
```

#### User Authentication
Secure login system with session management:

- **JWT-based Authentication**: Secure token-based authentication
- **Session Persistence**: Maintain login state across browser sessions
- **Automatic Logout**: Security timeout after inactivity
- **Password Requirements**: Enforced strong password policies

### Customization Options

#### Theme Configuration
The dashboard supports multiple themes and customization options:

```python
# Custom theme configuration in dashboard.py
st.set_page_config(
    page_title="InfraShield Dashboard",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)
```

#### Dashboard Widgets
Customize dashboard widgets by modifying the dashboard configuration:

```python
# Widget configuration
DASHBOARD_WIDGETS = {
    "metrics": True,
    "charts": True,
    "recent_activity": True,
    "alerts": True
}
```

### Mobile Responsiveness

The dashboard is fully responsive and optimized for mobile devices:

- **Responsive Layout**: Automatic layout adjustment for different screen sizes
- **Touch-friendly Interface**: Optimized for touch interactions on mobile devices
- **Mobile Navigation**: Collapsible sidebar for mobile viewing
- **Performance Optimization**: Optimized loading times for mobile networks

### Data Visualization

#### Chart Types
The dashboard includes various chart types for data visualization:

- **Line Charts**: Response time trends and historical data
- **Bar Charts**: Payment distribution and status comparisons
- **Pie Charts**: Service status distribution and gateway usage
- **Scatter Plots**: Correlation analysis and performance metrics
- **Heatmaps**: Time-based activity patterns and usage analytics

#### Interactive Features
All charts include interactive features:

- **Zoom and Pan**: Detailed examination of specific time periods
- **Hover Information**: Detailed data points on mouse hover
- **Legend Interaction**: Toggle data series visibility
- **Export Options**: Download charts as PNG, SVG, or PDF
- **Real-time Updates**: Automatic chart updates with new data

## 💳 Payment Gateway Setup

InfraShield supports multiple payment gateways to accommodate different geographic regions and payment preferences. This section provides detailed setup instructions for each supported gateway.

### NowPayments Integration (Cryptocurrency)

NowPayments enables cryptocurrency payment processing with support for over 50 cryptocurrencies including Bitcoin, Ethereum, Litecoin, and many others.

#### Account Setup
1. **Create Account**: Visit [NowPayments.io](https://nowpayments.io/) and create an account
2. **Verify Identity**: Complete the KYC (Know Your Customer) verification process
3. **API Access**: Navigate to the API section in your dashboard
4. **Generate API Key**: Create a new API key for InfraShield integration

#### Configuration Steps
```bash
# Add to .env file
NOWPAYMENTS_API_KEY=your_nowpayments_api_key_here

# Test the integration
curl -X GET "https://api.nowpayments.io/v1/status" \
  -H "x-api-key: your_nowpayments_api_key_here"
```

#### Supported Cryptocurrencies
NowPayments supports a wide range of cryptocurrencies:

| Symbol | Name | Network |
|--------|------|---------|
| BTC | Bitcoin | Bitcoin |
| ETH | Ethereum | Ethereum |
| LTC | Litecoin | Litecoin |
| XRP | Ripple | XRP Ledger |
| ADA | Cardano | Cardano |
| DOT | Polkadot | Polkadot |
| USDT | Tether | Multiple |
| USDC | USD Coin | Multiple |
| BNB | Binance Coin | BSC |
| MATIC | Polygon | Polygon |

#### Webhook Configuration
Set up webhooks for real-time payment notifications:

```bash
# Webhook URL format
https://your-domain.com/api/webhooks/nowpayments

# Required webhook events
- payment.waiting
- payment.confirming
- payment.confirmed
- payment.sending
- payment.partially_paid
- payment.finished
- payment.failed
- payment.refunded
```

#### Testing
Use the NowPayments sandbox environment for testing:

```bash
# Sandbox API endpoint
https://api-sandbox.nowpayments.io/v1/

# Test API key (sandbox)
NOWPAYMENTS_API_KEY=sandbox_api_key_here
```

### Flutterwave Integration (African Payments)

Flutterwave provides comprehensive payment solutions for African markets, supporting mobile money, bank transfers, USSD, and card payments.

#### Account Setup
1. **Create Account**: Visit [Flutterwave.com](https://flutterwave.com/) and sign up
2. **Business Verification**: Complete business verification process
3. **API Keys**: Access your dashboard to retrieve API keys
4. **Webhook Setup**: Configure webhook URLs for payment notifications

#### Configuration Steps
```bash
# Add to .env file
FLUTTERWAVE_SECRET_KEY=FLWSECK_TEST-your_secret_key_here
FLUTTERWAVE_PUBLIC_KEY=FLWPUBK_TEST-your_public_key_here

# Test the integration
curl -X GET "https://api.flutterwave.com/v3/banks/NG" \
  -H "Authorization: Bearer FLWSECK_TEST-your_secret_key_here"
```

#### Supported Payment Methods

**Mobile Money**
- MTN Mobile Money (Ghana, Uganda, Rwanda, Cameroon)
- Vodafone Cash (Ghana)
- AirtelTigo Money (Ghana)
- Orange Money (Cameroon)
- Moov Money (Benin)

**Bank Transfers**
- Nigerian banks (Zenith, GTBank, First Bank, etc.)
- Ghanaian banks (GCB Bank, Ecobank, etc.)
- Kenyan banks (Equity Bank, KCB, etc.)
- South African banks (Standard Bank, FNB, etc.)

**USSD Payments**
- GTBank USSD (*737#)
- Zenith Bank USSD (*966#)
- First Bank USSD (*894#)
- UBA USSD (*919#)

**Card Payments**
- Visa and Mastercard
- Verve cards (Nigeria)
- Local debit cards

#### Supported Currencies
Flutterwave supports multiple African currencies:

| Currency | Code | Countries |
|----------|------|-----------|
| Nigerian Naira | NGN | Nigeria |
| Ghanaian Cedi | GHS | Ghana |
| Kenyan Shilling | KES | Kenya |
| South African Rand | ZAR | South Africa |
| Ugandan Shilling | UGX | Uganda |
| Rwandan Franc | RWF | Rwanda |
| Zambian Kwacha | ZMW | Zambia |
| Tanzanian Shilling | TZS | Tanzania |

#### Webhook Configuration
Configure webhooks for real-time payment updates:

```bash
# Webhook URL
https://your-domain.com/api/webhooks/flutterwave

# Webhook events
- charge.completed
- transfer.completed
- charge.failed
```

#### Testing
Use Flutterwave's test environment:

```bash
# Test card numbers
# Successful payment: 4187427415564246
# Insufficient funds: 4187427415564246 (amount > 10000)
# Invalid card: 4187427415564247

# Test bank account
# Account: 0690000031
# Bank: 044 (Access Bank)
```

### Payment Flow Implementation

#### Standard Payment Flow
1. **Payment Initiation**: User initiates payment through dashboard or API
2. **Gateway Selection**: System routes to appropriate gateway based on payment method
3. **Payment Processing**: Gateway processes payment and returns status
4. **Webhook Handling**: System receives real-time updates via webhooks
5. **Status Updates**: Payment status updated in database and user notified
6. **Completion**: Payment marked as completed and services activated

#### Subscription Management
InfraShield supports recurring payments and subscription management:

```python
# Subscription creation example
subscription_data = {
    "plan_id": "premium_monthly",
    "amount": 29.99,
    "currency": "USD",
    "billing_cycle": "monthly",
    "customer": {
        "email": "customer@example.com",
        "name": "John Doe"
    }
}
```

#### Refund Processing
Automated refund processing through both gateways:

```python
# Refund request example
refund_data = {
    "payment_id": "pay_1642248600_1",
    "amount": 29.99,
    "reason": "Customer request"
}
```

### Security Considerations

#### API Key Security
- Store API keys securely using environment variables
- Never commit API keys to version control
- Use different keys for development and production
- Regularly rotate API keys

#### Webhook Security
- Verify webhook signatures to ensure authenticity
- Use HTTPS for all webhook endpoints
- Implement idempotency to handle duplicate webhooks
- Log all webhook events for audit purposes

#### PCI Compliance
- Never store sensitive card data
- Use tokenization for recurring payments
- Implement proper access controls
- Regular security audits and penetration testing

## 🔧 Monitoring Setup

InfraShield's monitoring system provides comprehensive infrastructure monitoring capabilities with support for multiple protocols and advanced alerting features.

### Monitoring Types

#### HTTP/HTTPS Monitoring
Monitor web applications and APIs:

```python
# HTTP monitoring configuration
monitor_config = {
    "target": "https://api.example.com/health",
    "method": "GET",
    "timeout": 10,
    "expected_status": 200,
    "headers": {
        "User-Agent": "InfraShield-Monitor/1.0"
    },
    "ssl_check": True,
    "follow_redirects": True
}
```

**Features:**
- SSL certificate validation
- Response time measurement
- Status code verification
- Header analysis
- Content verification
- Redirect following

#### Ping Monitoring
Monitor server connectivity:

```python
# Ping monitoring configuration
ping_config = {
    "target": "8.8.8.8",
    "count": 4,
    "timeout": 5,
    "packet_size": 64
}
```

**Features:**
- ICMP ping tests
- Packet loss detection
- Round-trip time measurement
- Network latency analysis

#### Port Monitoring
Monitor specific service ports:

```python
# Port monitoring configuration
port_config = {
    "target": "database.example.com",
    "port": 5432,
    "timeout": 10,
    "protocol": "tcp"
}
```

**Features:**
- TCP/UDP port checking
- Service availability verification
- Connection time measurement
- Protocol-specific health checks

#### DNS Monitoring
Monitor DNS resolution:

```python
# DNS monitoring configuration
dns_config = {
    "target": "example.com",
    "record_type": "A",
    "expected_result": "192.168.1.1",
    "dns_server": "8.8.8.8"
}
```

**Features:**
- DNS resolution testing
- Record type verification
- Response time measurement
- DNS server comparison

### Monitoring Configuration

#### Global Settings
Configure global monitoring parameters:

```bash
# Environment variables
DEFAULT_TIMEOUT=5
MAX_TIMEOUT=30
MAX_MONITORS_PER_USER=10
MONITORING_INTERVAL=60
ALERT_THRESHOLD=3
```

#### Per-Monitor Settings
Each monitor can have individual settings:

```python
monitor_settings = {
    "name": "Production API",
    "target": "https://api.production.com",
    "interval": 60,  # seconds
    "timeout": 10,
    "retries": 3,
    "alert_threshold": 2,
    "enabled": True,
    "tags": ["production", "api", "critical"]
}
```

### Alert Configuration

#### Alert Types
InfraShield supports multiple alert types:

- **Email Alerts**: Send notifications via SMTP
- **Webhook Alerts**: HTTP POST to custom endpoints
- **Slack Integration**: Direct Slack channel notifications
- **SMS Alerts**: Text message notifications (via third-party services)

#### Alert Rules
Configure when alerts are triggered:

```python
alert_rules = {
    "down_alert": {
        "condition": "status == 'offline'",
        "threshold": 1,  # failures
        "cooldown": 300  # seconds
    },
    "slow_response": {
        "condition": "response_time > 5.0",
        "threshold": 3,
        "cooldown": 600
    },
    "ssl_expiry": {
        "condition": "ssl_days_remaining < 30",
        "threshold": 1,
        "cooldown": 86400  # daily
    }
}
```

#### Email Alert Setup
Configure SMTP for email alerts:

```bash
# Email configuration
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
SMTP_USERNAME=alerts@yourdomain.com
SMTP_PASSWORD=your_app_password
EMAIL_FROM=InfraShield Alerts <alerts@yourdomain.com>
EMAIL_TO=admin@yourdomain.com,ops@yourdomain.com
```

#### Webhook Alert Setup
Configure webhooks for custom integrations:

```python
webhook_config = {
    "url": "https://hooks.slack.com/services/YOUR/SLACK/WEBHOOK",
    "method": "POST",
    "headers": {
        "Content-Type": "application/json"
    },
    "payload_template": {
        "text": "Alert: {monitor_name} is {status}",
        "channel": "#alerts",
        "username": "InfraShield"
    }
}
```

### Monitoring Dashboard

#### Real-time Monitoring
The monitoring dashboard provides real-time status updates:

- **Status Grid**: Visual grid showing all monitors and their current status
- **Response Time Charts**: Historical response time trends
- **Uptime Statistics**: Uptime percentage calculations
- **Alert History**: Recent alerts and their resolution status

#### Historical Analysis
Comprehensive historical data analysis:

- **Trend Analysis**: Long-term performance trends
- **Availability Reports**: Detailed uptime/downtime reports
- **Performance Metrics**: Response time percentiles and statistics
- **Incident Timeline**: Chronological view of all incidents

### Advanced Monitoring Features

#### Multi-location Monitoring
Monitor from multiple geographic locations:

```python
locations = [
    {"name": "US East", "endpoint": "us-east.monitors.infrashield.com"},
    {"name": "EU West", "endpoint": "eu-west.monitors.infrashield.com"},
    {"name": "Asia Pacific", "endpoint": "ap.monitors.infrashield.com"}
]
```

#### Custom Headers and Authentication
Support for authenticated endpoints:

```python
auth_config = {
    "type": "bearer_token",
    "token": "your_api_token",
    "headers": {
        "Authorization": "Bearer {token}",
        "X-API-Key": "your_api_key"
    }
}
```

#### Content Verification
Verify response content:

```python
content_checks = {
    "contains": ["success", "healthy"],
    "not_contains": ["error", "failed"],
    "regex": r"status.*ok",
    "json_path": "$.status",
    "expected_value": "healthy"
}
```

## 🔒 Security Configuration

Security is a critical aspect of InfraShield deployment. This section covers comprehensive security configuration and best practices.

### Authentication Security

#### JWT Configuration
Secure JWT token configuration:

```bash
# Strong secret key (32+ characters)
SECRET_KEY=$(python3 -c "import secrets; print(secrets.token_urlsafe(32))")

# Secure algorithm
ALGORITHM=HS256

# Reasonable token expiration
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

#### Password Security
Implement strong password policies:

```python
password_policy = {
    "min_length": 12,
    "require_uppercase": True,
    "require_lowercase": True,
    "require_numbers": True,
    "require_special_chars": True,
    "prevent_common_passwords": True,
    "password_history": 5
}
```

#### Multi-Factor Authentication (MFA)
Enable MFA for enhanced security:

```python
mfa_config = {
    "enabled": True,
    "methods": ["totp", "sms", "email"],
    "backup_codes": True,
    "grace_period": 300  # seconds
}
```

### Database Security

#### Connection Security
Secure database connections:

```bash
# Use SSL connections
DATABASE_URL=postgresql://user:pass@host:5432/db?sslmode=require

# Connection pooling
DB_POOL_SIZE=10
DB_MAX_OVERFLOW=20
DB_POOL_TIMEOUT=30
```

#### Data Encryption
Encrypt sensitive data at rest:

```python
encryption_config = {
    "algorithm": "AES-256-GCM",
    "key_rotation": True,
    "rotation_interval": 90,  # days
    "backup_encryption": True
}
```

#### Database Access Control
Implement proper database access controls:

```sql
-- Create restricted database user
CREATE USER infrashield_app WITH PASSWORD 'secure_password';

-- Grant minimal required permissions
GRANT CONNECT ON DATABASE infrashield TO infrashield_app;
GRANT USAGE ON SCHEMA public TO infrashield_app;
GRANT SELECT, INSERT, UPDATE, DELETE ON ALL TABLES IN SCHEMA public TO infrashield_app;
GRANT USAGE ON ALL SEQUENCES IN SCHEMA public TO infrashield_app;

-- Revoke dangerous permissions
REVOKE CREATE ON SCHEMA public FROM infrashield_app;
REVOKE ALL ON pg_user FROM infrashield_app;
```

### Network Security

#### HTTPS Configuration
Always use HTTPS in production:

```nginx
# Nginx SSL configuration
ssl_protocols TLSv1.2 TLSv1.3;
ssl_ciphers ECDHE-RSA-AES256-GCM-SHA512:DHE-RSA-AES256-GCM-SHA512:ECDHE-RSA-AES256-GCM-SHA384:DHE-RSA-AES256-GCM-SHA384;
ssl_prefer_server_ciphers off;
ssl_session_cache shared:SSL:10m;
ssl_session_timeout 10m;

# Security headers
add_header Strict-Transport-Security "max-age=31536000; includeSubDomains" always;
add_header X-Content-Type-Options nosniff;
add_header X-Frame-Options DENY;
add_header X-XSS-Protection "1; mode=block";
add_header Referrer-Policy "strict-origin-when-cross-origin";
```

#### Firewall Configuration
Configure firewall rules:

```bash
# UFW firewall rules
sudo ufw default deny incoming
sudo ufw default allow outgoing
sudo ufw allow ssh
sudo ufw allow 80/tcp
sudo ufw allow 443/tcp
sudo ufw enable

# Fail2ban for intrusion prevention
sudo apt install fail2ban
sudo systemctl enable fail2ban
```

#### Rate Limiting
Implement rate limiting to prevent abuse:

```python
rate_limits = {
    "auth_endpoints": "5/minute",
    "api_endpoints": "100/minute",
    "payment_endpoints": "10/minute",
    "monitoring_endpoints": "60/minute"
}
```

### Application Security

#### Input Validation
Implement comprehensive input validation:

```python
validation_rules = {
    "email": r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$",
    "url": r"^https?://[^\s/$.?#].[^\s]*$",
    "ip_address": r"^(?:[0-9]{1,3}\.){3}[0-9]{1,3}$",
    "domain": r"^[a-zA-Z0-9]([a-zA-Z0-9\-]{0,61}[a-zA-Z0-9])?(\.[a-zA-Z0-9]([a-zA-Z0-9\-]{0,61}[a-zA-Z0-9])?)*$"
}
```

#### SQL Injection Prevention
Use parameterized queries and ORM:

```python
# Good: Parameterized query
cursor.execute("SELECT * FROM users WHERE username = %s", (username,))

# Bad: String concatenation
cursor.execute(f"SELECT * FROM users WHERE username = '{username}'")
```

#### Cross-Site Scripting (XSS) Prevention
Implement XSS protection:

```python
# Content Security Policy
csp_header = "default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'"

# Input sanitization
import bleach
clean_input = bleach.clean(user_input, tags=[], strip=True)
```

### API Security

#### API Key Management
Secure API key handling:

```python
api_key_config = {
    "rotation_enabled": True,
    "rotation_interval": 90,  # days
    "key_length": 32,
    "rate_limiting": True,
    "ip_whitelisting": True
}
```

#### Request Signing
Implement request signing for sensitive operations:

```python
import hmac
import hashlib

def sign_request(payload, secret_key):
    signature = hmac.new(
        secret_key.encode(),
        payload.encode(),
        hashlib.sha256
    ).hexdigest()
    return signature
```

#### CORS Configuration
Properly configure CORS:

```python
cors_config = {
    "allow_origins": ["https://yourdomain.com"],
    "allow_methods": ["GET", "POST", "PUT", "DELETE"],
    "allow_headers": ["Authorization", "Content-Type"],
    "allow_credentials": True,
    "max_age": 3600
}
```

### Monitoring and Logging

#### Security Logging
Implement comprehensive security logging:

```python
security_events = [
    "authentication_success",
    "authentication_failure",
    "authorization_failure",
    "password_change",
    "account_lockout",
    "suspicious_activity",
    "data_access",
    "configuration_change"
]
```

#### Log Analysis
Set up log analysis and alerting:

```bash
# Logrotate configuration
/var/log/infrashield/*.log {
    daily
    missingok
    rotate 30
    compress
    delaycompress
    notifempty
    create 644 infrashield infrashield
}
```

#### Intrusion Detection
Monitor for security threats:

```python
intrusion_detection = {
    "failed_login_threshold": 5,
    "suspicious_ip_monitoring": True,
    "unusual_activity_detection": True,
    "automated_response": True
}
```

### Compliance and Auditing

#### GDPR Compliance
Implement GDPR requirements:

```python
gdpr_config = {
    "data_retention_period": 365,  # days
    "right_to_erasure": True,
    "data_portability": True,
    "consent_management": True,
    "privacy_by_design": True
}
```

#### Audit Trail
Maintain comprehensive audit trails:

```python
audit_events = {
    "user_actions": True,
    "data_changes": True,
    "system_changes": True,
    "access_logs": True,
    "retention_period": 2555  # days (7 years)
}
```

#### Security Assessments
Regular security assessments:

```bash
# Automated security scanning
pip install safety bandit
safety check
bandit -r src/

# Dependency vulnerability scanning
pip-audit

# Container security scanning
docker run --rm -v /var/run/docker.sock:/var/run/docker.sock \
  aquasec/trivy image infrashield:latest
```


## 🔧 Troubleshooting

This section provides solutions to common issues you might encounter when deploying and running InfraShield.

### Installation Issues

#### Python Version Compatibility
**Problem**: `ModuleNotFoundError` or compatibility issues
```bash
# Check Python version
python3 --version

# Solution: Install Python 3.9+
# Ubuntu/Debian
sudo apt update
sudo apt install python3.9 python3.9-venv python3.9-dev

# CentOS/RHEL
sudo yum install python39 python39-devel

# macOS
brew install python@3.9
```

#### Virtual Environment Issues
**Problem**: Virtual environment creation fails
```bash
# Solution: Install venv module
sudo apt install python3-venv  # Ubuntu/Debian
sudo yum install python3-venv  # CentOS/RHEL

# Alternative: Use virtualenv
pip install virtualenv
virtualenv venv
```

#### Dependency Installation Failures
**Problem**: `pip install` fails for certain packages
```bash
# Common solutions:

# 1. Upgrade pip
pip install --upgrade pip

# 2. Install system dependencies
sudo apt install build-essential python3-dev libpq-dev  # Ubuntu/Debian
sudo yum groupinstall "Development Tools" python3-devel postgresql-devel  # CentOS/RHEL

# 3. Use binary packages
pip install psycopg2-binary instead of psycopg2

# 4. Clear pip cache
pip cache purge
```

### Database Issues

#### PostgreSQL Connection Problems
**Problem**: `psycopg2.OperationalError: could not connect to server`
```bash
# Check PostgreSQL status
sudo systemctl status postgresql

# Start PostgreSQL if not running
sudo systemctl start postgresql

# Check if PostgreSQL is listening
sudo netstat -tlnp | grep 5432

# Test connection
psql -h localhost -U infrashield -d infrashield

# Common solutions:
# 1. Check pg_hba.conf authentication settings
sudo nano /etc/postgresql/13/main/pg_hba.conf

# 2. Check postgresql.conf listen addresses
sudo nano /etc/postgresql/13/main/postgresql.conf
# Ensure: listen_addresses = 'localhost'

# 3. Restart PostgreSQL after changes
sudo systemctl restart postgresql
```

#### Database Permission Issues
**Problem**: Permission denied errors
```sql
-- Grant proper permissions
GRANT ALL PRIVILEGES ON DATABASE infrashield TO infrashield;
GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA public TO infrashield;
GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA public TO infrashield;

-- Check current permissions
\dp  -- in psql
```

#### SQLite Issues
**Problem**: SQLite database locked or permission errors
```bash
# Check file permissions
ls -la data/infrashield.db

# Fix permissions
chmod 664 data/infrashield.db
chown infrashield:infrashield data/infrashield.db

# Check for lock files
ls -la data/*.db-*
rm data/infrashield.db-wal data/infrashield.db-shm  # if safe to do so
```

### Docker Issues

#### Docker Build Failures
**Problem**: Docker build fails with dependency errors
```bash
# Clear Docker cache
docker system prune -a

# Build with no cache
docker-compose build --no-cache

# Check Docker logs
docker-compose logs api
docker-compose logs web

# Common solutions:
# 1. Update base image
# 2. Check Dockerfile syntax
# 3. Verify requirements.txt
```

#### Container Startup Issues
**Problem**: Containers exit immediately or fail health checks
```bash
# Check container logs
docker-compose logs -f api
docker-compose logs -f web

# Check container status
docker-compose ps

# Debug container interactively
docker-compose run --rm api bash

# Common issues:
# 1. Environment variables not set
# 2. Database connection failures
# 3. Port conflicts
```

#### Docker Compose Network Issues
**Problem**: Services cannot communicate
```bash
# Check network configuration
docker network ls
docker network inspect infrashield_default

# Restart Docker Compose
docker-compose down
docker-compose up -d

# Check service discovery
docker-compose exec api ping db
docker-compose exec web ping api
```

### API Issues

#### Authentication Failures
**Problem**: `401 Unauthorized` errors
```bash
# Check token generation
curl -X POST "http://localhost:8000/token" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=admin&password=admin123"

# Verify token usage
curl -X GET "http://localhost:8000/users/me" \
  -H "Authorization: Bearer YOUR_TOKEN"

# Common solutions:
# 1. Check username/password
# 2. Verify SECRET_KEY configuration
# 3. Check token expiration
# 4. Ensure proper Authorization header format
```

#### API Server Not Starting
**Problem**: API server fails to start
```bash
# Check logs
tail -f logs/api.log

# Check port availability
sudo netstat -tlnp | grep 8000

# Kill conflicting processes
sudo lsof -ti:8000 | xargs kill -9

# Start manually for debugging
source venv/bin/activate
python -m uvicorn src.api.app:app --host 0.0.0.0 --port 8000 --reload
```

#### CORS Issues
**Problem**: Cross-origin request blocked
```python
# Verify CORS configuration in src/api/app.py
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For development only
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# For production, specify exact origins:
allow_origins=["https://yourdomain.com"]
```

### Web Dashboard Issues

#### Streamlit Not Loading
**Problem**: Web dashboard shows blank page or errors
```bash
# Check Streamlit logs
tail -f logs/web.log

# Check if Streamlit is running
curl -f http://localhost:8501/_stcore/health

# Start manually for debugging
source venv/bin/activate
streamlit run src/web/dashboard.py --server.port 8501 --server.address 0.0.0.0

# Common solutions:
# 1. Check API_BASE_URL configuration
# 2. Verify API server is running
# 3. Check browser console for JavaScript errors
```

#### Dashboard Connection Issues
**Problem**: Dashboard cannot connect to API
```bash
# Check API connectivity from dashboard container
docker-compose exec web curl -f http://api:8000/health

# Verify environment variables
docker-compose exec web env | grep API_BASE_URL

# Check network connectivity
docker-compose exec web ping api
```

### Payment Gateway Issues

#### NowPayments Integration Problems
**Problem**: Cryptocurrency payments failing
```bash
# Test API connectivity
curl -X GET "https://api.nowpayments.io/v1/status" \
  -H "x-api-key: YOUR_API_KEY"

# Check API key validity
curl -X GET "https://api.nowpayments.io/v1/auth" \
  -H "x-api-key: YOUR_API_KEY"

# Common solutions:
# 1. Verify API key is correct
# 2. Check account status and limits
# 3. Ensure proper webhook configuration
# 4. Verify supported currencies
```

#### Flutterwave Integration Problems
**Problem**: African payments not working
```bash
# Test API connectivity
curl -X GET "https://api.flutterwave.com/v3/banks/NG" \
  -H "Authorization: Bearer YOUR_SECRET_KEY"

# Verify account status
curl -X GET "https://api.flutterwave.com/v3/account/resolve" \
  -H "Authorization: Bearer YOUR_SECRET_KEY"

# Common solutions:
# 1. Complete business verification
# 2. Check API key permissions
# 3. Verify webhook URLs
# 4. Ensure proper currency support
```

### Monitoring Issues

#### Monitoring Targets Not Responding
**Problem**: All monitors showing offline
```bash
# Test network connectivity
ping google.com
curl -I https://google.com

# Check DNS resolution
nslookup google.com
dig google.com

# Test from container
docker-compose exec api ping google.com
docker-compose exec api curl -I https://google.com

# Common solutions:
# 1. Check firewall rules
# 2. Verify DNS configuration
# 3. Check proxy settings
# 4. Verify timeout settings
```

#### SSL Certificate Validation Errors
**Problem**: SSL validation failures for HTTPS targets
```bash
# Test SSL certificate
openssl s_client -connect example.com:443 -servername example.com

# Check certificate expiration
echo | openssl s_client -connect example.com:443 2>/dev/null | openssl x509 -noout -dates

# Common solutions:
# 1. Update CA certificates
# 2. Check system time
# 3. Verify certificate chain
# 4. Disable SSL verification for testing (not recommended for production)
```

### Performance Issues

#### Slow API Response Times
**Problem**: API endpoints responding slowly
```bash
# Check system resources
top
htop
free -h
df -h

# Check database performance
# PostgreSQL
SELECT * FROM pg_stat_activity;
SELECT * FROM pg_stat_user_tables;

# SQLite
.timer on
.explain query plan SELECT * FROM monitoring_results LIMIT 10;

# Common solutions:
# 1. Add database indexes
# 2. Optimize queries
# 3. Increase system resources
# 4. Implement caching
```

#### High Memory Usage
**Problem**: Application consuming too much memory
```bash
# Monitor memory usage
docker stats
ps aux --sort=-%mem | head

# Check for memory leaks
# Python memory profiling
pip install memory-profiler
python -m memory_profiler src/api/app.py

# Common solutions:
# 1. Optimize database queries
# 2. Implement pagination
# 3. Add memory limits to containers
# 4. Use connection pooling
```

### Log Analysis

#### Enabling Debug Logging
```python
# Add to .env file
LOG_LEVEL=DEBUG

# Or modify logging configuration
import logging
logging.basicConfig(level=logging.DEBUG)
```

#### Common Log Patterns
```bash
# API authentication errors
grep "401\|Unauthorized" logs/api.log

# Database connection errors
grep "psycopg2\|database\|connection" logs/api.log

# Payment processing errors
grep "payment\|gateway\|nowpayments\|flutterwave" logs/api.log

# Monitoring errors
grep "monitor\|timeout\|connection" logs/api.log
```

### Recovery Procedures

#### Database Recovery
```bash
# Backup current database
pg_dump infrashield > backup_$(date +%Y%m%d).sql

# Restore from backup
psql infrashield < backup_20240115.sql

# Reset to initial state
psql infrashield < config/init.sql
```

#### Configuration Reset
```bash
# Reset to default configuration
cp .env.example .env

# Regenerate secret key
python3 -c "import secrets; print(secrets.token_urlsafe(32))"

# Reset database
rm data/infrashield.db  # SQLite only
```

#### Service Recovery
```bash
# Restart all services
./deploy.sh stop
./deploy.sh docker  # or ./deploy.sh local

# Force container recreation
docker-compose down -v
docker-compose up -d --force-recreate
```

## ⚡ Performance Optimization

Optimizing InfraShield for production workloads requires attention to multiple areas including database performance, application optimization, and infrastructure scaling.

### Database Optimization

#### PostgreSQL Performance Tuning
```sql
-- Add indexes for frequently queried columns
CREATE INDEX CONCURRENTLY idx_monitoring_results_user_timestamp 
ON monitoring_results(user_id, timestamp DESC);

CREATE INDEX CONCURRENTLY idx_monitoring_results_target_status 
ON monitoring_results(target, status);

CREATE INDEX CONCURRENTLY idx_payments_user_status 
ON payments(user_id, status);

CREATE INDEX CONCURRENTLY idx_payments_gateway_created 
ON payments(gateway, created_at DESC);

-- Analyze table statistics
ANALYZE monitoring_results;
ANALYZE payments;
ANALYZE users;

-- Check index usage
SELECT schemaname, tablename, indexname, idx_scan, idx_tup_read, idx_tup_fetch
FROM pg_stat_user_indexes
ORDER BY idx_scan DESC;
```

#### PostgreSQL Configuration
```bash
# /etc/postgresql/13/main/postgresql.conf

# Memory settings
shared_buffers = 256MB                  # 25% of RAM
effective_cache_size = 1GB              # 75% of RAM
work_mem = 4MB                          # Per connection
maintenance_work_mem = 64MB

# Connection settings
max_connections = 100
shared_preload_libraries = 'pg_stat_statements'

# Checkpoint settings
checkpoint_completion_target = 0.9
wal_buffers = 16MB
default_statistics_target = 100

# Query optimization
random_page_cost = 1.1                  # For SSD storage
effective_io_concurrency = 200          # For SSD storage
```

#### Query Optimization
```python
# Use pagination for large datasets
def get_monitoring_history(user_id, page=1, per_page=50):
    offset = (page - 1) * per_page
    query = """
        SELECT target, status, response_time, timestamp, details
        FROM monitoring_results
        WHERE user_id = %s
        ORDER BY timestamp DESC
        LIMIT %s OFFSET %s
    """
    return execute_query(query, (user_id, per_page, offset))

# Use connection pooling
from sqlalchemy import create_engine
from sqlalchemy.pool import QueuePool

engine = create_engine(
    DATABASE_URL,
    poolclass=QueuePool,
    pool_size=10,
    max_overflow=20,
    pool_pre_ping=True,
    pool_recycle=3600
)
```

#### Database Maintenance
```bash
# Automated maintenance script
#!/bin/bash
# /opt/infrashield/scripts/db_maintenance.sh

# Vacuum and analyze
psql -d infrashield -c "VACUUM ANALYZE;"

# Reindex if needed
psql -d infrashield -c "REINDEX DATABASE infrashield;"

# Update statistics
psql -d infrashield -c "ANALYZE;"

# Check for bloat
psql -d infrashield -f /opt/infrashield/scripts/check_bloat.sql

# Cron job: 0 2 * * 0 /opt/infrashield/scripts/db_maintenance.sh
```

### Application Performance

#### FastAPI Optimization
```python
# Enable response caching
from fastapi_cache import FastAPICache
from fastapi_cache.backends.redis import RedisBackend

@app.on_event("startup")
async def startup():
    redis = aioredis.from_url("redis://localhost:6379")
    FastAPICache.init(RedisBackend(redis), prefix="infrashield-cache")

# Cache expensive operations
from fastapi_cache.decorator import cache

@app.get("/monitor/stats")
@cache(expire=300)  # 5 minutes
async def get_monitoring_stats():
    # Expensive aggregation query
    return calculate_stats()

# Use async database operations
import asyncpg

async def get_monitoring_data_async(user_id: int):
    conn = await asyncpg.connect(DATABASE_URL)
    try:
        rows = await conn.fetch(
            "SELECT * FROM monitoring_results WHERE user_id = $1 ORDER BY timestamp DESC LIMIT 100",
            user_id
        )
        return [dict(row) for row in rows]
    finally:
        await conn.close()
```

#### Memory Management
```python
# Implement pagination for large datasets
from typing import Optional

class PaginationParams:
    def __init__(self, page: int = 1, size: int = 50):
        self.page = max(1, page)
        self.size = min(100, max(1, size))  # Limit max size
        self.offset = (self.page - 1) * self.size

# Use generators for large data processing
def process_monitoring_data():
    for batch in get_data_in_batches(batch_size=1000):
        yield process_batch(batch)

# Implement proper cleanup
import gc
import weakref

class ResourceManager:
    def __init__(self):
        self._resources = weakref.WeakSet()
    
    def cleanup(self):
        for resource in self._resources:
            resource.close()
        gc.collect()
```

#### Caching Strategy
```python
# Redis caching implementation
import redis
import json
from functools import wraps

redis_client = redis.Redis(host='localhost', port=6379, db=0)

def cache_result(expiration=300):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            # Create cache key
            cache_key = f"{func.__name__}:{hash(str(args) + str(kwargs))}"
            
            # Try to get from cache
            cached_result = redis_client.get(cache_key)
            if cached_result:
                return json.loads(cached_result)
            
            # Execute function and cache result
            result = func(*args, **kwargs)
            redis_client.setex(cache_key, expiration, json.dumps(result))
            return result
        return wrapper
    return decorator

# Cache monitoring results
@cache_result(expiration=60)
def get_monitoring_summary(user_id):
    # Expensive aggregation
    return calculate_monitoring_summary(user_id)
```

### Infrastructure Scaling

#### Horizontal Scaling
```yaml
# docker-compose.scale.yml
version: '3.8'

services:
  api:
    build: .
    deploy:
      replicas: 3
    environment:
      - DATABASE_URL=postgresql://infrashield:password@db:5432/infrashield
    depends_on:
      - db
      - redis

  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf
    depends_on:
      - api
```

#### Load Balancer Configuration
```nginx
# nginx.conf
upstream api_backend {
    least_conn;
    server api_1:8000 max_fails=3 fail_timeout=30s;
    server api_2:8000 max_fails=3 fail_timeout=30s;
    server api_3:8000 max_fails=3 fail_timeout=30s;
}

server {
    listen 80;
    
    location /api/ {
        proxy_pass http://api_backend/;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        
        # Health check
        proxy_next_upstream error timeout invalid_header http_500 http_502 http_503;
        proxy_connect_timeout 5s;
        proxy_send_timeout 10s;
        proxy_read_timeout 10s;
    }
}
```

#### Auto-scaling with Docker Swarm
```bash
# Initialize Docker Swarm
docker swarm init

# Deploy stack with auto-scaling
docker stack deploy -c docker-compose.swarm.yml infrashield

# Scale services
docker service scale infrashield_api=5
docker service scale infrashield_web=3

# Monitor services
docker service ls
docker service ps infrashield_api
```

#### Kubernetes Deployment
```yaml
# k8s/deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: infrashield-api
spec:
  replicas: 3
  selector:
    matchLabels:
      app: infrashield-api
  template:
    metadata:
      labels:
        app: infrashield-api
    spec:
      containers:
      - name: api
        image: infrashield:latest
        ports:
        - containerPort: 8000
        env:
        - name: DATABASE_URL
          valueFrom:
            secretKeyRef:
              name: infrashield-secrets
              key: database-url
        resources:
          requests:
            memory: "256Mi"
            cpu: "250m"
          limits:
            memory: "512Mi"
            cpu: "500m"
        livenessProbe:
          httpGet:
            path: /health
            port: 8000
          initialDelaySeconds: 30
          periodSeconds: 10
        readinessProbe:
          httpGet:
            path: /health
            port: 8000
          initialDelaySeconds: 5
          periodSeconds: 5

---
apiVersion: v1
kind: Service
metadata:
  name: infrashield-api-service
spec:
  selector:
    app: infrashield-api
  ports:
  - port: 80
    targetPort: 8000
  type: LoadBalancer

---
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: infrashield-api-hpa
spec:
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: infrashield-api
  minReplicas: 2
  maxReplicas: 10
  metrics:
  - type: Resource
    resource:
      name: cpu
      target:
        type: Utilization
        averageUtilization: 70
  - type: Resource
    resource:
      name: memory
      target:
        type: Utilization
        averageUtilization: 80
```

### Monitoring and Alerting Performance

#### Efficient Monitoring Implementation
```python
# Asynchronous monitoring
import asyncio
import aiohttp
from concurrent.futures import ThreadPoolExecutor

class AsyncMonitor:
    def __init__(self, max_workers=10):
        self.session = None
        self.executor = ThreadPoolExecutor(max_workers=max_workers)
    
    async def __aenter__(self):
        self.session = aiohttp.ClientSession(
            timeout=aiohttp.ClientTimeout(total=30),
            connector=aiohttp.TCPConnector(limit=100)
        )
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        await self.session.close()
        self.executor.shutdown(wait=True)
    
    async def monitor_target(self, target, timeout=5):
        try:
            async with self.session.get(target, timeout=timeout) as response:
                return {
                    "target": target,
                    "status": "online" if response.status == 200 else "warning",
                    "response_time": response.headers.get("X-Response-Time"),
                    "status_code": response.status
                }
        except Exception as e:
            return {
                "target": target,
                "status": "offline",
                "error": str(e)
            }
    
    async def monitor_multiple(self, targets):
        tasks = [self.monitor_target(target) for target in targets]
        return await asyncio.gather(*tasks, return_exceptions=True)

# Batch monitoring execution
async def run_monitoring_batch():
    targets = get_monitoring_targets()
    
    async with AsyncMonitor() as monitor:
        results = await monitor.monitor_multiple(targets)
        await store_monitoring_results(results)
```

#### Performance Metrics Collection
```python
# Application metrics
from prometheus_client import Counter, Histogram, Gauge, start_http_server

# Metrics definitions
REQUEST_COUNT = Counter('infrashield_requests_total', 'Total requests', ['method', 'endpoint'])
REQUEST_LATENCY = Histogram('infrashield_request_duration_seconds', 'Request latency')
ACTIVE_MONITORS = Gauge('infrashield_active_monitors', 'Number of active monitors')
PAYMENT_PROCESSING_TIME = Histogram('infrashield_payment_duration_seconds', 'Payment processing time')

# Middleware for metrics collection
@app.middleware("http")
async def metrics_middleware(request: Request, call_next):
    start_time = time.time()
    
    response = await call_next(request)
    
    REQUEST_COUNT.labels(method=request.method, endpoint=request.url.path).inc()
    REQUEST_LATENCY.observe(time.time() - start_time)
    
    return response

# Start metrics server
start_http_server(8001)
```

### Content Delivery Optimization

#### Static Asset Optimization
```python
# Gzip compression
from fastapi.middleware.gzip import GZipMiddleware
app.add_middleware(GZipMiddleware, minimum_size=1000)

# Static file serving with caching
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

class CachedStaticFiles(StaticFiles):
    def file_response(self, full_path, stat_result, scope):
        response = FileResponse(full_path, stat_result=stat_result)
        response.headers["Cache-Control"] = "public, max-age=31536000"
        return response

app.mount("/static", CachedStaticFiles(directory="static"), name="static")
```

#### CDN Integration
```python
# CDN configuration
CDN_CONFIG = {
    "enabled": True,
    "base_url": "https://cdn.infrashield.com",
    "static_assets": ["css", "js", "images"],
    "cache_duration": 31536000  # 1 year
}

def get_asset_url(asset_path):
    if CDN_CONFIG["enabled"]:
        return f"{CDN_CONFIG['base_url']}/{asset_path}"
    return f"/static/{asset_path}"
```

### Database Connection Optimization

#### Connection Pooling
```python
# Advanced connection pooling
from sqlalchemy import create_engine
from sqlalchemy.pool import QueuePool
import time

class OptimizedEngine:
    def __init__(self, database_url):
        self.engine = create_engine(
            database_url,
            poolclass=QueuePool,
            pool_size=20,
            max_overflow=30,
            pool_pre_ping=True,
            pool_recycle=3600,
            echo=False,
            connect_args={
                "connect_timeout": 10,
                "application_name": "infrashield",
                "options": "-c default_transaction_isolation=read_committed"
            }
        )
    
    def get_connection(self):
        return self.engine.connect()
    
    def execute_query(self, query, params=None):
        with self.get_connection() as conn:
            return conn.execute(query, params or {})
```

#### Read Replicas
```python
# Database routing for read/write operations
class DatabaseRouter:
    def __init__(self, write_url, read_urls):
        self.write_engine = create_engine(write_url)
        self.read_engines = [create_engine(url) for url in read_urls]
        self.read_index = 0
    
    def get_write_engine(self):
        return self.write_engine
    
    def get_read_engine(self):
        engine = self.read_engines[self.read_index]
        self.read_index = (self.read_index + 1) % len(self.read_engines)
        return engine
    
    def execute_read_query(self, query, params=None):
        with self.get_read_engine().connect() as conn:
            return conn.execute(query, params or {})
    
    def execute_write_query(self, query, params=None):
        with self.get_write_engine().connect() as conn:
            return conn.execute(query, params or {})
```

## 🤝 Contributing

We welcome contributions to InfraShield! This section provides guidelines for contributing to the project.

### Development Setup

#### Fork and Clone
```bash
# Fork the repository on GitHub
# Clone your fork
git clone https://github.com/yourusername/infrashield.git
cd infrashield

# Add upstream remote
git remote add upstream https://github.com/original/infrashield.git
```

#### Development Environment
```bash
# Create development environment
python3 -m venv venv
source venv/bin/activate

# Install development dependencies
pip install -r requirements.txt
pip install -r requirements-dev.txt

# Install pre-commit hooks
pre-commit install
```

#### Development Dependencies
```txt
# requirements-dev.txt
pytest==7.4.3
pytest-asyncio==0.21.1
pytest-cov==4.1.0
black==23.11.0
flake8==6.1.0
isort==5.12.0
mypy==1.7.1
bandit==1.7.5
safety==2.3.5
pre-commit==3.5.0
```

### Code Standards

#### Code Formatting
```bash
# Format code with Black
black src/ tests/

# Sort imports with isort
isort src/ tests/

# Lint with flake8
flake8 src/ tests/

# Type checking with mypy
mypy src/
```

#### Pre-commit Configuration
```yaml
# .pre-commit-config.yaml
repos:
  - repo: https://github.com/psf/black
    rev: 23.11.0
    hooks:
      - id: black
        language_version: python3.9

  - repo: https://github.com/pycqa/isort
    rev: 5.12.0
    hooks:
      - id: isort

  - repo: https://github.com/pycqa/flake8
    rev: 6.1.0
    hooks:
      - id: flake8

  - repo: https://github.com/pre-commit/mirrors-mypy
    rev: v1.7.1
    hooks:
      - id: mypy

  - repo: https://github.com/PyCQA/bandit
    rev: 1.7.5
    hooks:
      - id: bandit
        args: ["-r", "src/"]
```

### Testing

#### Test Structure
```
tests/
├── unit/
│   ├── test_api/
│   ├── test_monitoring/
│   └── test_payments/
├── integration/
│   ├── test_database/
│   └── test_gateways/
└── e2e/
    ├── test_workflows/
    └── test_ui/
```

#### Writing Tests
```python
# tests/unit/test_api/test_auth.py
import pytest
from fastapi.testclient import TestClient
from src.api.app import app

client = TestClient(app)

class TestAuthentication:
    def test_login_success(self):
        response = client.post(
            "/token",
            data={"username": "admin", "password": "admin123"}
        )
        assert response.status_code == 200
        assert "access_token" in response.json()
    
    def test_login_invalid_credentials(self):
        response = client.post(
            "/token",
            data={"username": "admin", "password": "wrong"}
        )
        assert response.status_code == 401
    
    def test_protected_endpoint_without_token(self):
        response = client.get("/users/me")
        assert response.status_code == 401
    
    @pytest.fixture
    def auth_headers(self):
        response = client.post(
            "/token",
            data={"username": "admin", "password": "admin123"}
        )
        token = response.json()["access_token"]
        return {"Authorization": f"Bearer {token}"}
    
    def test_protected_endpoint_with_token(self, auth_headers):
        response = client.get("/users/me", headers=auth_headers)
        assert response.status_code == 200
```

#### Running Tests
```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src --cov-report=html

# Run specific test file
pytest tests/unit/test_api/test_auth.py

# Run tests with specific marker
pytest -m "not slow"

# Run tests in parallel
pytest -n auto
```

### Documentation

#### API Documentation
```python
# Use comprehensive docstrings
@app.post("/monitor", response_model=MonitorResult)
async def monitor_infrastructure(
    request: MonitorRequest,
    current_user: str = Depends(verify_token)
):
    """
    Monitor infrastructure target.
    
    This endpoint allows authenticated users to monitor various infrastructure
    targets including HTTP/HTTPS endpoints, IP addresses, and domain names.
    
    Args:
        request: MonitorRequest containing target and timeout information
        current_user: Authenticated user from JWT token
    
    Returns:
        MonitorResult: Monitoring result with status, response time, and details
    
    Raises:
        HTTPException: 401 if user is not authenticated
        HTTPException: 400 if target is invalid
        HTTPException: 500 if monitoring fails
    
    Example:
        ```python
        response = requests.post(
            "/monitor",
            json={"target": "https://example.com", "timeout": 5},
            headers={"Authorization": "Bearer token"}
        )
        ```
    """
```

#### README Updates
When adding new features, update the README with:
- Feature description
- Configuration options
- Usage examples
- API documentation
- Troubleshooting information

### Pull Request Process

#### Before Submitting
```bash
# Sync with upstream
git fetch upstream
git checkout main
git merge upstream/main

# Create feature branch
git checkout -b feature/your-feature-name

# Make changes and commit
git add .
git commit -m "feat: add new monitoring feature"

# Push to your fork
git push origin feature/your-feature-name
```

#### Pull Request Template
```markdown
## Description
Brief description of changes made.

## Type of Change
- [ ] Bug fix (non-breaking change which fixes an issue)
- [ ] New feature (non-breaking change which adds functionality)
- [ ] Breaking change (fix or feature that would cause existing functionality to not work as expected)
- [ ] Documentation update

## Testing
- [ ] Unit tests pass
- [ ] Integration tests pass
- [ ] Manual testing completed

## Checklist
- [ ] Code follows project style guidelines
- [ ] Self-review completed
- [ ] Documentation updated
- [ ] Tests added/updated
- [ ] No breaking changes (or clearly documented)
```

### Release Process

#### Version Management
```bash
# Update version in setup.py, __init__.py, etc.
# Follow semantic versioning (MAJOR.MINOR.PATCH)

# Create release branch
git checkout -b release/v1.2.0

# Update CHANGELOG.md
# Commit changes
git commit -m "chore: prepare release v1.2.0"

# Create tag
git tag -a v1.2.0 -m "Release version 1.2.0"

# Push tag
git push origin v1.2.0
```

#### Changelog Format
```markdown
# Changelog

## [1.2.0] - 2024-01-15

### Added
- New cryptocurrency payment support
- Enhanced monitoring dashboard
- API rate limiting

### Changed
- Improved database performance
- Updated dependencies

### Fixed
- Authentication token expiration bug
- Dashboard loading issues

### Security
- Enhanced input validation
- Updated security headers
```

## 📄 License

InfraShield is released under the MIT License. This license allows for both personal and commercial use, modification, and distribution.

```
MIT License

Copyright (c) 2024 InfraShield Contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

### Third-Party Licenses

InfraShield uses several third-party libraries and services. Please review their licenses:

- **FastAPI**: MIT License
- **Streamlit**: Apache License 2.0
- **PostgreSQL**: PostgreSQL License
- **Redis**: BSD License
- **Docker**: Apache License 2.0
- **NowPayments**: Commercial API (requires account)
- **Flutterwave**: Commercial API (requires account)

### Contributing License Agreement

By contributing to InfraShield, you agree that your contributions will be licensed under the same MIT License that covers the project.

---

## 🆘 Support

### Community Support

- **GitHub Issues**: [Report bugs and request features](https://github.com/infrashield/infrashield/issues)
- **Discussions**: [Community discussions and Q&A](https://github.com/infrashield/infrashield/discussions)
- **Documentation**: [Comprehensive documentation](https://docs.infrashield.com)

### Commercial Support

For enterprise deployments and commercial support:
- **Email**: support@infrashield.com
- **Enterprise**: enterprise@infrashield.com
- **Security Issues**: security@infrashield.com

### Acknowledgments

InfraShield is built with and inspired by many excellent open-source projects:
- FastAPI for the excellent async web framework
- Streamlit for the intuitive dashboard framework
- PostgreSQL for reliable data storage
- Docker for containerization
- The entire Python ecosystem

---

**Thank you for using InfraShield! 🛡️**

For the latest updates and announcements, follow us on [GitHub](https://github.com/infrashield/infrashield) and visit our [website](https://infrashield.com).

