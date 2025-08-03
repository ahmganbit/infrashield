# InfraShield Package Structure

This document describes the complete structure of the InfraShield deployment package.

## 📁 Directory Structure

```
infrashield-package/
├── src/                          # Source code
│   ├── api/                      # FastAPI backend
│   │   └── app.py               # Main API application
│   └── web/                      # Streamlit frontend
│       └── dashboard.py         # Web dashboard
├── config/                       # Configuration files
│   └── init.sql                 # Database initialization
├── tests/                        # Test files (placeholder)
├── docs/                         # Documentation (placeholder)
├── data/                         # Data directory (created at runtime)
├── logs/                         # Log directory (created at runtime)
├── requirements.txt              # Python dependencies
├── Dockerfile                    # Docker image for API
├── Dockerfile.web               # Docker image for web dashboard
├── docker-compose.yml           # Docker Compose configuration
├── .env.example                 # Environment variables template
├── .gitignore                   # Git ignore rules
├── deploy.sh                    # Deployment script
├── README.md                    # Comprehensive documentation
├── QUICKSTART.md               # Quick start guide
└── PACKAGE_STRUCTURE.md        # This file
```

## 📄 File Descriptions

### Core Application Files

#### `src/api/app.py`
- **Purpose**: Main FastAPI application
- **Features**: 
  - JWT authentication
  - Infrastructure monitoring endpoints
  - Payment processing (NowPayments, Flutterwave)
  - User management
  - Database operations
- **Dependencies**: FastAPI, SQLite/PostgreSQL, requests, JWT

#### `src/web/dashboard.py`
- **Purpose**: Streamlit web dashboard
- **Features**:
  - User-friendly interface
  - Real-time monitoring dashboard
  - Payment processing interface
  - Historical data visualization
  - Interactive charts and analytics
- **Dependencies**: Streamlit, Plotly, Pandas, requests

### Configuration Files

#### `requirements.txt`
- **Purpose**: Python package dependencies
- **Contents**: All required Python packages with versions
- **Usage**: `pip install -r requirements.txt`

#### `.env.example`
- **Purpose**: Environment variables template
- **Contents**: All configurable settings with examples
- **Usage**: Copy to `.env` and customize

#### `config/init.sql`
- **Purpose**: PostgreSQL database initialization
- **Contents**: 
  - Table creation scripts
  - Indexes for performance
  - Default admin user
  - Sample data (optional)

### Docker Configuration

#### `Dockerfile`
- **Purpose**: API service container image
- **Base Image**: Python 3.11 slim
- **Features**: 
  - Multi-stage build optimization
  - Health checks
  - Security best practices

#### `Dockerfile.web`
- **Purpose**: Web dashboard container image
- **Base Image**: Python 3.11 slim
- **Features**: 
  - Streamlit optimization
  - Health checks
  - Environment configuration

#### `docker-compose.yml`
- **Purpose**: Multi-service orchestration
- **Services**:
  - PostgreSQL database
  - API service
  - Web dashboard
  - Redis (optional caching)
- **Features**: 
  - Service dependencies
  - Health checks
  - Volume management
  - Network configuration

### Deployment and Operations

#### `deploy.sh`
- **Purpose**: Automated deployment script
- **Features**:
  - Docker deployment
  - Local development setup
  - Service management
  - Status checking
  - Log viewing
- **Permissions**: Executable (`chmod +x`)

#### `.gitignore`
- **Purpose**: Git version control exclusions
- **Contents**: 
  - Python cache files
  - Environment files
  - Database files
  - Log files
  - IDE files

### Documentation

#### `README.md`
- **Purpose**: Comprehensive documentation
- **Sections**:
  - Installation guide
  - Configuration options
  - API documentation
  - Troubleshooting
  - Performance optimization
  - Security configuration
- **Length**: ~15,000 words

#### `QUICKSTART.md`
- **Purpose**: Quick deployment guide
- **Contents**: 
  - 5-minute setup instructions
  - Basic configuration
  - First steps tutorial
  - Common commands

