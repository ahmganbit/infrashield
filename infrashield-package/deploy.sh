#!/bin/bash

# InfraShield Deployment Script
# This script helps deploy InfraShield in various environments

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Function to print colored output
print_status() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Function to check if command exists
command_exists() {
    command -v "$1" >/dev/null 2>&1
}

# Function to generate random secret key
generate_secret_key() {
    python3 -c "import secrets; print(secrets.token_urlsafe(32))"
}

# Function to setup environment
setup_environment() {
    print_status "Setting up environment..."
    
    if [ ! -f .env ]; then
        print_status "Creating .env file from template..."
        cp .env.example .env
        
        # Generate secret key
        SECRET_KEY=$(generate_secret_key)
        sed -i "s/your-secret-key-here-generate-a-random-string/$SECRET_KEY/g" .env
        
        print_warning "Please edit .env file with your configuration before proceeding"
        print_warning "Especially set your payment gateway API keys"
        
        read -p "Press Enter to continue after editing .env file..."
    else
        print_status ".env file already exists"
    fi
}

# Function to install dependencies
install_dependencies() {
    print_status "Installing dependencies..."
    
    # Check Python version
    if command_exists python3; then
        PYTHON_VERSION=$(python3 -c 'import sys; print(".".join(map(str, sys.version_info[:2])))')
        print_status "Python version: $PYTHON_VERSION"
        
        if [ "$(printf '%s\n' "3.9" "$PYTHON_VERSION" | sort -V | head -n1)" != "3.9" ]; then
            print_error "Python 3.9 or higher is required"
            exit 1
        fi
    else
        print_error "Python 3 is not installed"
        exit 1
    fi
    
    # Create virtual environment
    if [ ! -d "venv" ]; then
        print_status "Creating virtual environment..."
        python3 -m venv venv
    fi
    
    # Activate virtual environment and install dependencies
    print_status "Installing Python packages..."
    source venv/bin/activate
    pip install --upgrade pip
    pip install -r requirements.txt
}

# Function to setup database
setup_database() {
    print_status "Setting up database..."
    
    # Source environment variables
    if [ -f .env ]; then
        export $(cat .env | grep -v '^#' | xargs)
    fi
    
    # Check if PostgreSQL is available
    if [[ $DATABASE_URL == postgresql* ]]; then
        print_status "PostgreSQL database detected"
        
        # Check if PostgreSQL is running
        if command_exists psql; then
            print_status "PostgreSQL client found"
        else
            print_warning "PostgreSQL client not found. Installing..."
            
            # Install PostgreSQL client based on OS
            if command_exists apt-get; then
                sudo apt-get update
                sudo apt-get install -y postgresql-client
            elif command_exists yum; then
                sudo yum install -y postgresql
            elif command_exists brew; then
                brew install postgresql
            else
                print_error "Cannot install PostgreSQL client automatically"
                exit 1
            fi
        fi
    else
        print_status "Using SQLite database"
        mkdir -p data
    fi
}

# Function to deploy with Docker
deploy_docker() {
    print_status "Deploying with Docker..."
    
    # Check if Docker is installed
    if ! command_exists docker; then
        print_error "Docker is not installed"
        exit 1
    fi
    
    if ! command_exists docker-compose; then
        print_error "Docker Compose is not installed"
        exit 1
    fi
    
    # Build and start services
    print_status "Building Docker images..."
    docker-compose build
    
    print_status "Starting services..."
    docker-compose up -d
    
    # Wait for services to be healthy
    print_status "Waiting for services to be ready..."
    sleep 30
    
    # Check service health
    if docker-compose ps | grep -q "Up (healthy)"; then
        print_success "Services are running and healthy"
        print_status "API available at: http://localhost:8000"
        print_status "Web dashboard available at: http://localhost:8501"
        print_status "Default login - Username: admin, Password: admin123"
    else
        print_error "Some services are not healthy"
        docker-compose logs
        exit 1
    fi
}

