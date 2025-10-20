"""
models/user.py - User Database Model

This file defines the User model using SQLAlchemy.
It matches the structure we defined in the mobile app and works with Supabase PostgreSQL.
"""

from sqlalchemy import Column, Integer, Text, DateTime, JSON, Boolean
from sqlalchemy.sql import func
from datetime import datetime
from typing import List, Optional

# Import Base from database connection
from database.connection import Base

class User(Base):
    """User model for the database"""
    
    __tablename__ = "users"
    
    # Primary key
    id = Column(Text, primary_key=True, index=True)
    
    # Basic profile information
    name = Column(Text, nullable=False)
    age = Column(Integer, nullable=False)
    bio = Column(Text, nullable=True)
    
    # Array of photo URLs (stored as JSON)
    photos = Column(JSON, nullable=False, default=list)
    
    # Optional fields
    location = Column(Text, nullable=True)
    interests = Column(JSON, nullable=True, default=list)
    
    # Metadata
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    is_active = Column(Boolean, default=True)
    
    def to_dict(self):
        """Convert model to dictionary for API responses"""
        return {
            "id": self.id,
            "name": self.name,
            "age": self.age,
            "bio": self.bio,
            "photos": self.photos or [],
            "location": self.location,
            "interests": self.interests or [],
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
            "is_active": self.is_active
        }
