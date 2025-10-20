"""
routers/users.py - User API Endpoints

This file contains all the API endpoints related to user operations.
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
import uuid

from database.connection import get_db
from models.user import User

router = APIRouter()

@router.get("/", response_model=List[dict])
async def get_users(
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db)
):
    """
    Get a list of users with pagination
    
    - skip: Number of users to skip
    - limit: Maximum number of users to return
    """
    users = db.query(User).filter(User.is_active == True).offset(skip).limit(limit).all()
    return [user.to_dict() for user in users]

@router.get("/{user_id}", response_model=dict)
async def get_user(user_id: str, db: Session = Depends(get_db)):
    """Get a specific user by ID"""
    user = db.query(User).filter(User.id == user_id).first()
    
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    return user.to_dict()

@router.post("/", response_model=dict)
async def create_user(user_data: dict, db: Session = Depends(get_db)):
    """
    Create a new user
    
    Expected user_data format:
    {
        "name": "John Doe",
        "age": 25,
        "bio": "Love hiking and coffee",
        "photos": ["url1", "url2"],
        "location": "New York, NY",
        "interests": ["hiking", "coffee"]
    }
    """
    # Generate unique ID
    user_id = str(uuid.uuid4())
    
    # Create new user
    user = User(
        id=user_id,
        name=user_data.get("name"),
        age=user_data.get("age"),
        bio=user_data.get("bio"),
        photos=user_data.get("photos", []),
        location=user_data.get("location"),
        interests=user_data.get("interests", [])
    )
    
    db.add(user)
    db.commit()
    db.refresh(user)
    
    return user.to_dict()

@router.put("/{user_id}", response_model=dict)
async def update_user(
    user_id: str,
    user_data: dict,
    db: Session = Depends(get_db)
):
    """Update an existing user"""
    user = db.query(User).filter(User.id == user_id).first()
    
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # Update fields
    for field, value in user_data.items():
        if hasattr(user, field):
            setattr(user, field, value)
    
    db.commit()
    db.refresh(user)
    
    return user.to_dict()

@router.delete("/{user_id}")
async def delete_user(user_id: str, db: Session = Depends(get_db)):
    """Delete a user (soft delete by setting is_active=False)"""
    user = db.query(User).filter(User.id == user_id).first()
    
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    user.is_active = False
    db.commit()
    
    return {"message": "User deleted successfully"}

@router.get("/search/{query}", response_model=List[dict])
async def search_users(
    query: str,
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db)
):
    """Search users by name or bio"""
    users = db.query(User).filter(
        User.is_active == True,
        (User.name.contains(query)) | (User.bio.contains(query))
    ).offset(skip).limit(limit).all()
    
    return [user.to_dict() for user in users]