# Function to deploy locally
deploy_local() {
    print_status "Deploying locally..."
    
    # Setup environment and dependencies
    setup_environment
    install_dependencies
    setup_database
    
    # Source environment variables
    if [ -f .env ]; then
        export $(cat .env | grep -v '^#' | xargs)
    fi
    
    # Activate virtual environment
    source venv/bin/activate
    
    # Create necessary directories
    mkdir -p data logs
    
    # Start API server in background
    print_status "Starting API server..."
    nohup python -m uvicorn src.api.app:app --host 0.0.0.0 --port 8000 > logs/api.log 2>&1 &
    API_PID=$!
    echo $API_PID > api.pid
    
    # Wait for API to start
    sleep 5
    
    # Check if API is running
    if curl -f http://localhost:8000/health >/dev/null 2>&1; then
        print_success "API server started successfully"
    else
        print_error "Failed to start API server"
        cat logs/api.log
        exit 1
    fi
    
    # Start web dashboard in background
    print_status "Starting web dashboard..."
    nohup streamlit run src/web/dashboard.py --server.port 8501 --server.address 0.0.0.0 > logs/web.log 2>&1 &
    WEB_PID=$!
    echo $WEB_PID > web.pid
    
    # Wait for web dashboard to start
    sleep 10
    
    # Check if web dashboard is running
    if curl -f http://localhost:8501/_stcore/health >/dev/null 2>&1; then
        print_success "Web dashboard started successfully"
    else
        print_error "Failed to start web dashboard"
        cat logs/web.log
        exit 1
    fi
    
    print_success "InfraShield deployed successfully!"
    print_status "API available at: http://localhost:8000"
    print_status "Web dashboard available at: http://localhost:8501"
    print_status "Default login - Username: admin, Password: admin123"
    print_status "Logs are available in the logs/ directory"
    print_status "To stop services, run: ./deploy.sh stop"
}

# Function to stop services
stop_services() {
    print_status "Stopping services..."
    
    # Stop Docker services
    if [ -f docker-compose.yml ] && command_exists docker-compose; then
        docker-compose down
    fi
    
    # Stop local services
    if [ -f api.pid ]; then
        API_PID=$(cat api.pid)
        if kill -0 $API_PID 2>/dev/null; then
            kill $API_PID
            print_status "API server stopped"
        fi
        rm -f api.pid
    fi
    
    if [ -f web.pid ]; then
        WEB_PID=$(cat web.pid)
        if kill -0 $WEB_PID 2>/dev/null; then
            kill $WEB_PID
            print_status "Web dashboard stopped"
        fi
        rm -f web.pid
    fi
    
    print_success "Services stopped"
}

# Function to show status
show_status() {
    print_status "Checking service status..."
    
    # Check Docker services
    if command_exists docker-compose && [ -f docker-compose.yml ]; then
        print_status "Docker services:"
        docker-compose ps
    fi
    
    # Check local services
    if [ -f api.pid ]; then
        API_PID=$(cat api.pid)
        if kill -0 $API_PID 2>/dev/null; then
            print_status "API server is running (PID: $API_PID)"
        else
            print_warning "API server is not running"
        fi
    fi
    
    if [ -f web.pid ]; then
        WEB_PID=$(cat web.pid)
        if kill -0 $WEB_PID 2>/dev/null; then
            print_status "Web dashboard is running (PID: $WEB_PID)"
        else
            print_warning "Web dashboard is not running"
        fi
    fi
    
    # Check service endpoints
    if curl -f http://localhost:8000/health >/dev/null 2>&1; then
        print_success "API health check: OK"
    else
        print_warning "API health check: FAILED"
    fi
    
    if curl -f http://localhost:8501/_stcore/health >/dev/null 2>&1; then
        print_success "Web dashboard health check: OK"
    else
        print_warning "Web dashboard health check: FAILED"
    fi
}

# Function to show logs
show_logs() {
    SERVICE=${2:-all}
    
    if [ "$SERVICE" = "api" ] || [ "$SERVICE" = "all" ]; then
        if [ -f logs/api.log ]; then
            print_status "API logs:"
            tail -n 50 logs/api.log
        fi
        
        if command_exists docker-compose; then
            print_status "Docker API logs:"
            docker-compose logs --tail=50 api
        fi
    fi
    
    if [ "$SERVICE" = "web" ] || [ "$SERVICE" = "all" ]; then
        if [ -f logs/web.log ]; then
            print_status "Web dashboard logs:"
            tail -n 50 logs/web.log
        fi
        
        if command_exists docker-compose; then
            print_status "Docker web logs:"
            docker-compose logs --tail=50 web
        fi
    fi
}

# Function to show help
show_help() {
    echo "InfraShield Deployment Script"
    echo ""
    echo "Usage: $0 [COMMAND]"
    echo ""
    echo "Commands:"
    echo "  docker    Deploy using Docker Compose"
    echo "  local     Deploy locally with virtual environment"
    echo "  stop      Stop all services"
    echo "  status    Show service status"
    echo "  logs      Show service logs"
    echo "  help      Show this help message"
    echo ""
    echo "Examples:"
    echo "  $0 docker          # Deploy with Docker"
    echo "  $0 local           # Deploy locally"
    echo "  $0 stop            # Stop all services"
    echo "  $0 status          # Check status"
    echo "  $0 logs api        # Show API logs"
    echo ""
}

# Main script logic
case "${1:-help}" in
    docker)
        setup_environment
        deploy_docker
        ;;
    local)
        deploy_local
        ;;
    stop)
        stop_services
        ;;
    status)
        show_status
        ;;
    logs)
        show_logs "$@"
        ;;
    help|--help|-h)
        show_help
        ;;
    *)
        print_error "Unknown command: $1"
        show_help
        exit 1
        ;;
esac

