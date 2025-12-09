from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.models.education import Education
from app.models.user import User
from app.schemas.education import EducationCreate, EducationUpdate, EducationResponse
from app.utils.dependencies import get_current_admin_user

router = APIRouter(prefix="/education", tags=["Education"])


@router.get("", response_model=List[EducationResponse])
def get_all_education(db: Session = Depends(get_db)):
    """Get all education entries (public endpoint)"""
    return db.query(Education).order_by(Education.start_year.desc()).all()


@router.get("/{education_id}", response_model=EducationResponse)
def get_education(education_id: int, db: Session = Depends(get_db)):
    """Get specific education entry (public endpoint)"""
    education = db.query(Education).filter(Education.id == education_id).first()
    if not education:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Education entry not found"
        )
    return education


@router.post("", response_model=EducationResponse, status_code=status.HTTP_201_CREATED)
def create_education(
    education: EducationCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin_user)
):
    """Create new education entry (admin only)"""
    new_education = Education(**education.dict())
    db.add(new_education)
    db.commit()
    db.refresh(new_education)
    return new_education


@router.put("/{education_id}", response_model=EducationResponse)
def update_education(
    education_id: int,
    education: EducationUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin_user)
):
    """Update education entry (admin only)"""
    db_education = db.query(Education).filter(Education.id == education_id).first()
    
    if not db_education:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Education entry not found"
        )
    
    update_data = education.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_education, key, value)
    
    db.commit()
    db.refresh(db_education)
    return db_education


@router.delete("/{education_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_education(
    education_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin_user)
):
    """Delete education entry (admin only)"""
    education = db.query(Education).filter(Education.id == education_id).first()
    
    if not education:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Education entry not found"
        )
    
    db.delete(education)
    db.commit()
    return None