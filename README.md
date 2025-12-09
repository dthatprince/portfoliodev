# Portfolio Backend API

A comprehensive FastAPI backend for managing a portfolio website with admin authentication, CRUD operations, and contact form functionality. Built with a modular architecture using routers (similar to Flask blueprints).

##  Project Structure

```
portfolio-backend/
│
├── app/
│   ├── __init__.py
│   ├── main.py                 # FastAPI application entry point
│   ├── config.py               # Configuration settings
│   ├── database.py             # Database connection and session
│   │
│   ├── models/                 # SQLAlchemy models
│   │   ├── __init__.py
│   │   ├── user.py
│   │   ├── profile.py
│   │   ├── education.py
│   │   ├── certification.py
│   │   ├── work_experience.py
│   │   ├── project.py
│   │   ├── volunteering.py
│   │   └── contact.py
│   │
│   ├── schemas/                # Pydantic schemas (request/response)
│   │   ├── __init__.py
│   │   ├── user.py
│   │   ├── profile.py
│   │   ├── education.py
│   │   ├── certification.py
│   │   ├── work_experience.py
│   │   ├── project.py
│   │   ├── volunteering.py
│   │   └── contact.py
│   │
│   ├── routers/                # API route handlers (like Flask blueprints)
│   │   ├── __init__.py
│   │   ├── auth.py            # Authentication endpoints
│   │   ├── profile.py         # Profile management
│   │   ├── education.py       # Education CRUD
│   │   ├── certification.py   # Certifications CRUD
│   │   ├── work_experience.py # Work experience CRUD
│   │   ├── project.py         # Projects CRUD
│   │   ├── volunteering.py    # Volunteering CRUD
│   │   └── contact.py         # Contact form
│   │
│   ├── services/               # Business logic
│   │   ├── __init__.py
│   │   ├── auth.py
│   │   ├── email.py           # Email sending service
│   │   └── file_upload.py
│   │
│   └── utils/                  # Utility functions
│       ├── __init__.py
│       ├── security.py        # Password hashing, JWT
│       └── dependencies.py    # FastAPI dependencies
│
├── tests/                      # Unit tests
│   ├── __init__.py
│   ├── test_auth.py
│   ├── test_profile.py
│   └── test_projects.py
│
├── .env                        # Environment variables (not in git)
├── .env.example                # Example environment variables
├── .gitignore
├── requirements.txt
├── README.md
└── run.py                      # Application runner
```

## Features

### Authentication & Security
- JWT-based authentication with bcrypt password hashing
- Email verification system for new admins
- Protected admin-only routes
- OAuth2 password flow

### Complete CRUD Operations for:
1. **Profile** - Picture, welcome message, headline, bio
2. **Education** - Institution, degree, years, additional info
3. **Certifications** - Title, organization, logo, credential link, year
4. **Work Experience** - Title, company, logo, years, summary, technologies
5. **Projects** - 17+ categories including Web Dev, AI/ML, Data Engineering, Cloud
6. **Volunteering** - Similar to work experience structure
7. **Contact Messages** - Public submission, admin dashboard viewing

### Project Categories
- **Web Development**: Fullstack, Backend, Frontend
- **Python Frameworks**: FastAPI, Django, Flask
- **Data**: Data Analysis, Data Engineering
- **AI/ML**: Computer Vision, NLP/LLMs, RAGs, Deep Learning, Classification, Regression, Anomaly Detection
- **Cloud**: MLOps, DevOps

## Installation

### 1. Clone the repository
```bash
git clone https://github.com/dthatprince/portfoliodev
cd portfolio-backend
```

### 2. Create virtual environment
```bash
python -m venv venv

# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up environment variables
```bash
cp .env.example .env
```

Edit `.env` and update the following:
- `SECRET_KEY`: Generate a secure secret key
- `DATABASE_URL`: Configure your database
- `SMTP_*`: Configure email settings (optional for development)

### 5. Run the application
```bash
# Using run.py
python run.py

# Or using uvicorn directly
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`

##  API Documentation

Once running, visit:
- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

##  Authentication Flow

### 1. Sign Up
```bash
POST /auth/signup
{
  "email": "admin@example.com",
  "password": "yourpassword"
}
```

### 2. Verify Email
Check your email (or console in development) and visit the verification link:
```
GET /auth/verify-email/{token}
```

### 3. Login
```bash
POST /auth/token
Content-Type: application/x-www-form-urlencoded

username=admin@example.com&password=yourpassword
```

Response:
```json
{
  "access_token": "eyJhbGc...",
  "token_type": "bearer"
}
```

### 4. Use Token in Requests
```bash
curl -X POST "http://localhost:8000/education" \
  -H "Authorization: Bearer <your-token>" \
  -H "Content-Type: application/json" \
  -d '{"institution_name": "University Name", "degree": "Bachelor of Science"}'
