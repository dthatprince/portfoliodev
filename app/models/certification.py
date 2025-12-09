from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from app.database import Base


class Certification(Base):
    __tablename__ = "certifications"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    organization_name = Column(String, nullable=False)
    organization_logo_url = Column(String, nullable=True)
    credential_link = Column(String, nullable=True)
    issued_year = Column(Integer, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)