# InfraShield Quick Start Guide

Get InfraShield up and running in under 5 minutes!

## 🚀 Quick Deployment

### Option 1: Docker (Recommended)
```bash
# 1. Extract the package
unzip infrashield-package.zip
cd infrashield-package

# 2. Configure environment
cp .env.example .env
# Edit .env with your settings (optional for testing)

# 3. Deploy with Docker
./deploy.sh docker

# 4. Access the application
# API: http://localhost:8000
# Dashboard: http://localhost:8501
# Login: admin / admin123
```

### Option 2: Local Development
```bash
# 1. Extract the package
unzip infrashield-package.zip
cd infrashield-package

# 2. Deploy locally
./deploy.sh local

# 3. Access the application
# API: http://localhost:8000
# Dashboard: http://localhost:8501
# Login: admin / admin123
```

## 🔧 Basic Configuration

### Environment Variables
Edit `.env` file for basic configuration:

```bash
# Database (SQLite for testing, PostgreSQL for production)
DATABASE_URL=sqlite:///./data/infrashield.db

# Security (generate a secure key for production)
SECRET_KEY=your-secret-key-here

# Payment Gateways (optional for testing)
NOWPAYMENTS_API_KEY=your_nowpayments_api_key
FLUTTERWAVE_SECRET_KEY=your_flutterwave_secret_key
```

## 📊 First Steps

### 1. Login to Dashboard
- Open http://localhost:8501
- Username: `admin`
- Password: `admin123`

### 2. Monitor Your First Target
- Go to "Infrastructure Monitoring"
- Enter a URL: `https://google.com`
- Click "Monitor Now"
- View results in real-time

### 3. Test Payment Processing
- Go to "Payment Processing"
- Select a gateway (NowPayments or Flutterwave)
- Enter test payment details
- Process a test payment

### 4. View History and Analytics
- Go to "History" to see all monitoring and payment data
- Export data as CSV for analysis
- View interactive charts and metrics

## 🛠️ Management Commands

```bash
# Check status
./deploy.sh status

# View logs
./deploy.sh logs

# Stop services
./deploy.sh stop

# Restart services
./deploy.sh stop && ./deploy.sh docker
```

## 🔗 API Access

### Get Access Token
```bash
curl -X POST "http://localhost:8000/token" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=admin&password=admin123"
```

### Monitor Infrastructure
```bash
curl -X POST "http://localhost:8000/monitor" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"target": "https://example.com", "timeout": 5}'
```

### API Documentation
Visit http://localhost:8000/docs for interactive API documentation.

## 🆘 Need Help?

- **Full Documentation**: See `README.md`
- **Troubleshooting**: Check the troubleshooting section in README.md
- **Logs**: Run `./deploy.sh logs` to view application logs
- **Issues**: Check GitHub issues or create a new one

## 🔒 Security Notes

- Change default admin password immediately
- Generate a secure SECRET_KEY for production
- Use HTTPS in production environments
- Configure proper firewall rules
- Regular security updates

## 📈 Next Steps

1. **Production Deployment**: Follow the production deployment guide in README.md
2. **Payment Gateway Setup**: Configure NowPayments and Flutterwave accounts
3. **Monitoring Setup**: Add your infrastructure targets
4. **User Management**: Create additional user accounts
5. **Backup Strategy**: Implement regular database backups

---

**Happy monitoring! 🛡️**

