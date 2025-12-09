from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.models.contact import ContactMessage
from app.models.user import User
from app.schemas.contact import ContactMessageCreate, ContactMessageResponse
from app.utils.dependencies import get_current_admin_user

router = APIRouter(prefix="/contact", tags=["Contact"])


@router.post("", status_code=status.HTTP_201_CREATED)
def create_contact_message(
    message: ContactMessageCreate,
    db: Session = Depends(get_db)
):
    """Submit contact form (public endpoint)"""
    new_message = ContactMessage(**message.dict())
    db.add(new_message)
    db.commit()
    db.refresh(new_message)
    
    return {
        "message": "Your message has been sent successfully. I'll get back to you soon!",
        "id": new_message.id
    }


@router.get("/messages", response_model=List[ContactMessageResponse])
def get_all_messages(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin_user)
):
    """Get all contact messages (admin only)"""
    return db.query(ContactMessage).order_by(ContactMessage.created_at.desc()).all()


@router.get("/messages/unread", response_model=List[ContactMessageResponse])
def get_unread_messages(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin_user)
):
    """Get unread contact messages (admin only)"""
    return db.query(ContactMessage).filter(
        ContactMessage.is_read == False
    ).order_by(ContactMessage.created_at.desc()).all()


@router.get("/messages/{message_id}", response_model=ContactMessageResponse)
def get_message(
    message_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin_user)
):
    """Get specific contact message (admin only)"""
    message = db.query(ContactMessage).filter(ContactMessage.id == message_id).first()
    if not message:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Message not found"
        )
    return message


@router.put("/messages/{message_id}/read", response_model=ContactMessageResponse)
def mark_message_as_read(
    message_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin_user)
):
    """Mark message as read (admin only)"""
    message = db.query(ContactMessage).filter(ContactMessage.id == message_id).first()
    
    if not message:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Message not found"
        )
    
    message.is_read = True
    db.commit()
    db.refresh(message)
    return message


@router.put("/messages/{message_id}/unread", response_model=ContactMessageResponse)
def mark_message_as_unread(
    message_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin_user)
):
    """Mark message as unread (admin only)"""
    message = db.query(ContactMessage).filter(ContactMessage.id == message_id).first()
    
    if not message:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Message not found"
        )
    
    message.is_read = False
    db.commit()
    db.refresh(message)
    return message


@router.delete("/messages/{message_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_message(
    message_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin_user)
):
    """Delete contact message (admin only)"""
    message = db.query(ContactMessage).filter(ContactMessage.id == message_id).first()
    
    if not message:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Message not found"
        )
    
    db.delete(message)
    db.commit()
    return None