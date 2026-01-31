# Portfolio Admin Backend API

A FastAPI backend for managing portfolio content with Supabase database integration.

## Architecture

```
backend/
├── app/
│   ├── core/           # Configuration and settings
│   ├── models/         # Database models
│   ├── schemas/        # Pydantic request/response schemas
│   ├── database/       # Database connection and client
│   ├── services/       # Business logic layer
│   ├── routes/         # API endpoints
│   └── main.py         # FastAPI application entry point
├── requirements.txt    # Python dependencies
├── .env.example       # Environment variables template
└── README.md          # This file
```

## Features

- **Profile Management**: Update name, title, bio, and social links
- **Projects Management**: Create, read, update, delete projects with featured flag
- **Skills Management**: Organize skills by category with proficiency levels
- **Resume Management**: Manage work experience and education entries
- **Clean Architecture**: Separated concerns with services, schemas, and routes
- **Supabase Integration**: Real-time database with built-in authentication support
- **CORS Enabled**: Configured for local and production environments
- **API Documentation**: Auto-generated Swagger UI documentation

## Setup Instructions

### 1. Prerequisites

- Python 3.9+
- pip or pipenv
- Supabase account (free at supabase.com)

### 2. Installation

1. Create Supabase project:
   - Go to [supabase.com](https://supabase.com)
   - Create a new project
   - Get your URL and API Key from Settings > API

2. Install dependencies:
```bash
cd backend
pip install -r requirements.txt
```

3. Create `.env` file:
```bash
cp .env.example .env
```

4. Update `.env` with your Supabase credentials:
```
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_KEY=your-api-key-here
CORS_ORIGINS=http://localhost:3000,http://localhost:3001
```

### 3. Database Setup

Create the following tables in your Supabase project using SQL editor:

#### Profiles Table
```sql
create table profiles (
  id uuid default uuid_generate_v4() primary key,
  name text not null,
  title text not null,
  bio text not null,
  email text not null,
  location text default '',
  github_url text,
  linkedin_url text,
  twitter_url text,
  portfolio_url text,
  created_at timestamp with time zone default timezone('utc'::text, now()) not null,
  updated_at timestamp with time zone default timezone('utc'::text, now()) not null
);
```

#### Projects Table
```sql
create table projects (
  id uuid default uuid_generate_v4() primary key,
  title text not null,
  description text not null,
  image_url text,
  github_url text,
  live_url text,
  technologies text[] default array[]::text[],
  featured boolean default false,
  created_at timestamp with time zone default timezone('utc'::text, now()) not null,
  updated_at timestamp with time zone default timezone('utc'::text, now()) not null
);
```

#### Skills Table
```sql
create table skills (
  id uuid default uuid_generate_v4() primary key,
  name text not null,
  category text not null,
  proficiency integer default 50,
  icon text,
  created_at timestamp with time zone default timezone('utc'::text, now()) not null,
  updated_at timestamp with time zone default timezone('utc'::text, now()) not null
);
```

#### Resume Entries Table
```sql
create table resume_entries (
  id uuid default uuid_generate_v4() primary key,
  title text not null,
  company text not null,
  position text not null,
  start_date text not null,
  end_date text,
  description text not null,
  is_current boolean default false,
  created_at timestamp with time zone default timezone('utc'::text, now()) not null,
  updated_at timestamp with time zone default timezone('utc'::text, now()) not null
);
```

### 4. Running the Server

```bash
python -m app.main
```

Or using uvicorn directly:
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`

API Documentation (Swagger UI): `http://localhost:8000/docs`

## API Endpoints

### Profile
- `GET /api/admin/profile` - Get all profiles
- `GET /api/admin/profile/{id}` - Get profile by ID
- `POST /api/admin/profile` - Create profile
- `PUT /api/admin/profile/{id}` - Update profile
- `DELETE /api/admin/profile/{id}` - Delete profile

### Projects
- `GET /api/admin/projects` - Get all projects
- `GET /api/admin/projects/featured` - Get featured projects
- `GET /api/admin/projects/{id}` - Get project by ID
- `POST /api/admin/projects` - Create project
- `PUT /api/admin/projects/{id}` - Update project
- `DELETE /api/admin/projects/{id}` - Delete project

### Skills
- `GET /api/admin/skills` - Get all skills
- `GET /api/admin/skills/category/{category}` - Get skills by category
- `GET /api/admin/skills/{id}` - Get skill by ID
- `POST /api/admin/skills` - Create skill
- `PUT /api/admin/skills/{id}` - Update skill
- `DELETE /api/admin/skills/{id}` - Delete skill

### Resume
- `GET /api/admin/resume` - Get all resume entries
- `GET /api/admin/resume/current` - Get current position
- `GET /api/admin/resume/{id}` - Get resume entry by ID
- `POST /api/admin/resume` - Create resume entry
- `PUT /api/admin/resume/{id}` - Update resume entry
- `DELETE /api/admin/resume/{id}` - Delete resume entry

## Example Requests

### Create a Profile
```bash
curl -X POST http://localhost:8000/api/admin/profile \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Doe",
    "title": "Full-Stack Developer",
    "bio": "Passionate about building great software",
    "email": "john@example.com",
    "github_url": "https://github.com/johndoe"
  }'
```

### Create a Project
```bash
curl -X POST http://localhost:8000/api/admin/projects \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Amazing Project",
    "description": "Built with React and Node.js",
    "technologies": ["React", "Node.js", "PostgreSQL"],
    "github_url": "https://github.com/johndoe/project",
    "live_url": "https://project.example.com",
    "featured": true
  }'
```

### Add a Skill
```bash
curl -X POST http://localhost:8000/api/admin/skills \
  -H "Content-Type: application/json" \
  -d '{
    "name": "React",
    "category": "Frontend",
    "proficiency": 90,
    "icon": "react"
  }'
```

### Add Resume Entry
```bash
curl -X POST http://localhost:8000/api/admin/resume \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Senior Developer",
    "company": "Tech Company",
    "position": "Full-Stack Developer",
    "start_date": "2022-01-01",
    "description": "Led development of multiple projects",
    "is_current": true
  }'
```

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| SUPABASE_URL | Supabase project URL | Required |
| SUPABASE_KEY | Supabase API key | Required |
| API_PORT | Server port | 8000 |
| API_HOST | Server host | 0.0.0.0 |
| CORS_ORIGINS | CORS allowed origins | http://localhost:3000,http://localhost:3001 |
| ENVIRONMENT | Environment mode | development |

## Development

### Adding a New Feature

1. Create schema in `app/schemas/`
2. Create service in `app/services/`
3. Create routes in `app/routes/`
4. Include router in `app/main.py`

### Running Tests

```bash
pytest
```

## Deployment

### Docker

Create a `Dockerfile`:
```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["python", "-m", "app.main"]
```

Build and run:
```bash
docker build -t portfolio-api .
docker run -p 8000:8000 --env-file .env portfolio-api
```

### Vercel/Railway/Render

1. Push to GitHub
2. Connect repository to your deployment service
3. Set environment variables
4. Deploy

## Troubleshooting

**Import errors**: Make sure you're running from the `backend` directory with Python path set correctly.

**Supabase connection**: Verify your URL and API key are correct in `.env`.

**CORS errors**: Check `CORS_ORIGINS` in `.env` matches your frontend URL.

## License

MIT