#### `PACKAGE_STRUCTURE.md`
- **Purpose**: Package organization documentation
- **Contents**: This file describing the structure

## 🔧 Runtime Directories

These directories are created automatically during deployment:

### `data/`
- **Purpose**: Application data storage
- **Contents**: 
  - SQLite database (development)
  - User uploads
  - Temporary files
- **Permissions**: Read/write for application user

### `logs/`
- **Purpose**: Application logging
- **Contents**:
  - `api.log` - API server logs
  - `web.log` - Web dashboard logs
  - `error.log` - Error logs
- **Rotation**: Automatic log rotation configured

## 🚀 Deployment Scenarios

### Development Deployment
```
infrashield-package/
├── venv/                    # Python virtual environment
├── data/infrashield.db     # SQLite database
├── logs/                   # Application logs
└── .env                    # Local configuration
```

### Docker Deployment
```
infrashield-package/
├── .env                    # Docker environment
└── Docker volumes:
    ├── postgres_data/      # Database storage
    ├── api_data/          # API data
    ├── api_logs/          # API logs
    └── redis_data/        # Cache storage
```

### Production Deployment
```
/opt/infrashield/
├── infrashield-package/    # Application code
├── nginx/                  # Reverse proxy config
├── ssl/                    # SSL certificates
├── backups/               # Database backups
└── monitoring/            # System monitoring
```

## 📊 File Sizes (Approximate)

| File/Directory | Size | Description |
|----------------|------|-------------|
| `src/api/app.py` | ~15KB | Main API application |
| `src/web/dashboard.py` | ~25KB | Web dashboard |
| `README.md` | ~80KB | Comprehensive documentation |
| `requirements.txt` | ~1KB | Python dependencies |
| `docker-compose.yml` | ~2KB | Docker configuration |
| `deploy.sh` | ~8KB | Deployment script |
| `config/init.sql` | ~5KB | Database initialization |
| **Total Package** | **~150KB** | Complete package |

## 🔐 Security Considerations

### Sensitive Files
- `.env` - Contains secrets, never commit to version control
- `data/` - May contain sensitive user data
- `logs/` - May contain sensitive information in logs
- SSL certificates - Store securely

### File Permissions
```bash
# Recommended permissions
chmod 755 deploy.sh              # Executable script
chmod 644 *.md *.txt *.yml       # Documentation and config
chmod 600 .env                   # Environment file (if exists)
chmod 755 src/                   # Source directory
chmod 644 src/**/*.py            # Python files
```

## 🔄 Version Control

### Included in Git
- All source code
- Documentation
- Configuration templates
- Deployment scripts
- Docker configurations

### Excluded from Git (via .gitignore)
- Environment files (`.env`)
- Database files (`*.db`)
- Log files (`logs/`)
- Cache files (`__pycache__/`)
- Virtual environments (`venv/`)
- IDE files (`.vscode/`, `.idea/`)

## 📦 Package Distribution

### Archive Contents
When distributed as a ZIP file, the package includes:
- All source code and documentation
- Configuration templates
- Deployment scripts
- Docker configurations
- This structure documentation

### Missing from Archive
- Environment configuration (`.env`)
- Runtime data (`data/`, `logs/`)
- Virtual environment (`venv/`)
- Docker volumes

### First-Time Setup Required
1. Copy `.env.example` to `.env`
2. Edit `.env` with your configuration
3. Run deployment script
4. Access application and change default passwords

## 🛠️ Customization Points

### Easy Customization
- Environment variables (`.env`)
- Database configuration
- Payment gateway settings
- Monitoring targets
- User interface themes

### Advanced Customization
- API endpoints (`src/api/app.py`)
- Dashboard layout (`src/web/dashboard.py`)
- Database schema (`config/init.sql`)
- Docker configuration
- Deployment scripts

### Extension Points
- Additional payment gateways
- Custom monitoring protocols
- Third-party integrations
- Custom authentication providers
- Additional dashboard pages

---

This package structure provides a complete, production-ready deployment of InfraShield with comprehensive documentation and flexible deployment options.