```

##  API Endpoints

### Authentication (`/auth`)
- `POST /auth/signup` - Register new admin user
- `GET /auth/verify-email/{token}` - Verify email address
- `POST /auth/token` - Login and get access token
- `GET /auth/me` - Get current user info

### Profile (`/profile`)
- `GET /profile` - Get profile information (public)
- `PUT /profile` - Update profile (admin only)

### Education (`/education`)
- `GET /education` - Get all education entries (public)
- `GET /education/{id}` - Get specific education entry (public)
- `POST /education` - Create education entry (admin only)
- `PUT /education/{id}` - Update education entry (admin only)
- `DELETE /education/{id}` - Delete education entry (admin only)

### Certifications (`/certifications`)
- `GET /certifications` - Get all certifications (public)
- `GET /certifications/{id}` - Get specific certification (public)
- `POST /certifications` - Create certification (admin only)
- `PUT /certifications/{id}` - Update certification (admin only)
- `DELETE /certifications/{id}` - Delete certification (admin only)

### Work Experience (`/work-experience`)
- `GET /work-experience` - Get all work experience (public)
- `GET /work-experience/{id}` - Get specific entry (public)
- `POST /work-experience` - Create entry (admin only)
- `PUT /work-experience/{id}` - Update entry (admin only)
- `DELETE /work-experience/{id}` - Delete entry (admin only)

### Projects (`/projects`)
- `GET /projects?category={category}` - Get projects by category (public)
- `GET /projects/{id}` - Get specific project (public)
- `POST /projects` - Create project (admin only)
- `PUT /projects/{id}` - Update project (admin only)
- `DELETE /projects/{id}` - Delete project (admin only)
- `GET /projects/categories/list` - Get all available categories (public)

### Volunteering (`/volunteering`)
- `GET /volunteering` - Get all volunteering experience (public)
- `GET /volunteering/{id}` - Get specific entry (public)
- `POST /volunteering` - Create entry (admin only)
- `PUT /volunteering/{id}` - Update entry (admin only)
- `DELETE /volunteering/{id}` - Delete entry (admin only)

### Contact Messages (`/contact`)
- `POST /contact` - Submit contact form (public)
- `GET /contact/messages` - Get all messages (admin only)
- `GET /contact/messages/unread` - Get unread messages (admin only)
- `GET /contact/messages/{id}` - Get specific message (admin only)
- `PUT /contact/messages/{id}/read` - Mark as read (admin only)
- `PUT /contact/messages/{id}/unread` - Mark as unread (admin only)
- `DELETE /contact/messages/{id}` - Delete message (admin only)

##  Architecture

### Routers (Blueprints)
FastAPI routers work similarly to Flask blueprints, allowing you to organize your API into logical modules:

```python
# app/routers/education.py
from fastapi import APIRouter

router = APIRouter(prefix="/education", tags=["Education"])

@router.get("")
def get_all_education():
    # Handler logic
    pass
```

```python
# app/main.py
from app.routers import education

app.include_router(education.router)
```

### Models vs Schemas
- **Models** (`app/models/`): SQLAlchemy ORM models (database tables)
- **Schemas** (`app/schemas/`): Pydantic models (request/response validation)

### Dependencies
FastAPI dependencies provide reusable logic:

```python
from app.utils.dependencies import get_current_admin_user

@router.post("/education")
def create_education(
    current_user: User = Depends(get_current_admin_user)
):
    # Only admins can access this
    pass
```

##  Configuration

All configuration is centralized in `app/config.py` using Pydantic settings:

```python
from app.config import settings

# Access settings anywhere
database_url = settings.DATABASE_URL
secret_key = settings.SECRET_KEY
```

##  Database

### SQLite (Development)
Default configuration uses SQLite for easy setup.

### PostgreSQL (Production)
Update `.env`:
```env
DATABASE_URL="postgresql://user:password@localhost/portfolio_db"
```

### Migrations with Alembic
```bash
pip install alembic

# Initialize Alembic
alembic init alembic

# Create migration
alembic revision --autogenerate -m "Initial migration"

# Apply migration
alembic upgrade head
```

##  Testing

```bash
pip install pytest httpx

# Run tests
pytest

# Run with coverage
pytest --cov=app tests/
```

Example test:
```python
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_get_profile():
    response = client.get("/profile")
    assert response.status_code == 200
```

##  Deployment

### Using Docker

Create `Dockerfile`:
```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

Build and run:
```bash
docker build -t portfolio-api .
docker run -p 8000:8000 --env-file .env portfolio-api
```

### Using Docker Compose

Create `docker-compose.yml`:
```yaml
version: '3.8'

services:
  api:
    build: .
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=postgresql://postgres:password@db:5432/portfolio
    depends_on:
      - db

  db:
    image: postgres:15
    environment:
      POSTGRES_PASSWORD: password
      POSTGRES_DB: portfolio
    volumes:
      - postgres_data:/var/lib/postgresql/data

volumes:
  postgres_data:
```

Run:
```bash
docker-compose up -d
```

##  Security Best Practices

1. **Change SECRET_KEY** in production
2. **Use PostgreSQL** instead of SQLite
3. **Configure CORS** properly for your frontend domain
4. **Enable HTTPS** in production
5. **Implement rate limiting** for public endpoints
6. **Set up proper logging**
7. **Use environment variables** for sensitive data
8. **Regular security updates**: `pip install --upgrade -r requirements.txt`

##  Next Steps

- [ ] Add file upload service for images/logos
- [ ] Implement pagination for list endpoints
- [ ] Add search and filtering capabilities
- [ ] Set up automated backups
- [ ] Add API rate limiting
- [ ] Implement caching (Redis)
- [ ] Add monitoring and logging (Sentry, ELK)
- [ ] Create admin dashboard frontend
- [ ] Add analytics tracking
- [ ] Implement WebSocket for real-time updates

##  Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

##  License

MIT License
