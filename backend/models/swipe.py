"""
models/swipe.py - Swipe Database Model

This file defines the Swipe model to track user interactions.
"""

from sqlalchemy import Column, Text, DateTime, Boolean, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship

# Import Base from database connection
from database.connection import Base

class Swipe(Base):
    """Swipe model for tracking user interactions"""
    
    __tablename__ = "swipes"
    
    # Composite primary key (user_id, target_user_id)
    user_id = Column(Text, ForeignKey("users.id"), primary_key=True)
    target_user_id = Column(Text, ForeignKey("users.id"), primary_key=True)
    
    # Swipe action: True = like, False = pass
    is_like = Column(Boolean, nullable=False)
    
    # Timestamp
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    user = relationship("User", foreign_keys=[user_id])
    target_user = relationship("User", foreign_keys=[target_user_id])
    
    def to_dict(self):
        """Convert model to dictionary for API responses"""
        return {
            "user_id": self.user_id,
            "target_user_id": self.target_user_id,
            "is_like": self.is_like,
            "created_at": self.created_at.isoformat() if self.created_at else None
        }
