from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.models.volunteering import Volunteering
from app.models.user import User
from app.schemas.volunteering import VolunteeringCreate, VolunteeringUpdate, VolunteeringResponse
from app.utils.dependencies import get_current_admin_user

router = APIRouter(prefix="/volunteering", tags=["Volunteering"])


@router.get("", response_model=List[VolunteeringResponse])
def get_all_volunteering(db: Session = Depends(get_db)):
    """Get all volunteering entries (public endpoint)"""
    return db.query(Volunteering).order_by(Volunteering.start_year.desc()).all()


@router.get("/{vol_id}", response_model=VolunteeringResponse)
def get_volunteering(vol_id: int, db: Session = Depends(get_db)):
    """Get specific volunteering entry (public endpoint)"""
    vol = db.query(Volunteering).filter(Volunteering.id == vol_id).first()
    if not vol:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Volunteering entry not found"
        )
    return vol


@router.post("", response_model=VolunteeringResponse, status_code=status.HTTP_201_CREATED)
def create_volunteering(
    volunteering: VolunteeringCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin_user)
):
    """Create new volunteering entry (admin only)"""
    new_vol = Volunteering(**volunteering.dict())
    db.add(new_vol)
    db.commit()
    db.refresh(new_vol)
    return new_vol


@router.put("/{vol_id}", response_model=VolunteeringResponse)
def update_volunteering(
    vol_id: int,
    volunteering: VolunteeringUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin_user)
):
    """Update volunteering entry (admin only)"""
    db_vol = db.query(Volunteering).filter(Volunteering.id == vol_id).first()
    
    if not db_vol:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Volunteering entry not found"
        )
    
    update_data = volunteering.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_vol, key, value)
    
    db.commit()
    db.refresh(db_vol)
    return db_vol


@router.delete("/{vol_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_volunteering(
    vol_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin_user)
):
    """Delete volunteering entry (admin only)"""
    vol = db.query(Volunteering).filter(Volunteering.id == vol_id).first()
    
    if not vol:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Volunteering entry not found"
        )
    
    db.delete(vol)
    db.commit()
    return None