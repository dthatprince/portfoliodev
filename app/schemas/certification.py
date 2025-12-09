from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class CertificationBase(BaseModel):
    title: str
    organization_name: str
    organization_logo_url: Optional[str] = None
    credential_link: Optional[str] = None
    issued_year: int


class CertificationCreate(CertificationBase):
    pass


class CertificationUpdate(CertificationBase):
    title: Optional[str] = None
    organization_name: Optional[str] = None
    issued_year: Optional[int] = None


class CertificationResponse(CertificationBase):
    id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True