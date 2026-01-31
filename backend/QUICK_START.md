# Quick Start Guide for Backend Setup

## Step 1: Set Up Supabase

1. Go to [supabase.com](https://supabase.com) and create a free account
2. Create a new project (choose a region close to you)
3. Wait for the project to initialize
4. Go to **Settings > API** and copy:
   - Project URL
   - `anon` / public API Key

## Step 2: Configure Environment

1. In the `backend` folder, copy `.env.example` to `.env`:
```bash
cp .env.example .env
```

2. Edit `.env` and add your Supabase credentials:
```
SUPABASE_URL=https://your-project-id.supabase.co
SUPABASE_KEY=your-anon-key-here
CORS_ORIGINS=http://localhost:3000,http://localhost:3001
```

## Step 3: Create Database Tables

1. In Supabase dashboard, go to **SQL Editor**
2. Click **+ New Query**
3. Copy and run each SQL script from `SETUP_TABLES.sql`
4. Click **RUN** for each table creation

Or use this single command to create all tables:

```sql
-- Profiles Table
create table if not exists profiles (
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

-- Projects Table
create table if not exists projects (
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

-- Skills Table
create table if not exists skills (
  id uuid default uuid_generate_v4() primary key,
  name text not null,
  category text not null,
  proficiency integer default 50,
  icon text,
  created_at timestamp with time zone default timezone('utc'::text, now()) not null,
  updated_at timestamp with time zone default timezone('utc'::text, now()) not null
);

-- Resume Entries Table
create table if not exists resume_entries (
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

## Step 4: Install Dependencies

```bash
cd backend
pip install -r requirements.txt
```

## Step 5: Run the Server

```bash
python -m app.main
```

You should see:
```
🚀 FastAPI server starting...
INFO:     Uvicorn running on http://0.0.0.0:8000
```

## Step 6: Test the API

1. **API Documentation**: Visit http://localhost:8000/docs
2. **Health Check**: http://localhost:8000/health
3. **Root Endpoint**: http://localhost:8000/

## Example: Add Your First Profile

In the Swagger UI at http://localhost:8000/docs:

1. Click on **POST /api/admin/profile**
2. Click **Try it out**
3. Replace the example with:
```json
{
  "name": "Your Name",
  "title": "Full-Stack Developer",
  "bio": "Passionate developer building amazing things",
  "email": "your@email.com",
  "github_url": "https://github.com/yourname"
}
```
4. Click **Execute**

## Connecting Frontend

Update your Next.js app to use the backend:

```typescript
// Example in your components
const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

async function getProfile() {
  const response = await fetch(`${API_URL}/api/admin/profile`);
  return response.json();
}
```

## Troubleshooting

**Port 8000 already in use?**
```bash
python -m app.main --port 8001
```

**Import errors?**
```bash
# Make sure you're in the backend directory
cd backend

# Set PYTHONPATH
set PYTHONPATH=%cd% (Windows)
export PYTHONPATH=$(pwd) (Mac/Linux)

# Then run
python -m app.main
```

**Supabase connection failed?**
- Check URL and Key are correct
- Ensure they're in `.env` (not `.env.example`)
- Restart the server after changing `.env`

## Next Steps

1. Create an admin panel in your Next.js app to manage content
2. Add authentication to the API
3. Deploy backend to production (Vercel, Railway, Render, Heroku)
4. Update frontend CORS_ORIGINS for production domain

For more details, see [README.md](./README.md)
