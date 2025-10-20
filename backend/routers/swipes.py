"""
routers/swipes.py - Swipe API Endpoints

This file contains all the API endpoints related to swipe operations.
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime

from database.connection import get_db
from models.swipe import Swipe
from models.user import User

router = APIRouter()

@router.post("/like")
async def like_user(
    user_id: str,
    target_user_id: str,
    db: Session = Depends(get_db)
):
    """
    Record a like swipe from user_id to target_user_id
    
    This will also check if it's a mutual match!
    """
    # Check if both users exist
    user = db.query(User).filter(User.id == user_id).first()
    target_user = db.query(User).filter(User.id == target_user_id).first()
    
    if not user or not target_user:
        raise HTTPException(status_code=404, detail="One or both users not found")
    
    # Check if swipe already exists
    existing_swipe = db.query(Swipe).filter(
        Swipe.user_id == user_id,
        Swipe.target_user_id == target_user_id
    ).first()
    
    if existing_swipe:
        raise HTTPException(status_code=400, detail="Swipe already exists")
    
    # Create the swipe
    swipe = Swipe(
        user_id=user_id,
        target_user_id=target_user_id,
        is_like=True
    )
    
    db.add(swipe)
    db.commit()
    
    # Check for mutual match
    mutual_swipe = db.query(Swipe).filter(
        Swipe.user_id == target_user_id,
        Swipe.target_user_id == user_id,
        Swipe.is_like == True
    ).first()
    
    response = {
        "message": "Like recorded",
        "is_match": False,
        "match": None
    }
    
    if mutual_swipe:
        response["is_match"] = True
        response["match"] = target_user.to_dict()
        response["message"] = "It's a match! 🎉"
    
    return response

@router.post("/pass")
async def pass_user(
    user_id: str,
    target_user_id: str,
    db: Session = Depends(get_db)
):
    """Record a pass swipe from user_id to target_user_id"""
    # Check if both users exist
    user = db.query(User).filter(User.id == user_id).first()
    target_user = db.query(User).filter(User.id == target_user_id).first()
    
    if not user or not target_user:
        raise HTTPException(status_code=404, detail="One or both users not found")
    
    # Check if swipe already exists
    existing_swipe = db.query(Swipe).filter(
        Swipe.user_id == user_id,
        Swipe.target_user_id == target_user_id
    ).first()
    
    if existing_swipe:
        raise HTTPException(status_code=400, detail="Swipe already exists")
    
    # Create the swipe
    swipe = Swipe(
        user_id=user_id,
        target_user_id=target_user_id,
        is_like=False
    )
    
    db.add(swipe)
    db.commit()
    
    return {"message": "Pass recorded"}

@router.get("/matches/{user_id}")
async def get_matches(user_id: str, db: Session = Depends(get_db)):
    """Get all matches for a user (mutual likes)"""
    # Get all users this person has liked
    liked_users = db.query(Swipe).filter(
        Swipe.user_id == user_id,
        Swipe.is_like == True
    ).all()
    
    matches = []
    for swipe in liked_users:
        # Check if the target user also liked this user
        mutual_like = db.query(Swipe).filter(
            Swipe.user_id == swipe.target_user_id,
            Swipe.target_user_id == user_id,
            Swipe.is_like == True
        ).first()
        
        if mutual_like:
            # Get the user details
            target_user = db.query(User).filter(User.id == swipe.target_user_id).first()
            if target_user:
                matches.append(target_user.to_dict())
    
    return {"matches": matches, "count": len(matches)}

@router.get("/history/{user_id}")
async def get_swipe_history(
    user_id: str,
    skip: int = 0,
    limit: int = 50,
    db: Session = Depends(get_db)
):
    """Get swipe history for a user"""
    swipes = db.query(Swipe).filter(
        Swipe.user_id == user_id
    ).offset(skip).limit(limit).all()
    
    return [swipe.to_dict() for swipe in swipes]

@router.get("/recommendations/{user_id}")
async def get_recommendations(
    user_id: str,
    limit: int = 10,
    db: Session = Depends(get_db)
):
    """Get user recommendations (users not yet swiped on)"""
    # Get all users this person has already swiped on
    swiped_user_ids = db.query(Swipe.target_user_id).filter(
        Swipe.user_id == user_id
    ).all()
    
    swiped_ids = [result[0] for result in swiped_user_ids]
    
    # Get users not yet swiped on
    query = db.query(User).filter(
        User.is_active == True,
        User.id != user_id
    )
    
    if swiped_ids:
        query = query.filter(~User.id.in_(swiped_ids))
    
    recommendations = query.limit(limit).all()
    
    return [user.to_dict() for user in recommendations]
