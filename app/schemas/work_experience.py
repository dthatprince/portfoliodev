from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class WorkExperienceBase(BaseModel):
    title: str
    company_name: str
    company_logo_url: Optional[str] = None
    start_year: int
    end_year: Optional[int] = None
    is_current: bool = False
    work_summary: str
    tools_technologies: str


class WorkExperienceCreate(WorkExperienceBase):
    pass


class WorkExperienceUpdate(WorkExperienceBase):
    title: Optional[str] = None
    company_name: Optional[str] = None
    start_year: Optional[int] = None
    work_summary: Optional[str] = None
    tools_technologies: Optional[str] = None


class WorkExperienceResponse(WorkExperienceBase):
    id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True