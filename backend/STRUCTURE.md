# 🎯 Backend Structure at a Glance

## Directory Tree

```
aesthetic-portfolio/
├── backend/                          # 👈 NEW BACKEND FOLDER
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py                   # 🚀 Start here: python -m app.main
│   │   │
│   │   ├── core/
│   │   │   ├── __init__.py
│   │   │   └── config.py             # ⚙️ Reads .env settings
│   │   │
│   │   ├── database/
│   │   │   ├── __init__.py
│   │   │   └── supabase.py           # 🗄️ Database connection
│   │   │
│   │   ├── schemas/
│   │   │   ├── __init__.py
│   │   │   ├── profile.py            # 👤 Profile models
│   │   │   ├── project.py            # 📁 Project models
│   │   │   ├── skill.py              # 🔧 Skill models
│   │   │   └── resume.py             # 📄 Resume models
│   │   │
│   │   ├── services/
│   │   │   ├── __init__.py
│   │   │   ├── profile.py            # 👤 Profile CRUD logic
│   │   │   ├── project.py            # 📁 Project CRUD logic
│   │   │   ├── skill.py              # 🔧 Skill CRUD logic
│   │   │   └── resume.py             # 📄 Resume CRUD logic
│   │   │
│   │   └── routes/
│   │       ├── __init__.py
│   │       ├── admin.py              # 🏠 Root & health endpoints
│   │       ├── profile.py            # 👤 /api/admin/profile
│   │       ├── projects.py           # 📁 /api/admin/projects
│   │       ├── skills.py             # 🔧 /api/admin/skills
│   │       └── resume.py             # 📄 /api/admin/resume
│   │
│   ├── .env.example                  # 📋 Template for .env
│   ├── .gitignore                    # 🚫 Git ignore rules
│   ├── requirements.txt               # 📦 Python dependencies
│   │
│   ├── README.md                     # 📖 Complete documentation
│   ├── QUICK_START.md                # ⚡ 20-minute setup guide
│   ├── CHECKLIST.md                  # ✅ Verification checklist
│   ├── API_EXAMPLES.md               # 💻 Code examples
│   ├── SETUP_TABLES.sql              # 🗄️ Database setup
│   ├── BACKEND_SUMMARY.md            # 📝 What was created
│   ├── FULL_GUIDE.md                 # 📚 Complete guide
│   └── STRUCTURE.md                  # 👈 This file
│
└── (frontend Next.js app...)         # Your existing portfolio
```

## Quick Navigation

### 🚀 Getting Started
- **QUICK_START.md** - Read this first! (20 mins to working API)
- **CHECKLIST.md** - Verify everything works

### 📖 Learning
- **README.md** - Full API documentation
- **API_EXAMPLES.md** - How to use the API (cURL, JavaScript, React)
- **FULL_GUIDE.md** - In-depth explanation
- **This file** - File structure overview

### 🔧 Setup & Database
- **requirements.txt** - Install with: `pip install -r requirements.txt`
- **.env.example** - Copy to .env and add Supabase credentials
- **SETUP_TABLES.sql** - SQL to create database tables in Supabase

## How It Works

### Three-Layer Architecture

```
┌─────────────────────────────────────────┐
│          FastAPI Routes                 │  ← HTTP Requests/Responses
│  (routes/admin.py, profile.py, etc.)   │
└────────────────────┬────────────────────┘
                     ↓
┌─────────────────────────────────────────┐
│          Services (Business Logic)      │  ← CRUD Operations
│  (services/profile.py, project.py...)   │
└────────────────────┬────────────────────┘
                     ↓
┌─────────────────────────────────────────┐
│          Database (Supabase)            │  ← Data Persistence
│  (database/supabase.py)                 │
└─────────────────────────────────────────┘
```

## File Purpose Summary

