from fastapi import FastAPI, HTTPException, Depends, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List, Dict, Any
import uvicorn
import os
import jwt
import hashlib
import time
import requests
import sqlite3
from datetime import datetime, timedelta
import json
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="InfraShield API",
    description="Infrastructure monitoring and payment processing platform",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Security
security = HTTPBearer()

# Configuration
SECRET_KEY = os.getenv("SECRET_KEY", "your-secret-key-change-in-production")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "30"))

# Payment gateway configurations
NOWPAYMENTS_API_KEY = os.getenv("NOWPAYMENTS_API_KEY", "")
FLUTTERWAVE_SECRET_KEY = os.getenv("FLUTTERWAVE_SECRET_KEY", "")
FLUTTERWAVE_PUBLIC_KEY = os.getenv("FLUTTERWAVE_PUBLIC_KEY", "")

# Database setup
DATABASE_PATH = os.getenv("DATABASE_PATH", "infrashield.db")

def init_database():
    """Initialize SQLite database with required tables"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    
    # Users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            is_active BOOLEAN DEFAULT TRUE
        )
    ''')
    
    # Monitoring results table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS monitoring_results (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            target TEXT NOT NULL,
            status TEXT NOT NULL,
            response_time REAL,
            timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            details TEXT,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    
    # Payments table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS payments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            gateway TEXT NOT NULL,
            amount REAL NOT NULL,
            currency TEXT NOT NULL,
            status TEXT NOT NULL,
            payment_id TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    
    # Create default user
    cursor.execute('''
        INSERT OR IGNORE INTO users (username, email, password_hash)
        VALUES (?, ?, ?)
    ''', ("admin", "admin@infrashield.com", hashlib.sha256("admin123".encode()).hexdigest()))
    
    conn.commit()
    conn.close()

# Initialize database on startup
init_database()

# Pydantic models
class User(BaseModel):
    username: str
    email: str

class UserCreate(BaseModel):
    username: str
    email: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str

class MonitorRequest(BaseModel):
    target: str
    timeout: Optional[int] = 5

class MonitorResult(BaseModel):
    target: str
    status: str
    response_time: Optional[float]
    timestamp: datetime
    details: Optional[Dict[str, Any]]

class PaymentMethod(BaseModel):
    id: str
    email: str
    name: Optional[str] = None
    cryptocurrency: Optional[str] = None
    payment_options: Optional[str] = None

class PaymentRequest(BaseModel):
    gateway: str  # "nowpayments" or "flutterwave"
    amount: float
    currency: str
    payment_method: PaymentMethod

class PaymentResponse(BaseModel):
    payment_id: str
    status: str
    amount: float
    currency: str
    gateway: str
    payment_url: Optional[str] = None

# Utility functions
def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

def verify_token(credentials: HTTPAuthorizationCredentials = Depends(security)):
    try:
        payload = jwt.decode(credentials.credentials, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Could not validate credentials",
                headers={"WWW-Authenticate": "Bearer"},
            )
        return username
    except jwt.PyJWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )

def get_user_by_username(username: str):
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT id, username, email FROM users WHERE username = ?", (username,))
    user = cursor.fetchone()
    conn.close()
    if user:
        return {"id": user[0], "username": user[1], "email": user[2]}
    return None

def monitor_target(target: str, timeout: int = 5) -> Dict[str, Any]:
    """Monitor a target URL or IP address"""
    result = {
        "target": target,
        "status": "unknown",
        "response_time": None,
        "details": {}
    }
    
    try:
        # HTTP/HTTPS check
        if target.startswith(('http://', 'https://')):
            start_time = time.time()
            response = requests.get(target, timeout=timeout)
            response_time = time.time() - start_time
            
            result["response_time"] = response_time
            result["status"] = "online" if response.status_code == 200 else "warning"
            result["details"] = {
                "status_code": response.status_code,
                "headers": dict(response.headers),
                "ssl_valid": target.startswith('https://') and response.url.startswith('https://')
            }
        else:
            # Ping check for IP addresses or domains
            import subprocess
            start_time = time.time()
            ping_result = subprocess.run(['ping', '-c', '1', '-W', str(timeout), target], 
                                       capture_output=True, text=True)
            response_time = time.time() - start_time
            
            result["response_time"] = response_time
            result["status"] = "online" if ping_result.returncode == 0 else "offline"
            result["details"] = {
                "ping_output": ping_result.stdout,
                "ping_error": ping_result.stderr
            }
    except Exception as e:
        result["status"] = "error"
        result["details"] = {"error": str(e)}
    
    return result

# API Routes
@app.get("/")
async def root():
    return {"message": "InfraShield API", "version": "1.0.0", "status": "running"}

@app.post("/token", response_model=Token)
async def login(username: str, password: str):
    """Authenticate user and return access token"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT password_hash FROM users WHERE username = ?", (username,))
    user = cursor.fetchone()
    conn.close()
    
    if not user or user[0] != hashlib.sha256(password.encode()).hexdigest():
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": username}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}

@app.get("/users/me", response_model=User)
async def read_users_me(current_user: str = Depends(verify_token)):
    """Get current user information"""
    user = get_user_by_username(current_user)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@app.post("/monitor", response_model=MonitorResult)
