from pydantic import BaseModel
from datetime import datetime
from typing import Optional
from app.models.project import ProjectCategory


class ProjectBase(BaseModel):
    title: str
    category: ProjectCategory
    description: str
    technologies: str
    project_url: Optional[str] = None
    github_url: Optional[str] = None
    image_url: Optional[str] = None
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None


class ProjectCreate(ProjectBase):
    pass


class ProjectUpdate(ProjectBase):
    title: Optional[str] = None
    category: Optional[ProjectCategory] = None
    description: Optional[str] = None
    technologies: Optional[str] = None


class ProjectResponse(ProjectBase):
    id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True