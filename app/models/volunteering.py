from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime
from datetime import datetime
from app.database import Base


class Volunteering(Base):
    __tablename__ = "volunteering"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    organization_name = Column(String, nullable=False)
    organization_logo_url = Column(String, nullable=True)
    start_year = Column(Integer, nullable=False)
    end_year = Column(Integer, nullable=True)
    is_current = Column(Boolean, default=False)
    work_summary = Column(Text, nullable=False)
    tools_technologies = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)