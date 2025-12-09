from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class VolunteeringBase(BaseModel):
    title: str
    organization_name: str
    organization_logo_url: Optional[str] = None
    start_year: int
    end_year: Optional[int] = None
    is_current: bool = False
    work_summary: str
    tools_technologies: Optional[str] = None


class VolunteeringCreate(VolunteeringBase):
    pass


class VolunteeringUpdate(VolunteeringBase):
    title: Optional[str] = None
    organization_name: Optional[str] = None
    start_year: Optional[int] = None
    work_summary: Optional[str] = None


class VolunteeringResponse(VolunteeringBase):
    id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True