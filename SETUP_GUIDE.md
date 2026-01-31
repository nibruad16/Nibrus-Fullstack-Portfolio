# 🚀 Full Stack Setup Guide

Complete setup for your **Next.js frontend + FastAPI backend** portfolio.

## 📋 Prerequisites

- **Node.js** (18+) - For frontend
- **Python** (3.9+) - For backend  
- **Git** - For version control
- **Supabase Account** (free) - For database

## 🎯 Total Setup Time: ~60 minutes

```
Prerequisites:        5 min
Frontend Setup:      15 min
Backend Setup:       25 min
Testing & Connect:   15 min
────────────────────────
Total:               60 min
```

---

## ✅ Phase 1: Prerequisites (5 min)

### Check Your System

```bash
# Check Node.js
node --version
# Should be v18+

# Check Python
python --version
# Should be 3.9+

# Check npm or pnpm
npm --version
# or pnpm --version
```

### Create Supabase Project

1. Go to [supabase.com](https://supabase.com)
2. Sign up (free account)
3. Create new project
4. Wait for initialization
5. Go to **Settings > API**
6. Copy:
   - Project URL
   - `anon` public key

**Save these!** You'll need them for backend.

---

## ✅ Phase 2: Frontend Setup (15 min)

### Step 1: Navigate to Frontend

```bash
cd aesthetic-portfolio/frontend
```

### Step 2: Install Dependencies

```bash
npm install
# or if using pnpm
pnpm install
```

**Time**: 5-10 minutes (downloading packages)

### Step 3: Create Environment File

```bash
# Create .env.local
echo "NEXT_PUBLIC_API_URL=http://localhost:8000" > .env.local
```

Or manually create `frontend/.env.local`:
```
NEXT_PUBLIC_API_URL=http://localhost:8000
```

### Step 4: Start Development Server

```bash
npm run dev
# or pnpm dev
```

**Expected output:**
```
▲ Next.js 16.0.10
- Local:        http://localhost:3000
```

### Step 5: Verify Frontend Works

1. Open browser: http://localhost:3000
2. You should see your portfolio website
3. ✅ Frontend is working!

---

## ✅ Phase 3: Backend Setup (25 min)

### Step 1: Navigate to Backend

```bash
# From root folder
cd backend
```

### Step 2: Install Python Dependencies

```bash
pip install -r requirements.txt
```

**Time**: 5-10 minutes

### Step 3: Setup Environment File

```bash
# Copy template
cp .env.example .env
```

Then edit `backend/.env` with your Supabase credentials:

```
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_KEY=your-anon-key-here
API_PORT=8000
API_HOST=0.0.0.0
CORS_ORIGINS=http://localhost:3000,http://localhost:3001
ENVIRONMENT=development
```

### Step 4: Create Database Tables

1. Go to [Supabase Dashboard](https://supabase.com)
2. Open your project
3. Go to **SQL Editor**
4. Click **+ New Query**
5. Copy everything from `backend/SETUP_TABLES.sql`
6. Paste into SQL Editor
7. Click **RUN**
8. Wait for success message

**This creates all 4 tables:**
- profiles
- projects
- skills
- resume_entries

### Step 5: Start Backend Server

```bash
python -m app.main
```

**Expected output:**
```
🚀 FastAPI server starting...
INFO:     Uvicorn running on http://0.0.0.0:8000
```

### Step 6: Verify Backend Works

1. Open: http://localhost:8000/docs
2. You should see **Swagger UI** with all endpoints
3. ✅ Backend is working!

---

## ✅ Phase 4: Connect Frontend & Backend (15 min)

### Step 1: Test API from Frontend

The API URL is already configured in `frontend/.env.local`:
```
NEXT_PUBLIC_API_URL=http://localhost:8000
```

### Step 2: Add Sample Data via API

Use Swagger UI at http://localhost:8000/docs:

**Create a Profile:**
1. Click **POST /api/admin/profile**
2. Click **Try it out**
3. Enter:
   ```json
   {
     "name": "Your Name",
     "title": "Full-Stack Developer",
     "bio": "My portfolio",
     "email": "your@email.com"
   }
   ```
4. Click **Execute**

**Create a Project:**
1. Click **POST /api/admin/projects**
2. Click **Try it out**
3. Enter:
   ```json
   {
     "title": "My Project",
     "description": "Amazing project",
     "technologies": ["React", "Node.js"],
     "featured": true
   }
   ```
4. Click **Execute**

### Step 3: Fetch Data in Frontend

The frontend will automatically fetch from the API. Check:
- Profile section
- Projects section
- Skills section
- Resume section

All pull from your backend!

---

## 🧪 Testing

### Both Servers Running?

```bash
# Terminal 1 (Frontend)
cd frontend
npm run dev
# http://localhost:3000

# Terminal 2 (Backend)  
cd backend
python -m app.main
# http://localhost:8000/docs
```

### Test Checklist

- ✅ Frontend loads at http://localhost:3000
- ✅ Backend docs at http://localhost:8000/docs
- ✅ Health check: http://localhost:8000/health
- ✅ Can create data via API
- ✅ Frontend displays data

### Common Issues

| Issue | Solution |
|-------|----------|
| Port 3000 in use | `npm run dev -- -p 3001` |
| Port 8000 in use | `python -m app.main --port 8001` |
| Module not found | Reinstall: `pip install -r requirements.txt` |
| DB connection error | Check .env credentials |
| CORS error | Check CORS_ORIGINS in .env |

---

## 📝 Adding Your Portfolio Content

### Via API (Swagger UI)

1. Open http://localhost:8000/docs
2. Create entries for each section
3. Frontend auto-refreshes

### Via Supabase Dashboard

1. Open Supabase project
2. Go to Table Editor
3. Add/edit rows directly

---

## 🚀 Production Deployment

### Frontend to Vercel

```bash
# Push to GitHub first
git push

# Then deploy from Vercel dashboard
# Set environment variables:
NEXT_PUBLIC_API_URL=https://your-api.com
```

### Backend to Railway

```bash
# Create account at railway.app
# Connect GitHub
# Set environment variables in Railway dashboard
# Deploy with one click
```

### Update CORS in Production

Change `backend/.env`:
```
CORS_ORIGINS=https://your-portfolio.com
```

Then redeploy backend.

---

## 📦 Project Structure

```
aesthetic-portfolio/
├── frontend/
│   ├── app/
│   ├── components/
│   ├── public/
│   ├── package.json
│   └── .env.local
│
├── backend/
│   ├── app/
│   ├── requirements.txt
│   └── .env
│
└── README.md
```

---

## 💡 Development Tips

### Frontend Development
- Edit components in `frontend/components/`
- Styles in `frontend/styles/`
- Hot reload on save
- Test at http://localhost:3000

### Backend Development
- Edit routes in `backend/app/routes/`
- Edit services in `backend/app/services/`
- Hot reload on save
- Test at http://localhost:8000/docs

### Adding Features
1. Add database fields in Supabase
2. Update backend schema
3. Add API endpoint
4. Update frontend components

---

## 📚 Documentation

| Document | Purpose |
|----------|---------|
| `README.md` | Project overview |
| `backend/README.md` | Full API documentation |
| `backend/QUICK_START.md` | Backend setup guide |
| `backend/API_EXAMPLES.md` | Code examples |
| `backend/STRUCTURE.md` | Code structure |

---

## ✅ Success Checklist

- ✅ Frontend running on :3000
- ✅ Backend running on :8000
- ✅ Database tables created
- ✅ Can create data via API
- ✅ Frontend displays data
- ✅ Environment files configured
- ✅ Git repository initialized

---

## 🎉 You're Ready!

Your full-stack portfolio is now:
- **Running locally** ✅
- **Connected** ✅
- **Data-driven** ✅
- **Ready to deploy** ✅

### Next Steps

1. Add your portfolio content via Swagger UI
2. Customize frontend styling
3. Deploy to production
4. Add authentication (optional)

---

## 📞 Quick Help

**Frontend won't start?**
→ `cd frontend && npm install`

**Backend won't start?**
→ `cd backend && pip install -r requirements.txt`

**DB connection failed?**
→ Check SUPABASE_URL and SUPABASE_KEY in backend/.env

**Can't see data?**
→ Make sure both servers are running

**Port already in use?**
→ Change port: `npm run dev -- -p 3001`

---

**Total Time**: ~60 minutes  
**Result**: Fully functional full-stack portfolio  
**Status**: Production-ready!

Happy building! 🚀
