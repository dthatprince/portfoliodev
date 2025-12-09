from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class ProfileBase(BaseModel):
    profile_picture_url: Optional[str] = None
    welcome_message: Optional[str] = None
    headline: Optional[str] = None
    bio: Optional[str] = None


class ProfileCreate(ProfileBase):
    pass


class ProfileUpdate(ProfileBase):
    pass


class ProfileResponse(ProfileBase):
    id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True