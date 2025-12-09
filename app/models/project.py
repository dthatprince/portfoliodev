from sqlalchemy import Column, Integer, String, Text, DateTime, Enum as SQLEnum
from datetime import datetime
import enum
from app.database import Base


class ProjectCategory(str, enum.Enum):
    # Web Development
    FULLSTACK = "fullstack"
    BACKEND = "backend"
    FRONTEND = "frontend"
    
    # Python Frameworks
    FASTAPI = "fastapi"
    DJANGO = "django"
    FLASK = "flask"
    
    # Data
    DATA_ANALYSIS = "data_analysis"
    DATA_ENGINEERING = "data_engineering"
    
    # AI/ML
    COMPUTER_VISION = "computer_vision"
    NLP_LLMS = "nlp_llms"
    RAGS = "rags"
    DEEP_LEARNING = "deep_learning"
    CLASSIFICATION = "classification"
    REGRESSION = "regression"
    ANOMALY_DETECTION = "anomaly_detection"
    
    # Cloud
    MLOPS = "mlops"
    DEVOPS = "devops"


class Project(Base):
    __tablename__ = "projects"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    category = Column(SQLEnum(ProjectCategory), nullable=False)
    description = Column(Text, nullable=False)
    technologies = Column(Text, nullable=False)
    project_url = Column(String, nullable=True)
    github_url = Column(String, nullable=True)
    image_url = Column(String, nullable=True)
    start_date = Column(DateTime, nullable=True)
    end_date = Column(DateTime, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)