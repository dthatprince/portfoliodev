from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.models.certification import Certification
from app.models.user import User
from app.schemas.certification import CertificationCreate, CertificationUpdate, CertificationResponse
from app.utils.dependencies import get_current_admin_user

router = APIRouter(prefix="/certifications", tags=["Certifications"])


@router.get("", response_model=List[CertificationResponse])
def get_all_certifications(db: Session = Depends(get_db)):
    """Get all certifications (public endpoint)"""
    return db.query(Certification).order_by(Certification.issued_year.desc()).all()


@router.get("/{cert_id}", response_model=CertificationResponse)
def get_certification(cert_id: int, db: Session = Depends(get_db)):
    """Get specific certification (public endpoint)"""
    cert = db.query(Certification).filter(Certification.id == cert_id).first()
    if not cert:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Certification not found"
        )
    return cert


@router.post("", response_model=CertificationResponse, status_code=status.HTTP_201_CREATED)
def create_certification(
    certification: CertificationCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin_user)
):
    """Create new certification (admin only)"""
    new_cert = Certification(**certification.dict())
    db.add(new_cert)
    db.commit()
    db.refresh(new_cert)
    return new_cert


@router.put("/{cert_id}", response_model=CertificationResponse)
def update_certification(
    cert_id: int,
    certification: CertificationUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin_user)
):
    """Update certification (admin only)"""
    db_cert = db.query(Certification).filter(Certification.id == cert_id).first()
    
    if not db_cert:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Certification not found"
        )
    
    update_data = certification.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_cert, key, value)
    
    db.commit()
    db.refresh(db_cert)
    return db_cert


@router.delete("/{cert_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_certification(
    cert_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin_user)
):
    """Delete certification (admin only)"""
    cert = db.query(Certification).filter(Certification.id == cert_id).first()
    
    if not cert:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Certification not found"
        )
    
    db.delete(cert)
    db.commit()
    return None