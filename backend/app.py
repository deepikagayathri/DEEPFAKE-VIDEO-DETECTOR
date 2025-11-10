from fastapi import FastAPI, File, UploadFile, HTTPException, Depends, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel, EmailStr
import sqlite3
import hashlib
import secrets
import os
from datetime import datetime
from typing import Optional
import uvicorn

app = FastAPI(title="DeepFake Detector API")

# CORS setup
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],  # React dev servers
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Security
security = HTTPBearer()

# Database setup
DATABASE = "deepfake_detector.db"

def init_db():
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sessions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            token TEXT UNIQUE NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS analysis_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            filename TEXT NOT NULL,
            result TEXT NOT NULL,
            confidence REAL NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    """)
    conn.commit()
    conn.close()

# Initialize database on startup
init_db()

# Pydantic models
class SignupRequest(BaseModel):
    email: EmailStr
    password: str

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

class AnalysisResponse(BaseModel):
    result: str
    confidence: float

# Helper functions
def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()

def verify_password(password: str, password_hash: str) -> bool:
    return hash_password(password) == password_hash

def create_token() -> str:
    return secrets.token_urlsafe(32)

def get_user_by_token(token: str) -> Optional[dict]:
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("""
        SELECT u.id, u.email FROM users u
        INNER JOIN sessions s ON u.id = s.user_id
        WHERE s.token = ?
    """, (token,))
    user = cursor.fetchone()
    conn.close()
    return dict(user) if user else None

def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    token = credentials.credentials
    user = get_user_by_token(token)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication token"
        )
    return user

# API Endpoints
@app.post("/signup")
async def signup(request: SignupRequest):
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    
    # Check if user exists
    cursor.execute("SELECT id FROM users WHERE email = ?", (request.email,))
    if cursor.fetchone():
        conn.close()
        raise HTTPException(status_code=400, detail="Email already registered")
    
    # Create user
    password_hash = hash_password(request.password)
    cursor.execute(
        "INSERT INTO users (email, password_hash) VALUES (?, ?)",
        (request.email, password_hash)
    )
    user_id = cursor.lastrowid
    
    # Create session token
    token = create_token()
    cursor.execute(
        "INSERT INTO sessions (user_id, token) VALUES (?, ?)",
        (user_id, token)
    )
    
    conn.commit()
    conn.close()
    
    return {"token": token, "message": "User created successfully"}

@app.post("/login")
async def login(request: LoginRequest):
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    # Get user
    cursor.execute("SELECT id, email, password_hash FROM users WHERE email = ?", (request.email,))
    user = cursor.fetchone()
    
    if not user or not verify_password(request.password, user["password_hash"]):
        conn.close()
        raise HTTPException(status_code=401, detail="Invalid email or password")
    
    # Create session token
    token = create_token()
    cursor.execute(
        "INSERT INTO sessions (user_id, token) VALUES (?, ?)",
        (user["id"], token)
    )
    
    conn.commit()
    conn.close()
    
    return {"token": token, "message": "Login successful"}

@app.post("/logout")
async def logout(current_user: dict = Depends(get_current_user)):
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    
    # Get token from header (simplified - in production, extract from dependency)
    # For now, we'll delete all sessions for this user
    cursor.execute("DELETE FROM sessions WHERE user_id = ?", (current_user["id"],))
    
    conn.commit()
    conn.close()
    
    return {"message": "Logged out successfully"}

@app.post("/analyze", response_model=AnalysisResponse)
async def analyze_video(
    file: UploadFile = File(...),
    current_user: dict = Depends(get_current_user)
):
    # Mock analysis logic
    filename_lower = file.filename.lower()
    
    # Simple mock: if filename contains "fake", return FAKE
    if "fake" in filename_lower:
        result = "FAKE"
        confidence = 0.85
    else:
        result = "REAL"
        confidence = 0.92
    
    # Save to history
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO analysis_history (user_id, filename, result, confidence) VALUES (?, ?, ?, ?)",
        (current_user["id"], file.filename, result, confidence)
    )
    conn.commit()
    conn.close()
    
    return AnalysisResponse(result=result, confidence=confidence)

@app.get("/history")
async def get_history(current_user: dict = Depends(get_current_user)):
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT filename, result, confidence, created_at
        FROM analysis_history
        WHERE user_id = ?
        ORDER BY created_at DESC
        LIMIT 50
    """, (current_user["id"],))
    
    history = [dict(row) for row in cursor.fetchall()]
    conn.close()
    
    return {"history": history}

@app.get("/")
async def root():
    return {"message": "DeepFake Detector API", "status": "running"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)

