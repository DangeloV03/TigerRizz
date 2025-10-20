"""
database/connection.py - Database Connection Management

This file handles database connections and session management for Supabase.
"""

from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base
import os
from dotenv import load_dotenv

load_dotenv()

# Database URL from environment variable
DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise ValueError("DATABASE_URL environment variable is required")

# Create database engine for Supabase PostgreSQL
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,  # Verify connections before use
    pool_recycle=300,    # Recycle connections every 5 minutes
    echo=False  # Set to True for SQL debugging
)

# Create session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for models
Base = declarative_base()

def get_db():
    """Dependency to get database session"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def init_database():
    """Initialize database tables (tables should already exist in Supabase)"""
    print("✅ Connecting to Supabase database...")
    
    # Test the connection
    try:
        db = SessionLocal()
        db.execute(text("SELECT 1"))
        db.close()
        print("✅ Successfully connected to Supabase!")
        
        # Verify tables exist
        print("🔍 Verifying database tables...")
        db = SessionLocal()
        result = db.execute(text("SELECT table_name FROM information_schema.tables WHERE table_schema = 'public'"))
        tables = [row[0] for row in result]
        print(f"📋 Found tables: {tables}")
        
        if 'users' in tables and 'swipes' in tables:
            print("✅ Required tables (users, swipes) are present!")
        else:
            print("⚠️  Some tables may be missing. Please run the SQL setup in Supabase.")
        
        db.close()
        
    except Exception as e:
        print(f"❌ Error connecting to Supabase: {e}")
        raise
