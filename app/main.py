from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.database import init_db

from app.routers import (
    auth,
    profile,
    education,
    certification,
    work_experience,
    project,
    volunteering,
    contact
)

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.VERSION,
    description="Portfolio API with authentication and CRUD operations",
    docs_url="/docs",
    redoc_url="/redoc"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(profile.router)
app.include_router(education.router)
app.include_router(certification.router)
app.include_router(work_experience.router)
app.include_router(project.router)
app.include_router(volunteering.router)
app.include_router(contact.router)


@app.on_event("startup")
def on_startup():
    init_db()


@app.get("/")
def root():
    return {
        "message": f"Welcome to {settings.APP_NAME}",
        "version": settings.VERSION,
        "docs": "/docs",
        "redoc": "/redoc"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}