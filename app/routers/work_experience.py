from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.models.work_experience import WorkExperience
from app.models.user import User
from app.schemas.work_experience import WorkExperienceCreate, WorkExperienceUpdate, WorkExperienceResponse
from app.utils.dependencies import get_current_admin_user

router = APIRouter(prefix="/work-experience", tags=["Work Experience"])


@router.get("", response_model=List[WorkExperienceResponse])
def get_all_work_experience(db: Session = Depends(get_db)):
    """Get all work experience entries (public endpoint)"""
    return db.query(WorkExperience).order_by(WorkExperience.start_year.desc()).all()


@router.get("/{work_id}", response_model=WorkExperienceResponse)
def get_work_experience(work_id: int, db: Session = Depends(get_db)):
    """Get specific work experience entry (public endpoint)"""
    work = db.query(WorkExperience).filter(WorkExperience.id == work_id).first()
    if not work:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Work experience not found"
        )
    return work


@router.post("", response_model=WorkExperienceResponse, status_code=status.HTTP_201_CREATED)
def create_work_experience(
    work: WorkExperienceCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin_user)
):
    """Create new work experience entry (admin only)"""
    new_work = WorkExperience(**work.dict())
    db.add(new_work)
    db.commit()
    db.refresh(new_work)
    return new_work


@router.put("/{work_id}", response_model=WorkExperienceResponse)
def update_work_experience(
    work_id: int,
    work: WorkExperienceUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin_user)
):
    """Update work experience entry (admin only)"""
    db_work = db.query(WorkExperience).filter(WorkExperience.id == work_id).first()
    
    if not db_work:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Work experience not found"
        )
    
    update_data = work.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_work, key, value)
    
    db.commit()
    db.refresh(db_work)
    return db_work


@router.delete("/{work_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_work_experience(
    work_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin_user)
):
    """Delete work experience entry (admin only)"""
    work = db.query(WorkExperience).filter(WorkExperience.id == work_id).first()
    
    if not work:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Work experience not found"
        )
    
    db.delete(work)
    db.commit()
    return None