async def monitor_infrastructure(
    request: MonitorRequest,
    current_user: str = Depends(verify_token)
):
    """Monitor infrastructure target"""
    user = get_user_by_username(current_user)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # Perform monitoring
    result = monitor_target(request.target, request.timeout)
    
    # Store result in database
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO monitoring_results (user_id, target, status, response_time, details)
        VALUES (?, ?, ?, ?, ?)
    ''', (user["id"], result["target"], result["status"], result["response_time"], json.dumps(result["details"])))
    conn.commit()
    conn.close()
    
    return MonitorResult(
        target=result["target"],
        status=result["status"],
        response_time=result["response_time"],
        timestamp=datetime.utcnow(),
        details=result["details"]
    )

@app.get("/monitor/history")
async def get_monitoring_history(
    target: Optional[str] = None,
    limit: int = 100,
    current_user: str = Depends(verify_token)
):
    """Get monitoring history"""
    user = get_user_by_username(current_user)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    
    if target:
        cursor.execute('''
            SELECT target, status, response_time, timestamp, details
            FROM monitoring_results
            WHERE user_id = ? AND target = ?
            ORDER BY timestamp DESC
            LIMIT ?
        ''', (user["id"], target, limit))
    else:
        cursor.execute('''
            SELECT target, status, response_time, timestamp, details
            FROM monitoring_results
            WHERE user_id = ?
            ORDER BY timestamp DESC
            LIMIT ?
        ''', (user["id"], limit))
    
    results = cursor.fetchall()
    conn.close()
    
    return [
        {
            "target": row[0],
            "status": row[1],
            "response_time": row[2],
            "timestamp": row[3],
            "details": json.loads(row[4]) if row[4] else {}
        }
        for row in results
    ]

@app.post("/payments/process", response_model=PaymentResponse)
async def process_payment(
    request: PaymentRequest,
    current_user: str = Depends(verify_token)
):
    """Process payment through specified gateway"""
    user = get_user_by_username(current_user)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    payment_id = f"pay_{int(time.time())}_{user['id']}"
    
    try:
        if request.gateway == "nowpayments":
            # NowPayments integration
            if not NOWPAYMENTS_API_KEY:
                raise HTTPException(status_code=400, detail="NowPayments API key not configured")
            
            headers = {
                "x-api-key": NOWPAYMENTS_API_KEY,
                "Content-Type": "application/json"
            }
            
            payload = {
                "price_amount": request.amount,
                "price_currency": request.currency,
                "pay_currency": request.payment_method.cryptocurrency or "BTC",
                "order_id": payment_id,
                "order_description": "InfraShield Service Payment"
            }
            
            response = requests.post(
                "https://api.nowpayments.io/v1/payment",
                headers=headers,
                json=payload
            )
            
            if response.status_code == 201:
                payment_data = response.json()
                payment_url = payment_data.get("payment_url")
                status = "pending"
            else:
                raise HTTPException(status_code=400, detail="Payment creation failed")
                
        elif request.gateway == "flutterwave":
            # Flutterwave integration
            if not FLUTTERWAVE_SECRET_KEY:
                raise HTTPException(status_code=400, detail="Flutterwave API key not configured")
            
            headers = {
                "Authorization": f"Bearer {FLUTTERWAVE_SECRET_KEY}",
                "Content-Type": "application/json"
            }
            
            payload = {
                "tx_ref": payment_id,
                "amount": request.amount,
                "currency": request.currency,
                "redirect_url": "https://your-app.com/payment/callback",
                "payment_options": request.payment_method.payment_options or "card",
                "customer": {
                    "email": request.payment_method.email,
                    "name": request.payment_method.name or "Customer"
                },
                "customizations": {
                    "title": "InfraShield Payment",
                    "description": "Payment for InfraShield services"
                }
            }
            
            response = requests.post(
                "https://api.flutterwave.com/v3/payments",
                headers=headers,
                json=payload
            )
            
            if response.status_code == 200:
                payment_data = response.json()
                payment_url = payment_data["data"]["link"]
                status = "pending"
            else:
                raise HTTPException(status_code=400, detail="Payment creation failed")
        else:
            raise HTTPException(status_code=400, detail="Unsupported payment gateway")
        
        # Store payment in database
        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO payments (user_id, gateway, amount, currency, status, payment_id)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (user["id"], request.gateway, request.amount, request.currency, status, payment_id))
        conn.commit()
        conn.close()
        
        return PaymentResponse(
            payment_id=payment_id,
            status=status,
            amount=request.amount,
            currency=request.currency,
            gateway=request.gateway,
            payment_url=payment_url
        )
        
    except Exception as e:
        logger.error(f"Payment processing error: {str(e)}")
        raise HTTPException(status_code=500, detail="Payment processing failed")

@app.get("/payments/history")
async def get_payment_history(
    limit: int = 100,
    current_user: str = Depends(verify_token)
):
    """Get payment history"""
    user = get_user_by_username(current_user)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        SELECT payment_id, gateway, amount, currency, status, created_at
        FROM payments
        WHERE user_id = ?
        ORDER BY created_at DESC
        LIMIT ?
    ''', (user["id"], limit))
    
    results = cursor.fetchall()
    conn.close()
    
    return [
        {
            "payment_id": row[0],
            "gateway": row[1],
            "amount": row[2],
            "currency": row[3],
            "status": row[4],
            "created_at": row[5]
        }
        for row in results
    ]

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "version": "1.0.0"
    }

if __name__ == "__main__":
    port = int(os.getenv("API_PORT", "8000"))
    host = os.getenv("API_HOST", "0.0.0.0")
    uvicorn.run(app, host=host, port=port)