| File/Folder | Purpose |
|---|---|
| `main.py` | Creates FastAPI app, adds middleware, includes routes |
| `core/config.py` | Reads .env file and stores settings |
| `database/supabase.py` | Connects to Supabase, provides client |
| `schemas/*.py` | Defines data structures & validation rules |
| `services/*.py` | Contains CRUD logic (Create, Read, Update, Delete) |
| `routes/*.py` | Defines API endpoints |
| `.env` | Your Supabase credentials (SECRET - don't commit!) |
| `requirements.txt` | List of Python packages to install |
| `SETUP_TABLES.sql` | SQL to create database tables |

## API Endpoints Overview

```
GET    /health                           ← Health check
GET    /                                 ← API info

GET    /api/admin/profile                ← Get all profiles
POST   /api/admin/profile                ← Create profile
GET    /api/admin/profile/{id}           ← Get one profile
PUT    /api/admin/profile/{id}           ← Update profile
DELETE /api/admin/profile/{id}           ← Delete profile

GET    /api/admin/projects               ← Get all projects
GET    /api/admin/projects/featured      ← Get featured projects
POST   /api/admin/projects               ← Create project
GET    /api/admin/projects/{id}          ← Get one project
PUT    /api/admin/projects/{id}          ← Update project
DELETE /api/admin/projects/{id}          ← Delete project

GET    /api/admin/skills                 ← Get all skills
GET    /api/admin/skills/category/{cat}  ← Filter by category
POST   /api/admin/skills                 ← Create skill
GET    /api/admin/skills/{id}            ← Get one skill
PUT    /api/admin/skills/{id}            ← Update skill
DELETE /api/admin/skills/{id}            ← Delete skill

GET    /api/admin/resume                 ← Get all resume entries
GET    /api/admin/resume/current         ← Get current job
POST   /api/admin/resume                 ← Create resume entry
GET    /api/admin/resume/{id}            ← Get one entry
PUT    /api/admin/resume/{id}            ← Update entry
DELETE /api/admin/resume/{id}            ← Delete entry
```

## Data Models

### Profile
```json
{
  "id": "uuid",
  "name": "string",
  "title": "string",
  "bio": "string",
  "email": "string",
  "location": "string",
  "github_url": "string",
  "linkedin_url": "string",
  "twitter_url": "string",
  "portfolio_url": "string",
  "created_at": "timestamp",
  "updated_at": "timestamp"
}
```

### Project
```json
{
  "id": "uuid",
  "title": "string",
  "description": "string",
  "image_url": "string",
  "github_url": "string",
  "live_url": "string",
  "technologies": ["array", "of", "strings"],
  "featured": "boolean",
  "created_at": "timestamp",
  "updated_at": "timestamp"
}
```

### Skill
```json
{
  "id": "uuid",
  "name": "string",
  "category": "string",
  "proficiency": "0-100",
  "icon": "string",
  "created_at": "timestamp",
  "updated_at": "timestamp"
}
```

### Resume Entry
```json
{
  "id": "uuid",
  "title": "string",
  "company": "string",
  "position": "string",
  "start_date": "YYYY-MM-DD",
  "end_date": "YYYY-MM-DD or null",
  "description": "string",
  "is_current": "boolean",
  "created_at": "timestamp",
  "updated_at": "timestamp"
}
```

## Technology Stack

| Layer | Technology |
|-------|-----------|
| Web Framework | FastAPI |
| Server | Uvicorn |
| Database | Supabase (PostgreSQL) |
| Validation | Pydantic |
| Configuration | python-dotenv |
| CORS | FastAPI CORS Middleware |

## Environment Variables

Create `.env` file in `backend/` folder:

```
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_KEY=your-anon-key
API_PORT=8000
API_HOST=0.0.0.0
CORS_ORIGINS=http://localhost:3000,http://localhost:3001
ENVIRONMENT=development
```

## Common Commands

```bash
# Navigate to backend folder
cd backend

# Install dependencies
pip install -r requirements.txt

# Start development server
python -m app.main

# View API documentation
# Open browser: http://localhost:8000/docs

# Check if server is running
curl http://localhost:8000/health

# Get all projects
curl http://localhost:8000/api/admin/projects
```

## Next Steps

1. **Read QUICK_START.md** (⏱️ 5 mins)
2. **Follow setup steps** (⏱️ 15 mins)
3. **Test API with Swagger UI** (⏱️ 5 mins)
4. **Add your content** (⏱️ 10 mins)
5. **Connect frontend** (optional)

## Troubleshooting Quick Links

| Issue | Solution |
|-------|----------|
| Module not found | Check PYTHONPATH in README.md |
| Port 8000 in use | Use different port: `python -m app.main --port 8001` |
| DB connection error | Verify .env has correct Supabase credentials |
| CORS error | Add your frontend URL to CORS_ORIGINS in .env |
| Can't find tables | Run SETUP_TABLES.sql in Supabase SQL Editor |

---

**Total Setup Time: ~20 minutes**

Start with QUICK_START.md! 🚀
