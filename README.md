# 🎨 Aesthetic Portfolio - Full Stack

Complete portfolio application with **Next.js frontend** and **FastAPI backend**.

```
aesthetic-portfolio/
├── 📱 frontend/              Next.js Portfolio Website
│   ├── app/                  App Router & pages
│   ├── components/           React components
│   ├── hooks/                Custom hooks
│   ├── lib/                  Utilities
│   ├── public/               Static assets
│   ├── styles/               CSS styling
│   ├── package.json          Dependencies
│   └── (config files)
│
└── 🔧 backend/               FastAPI Admin API
    ├── app/                  Python application
    ├── requirements.txt      Dependencies
    ├── .env.example          Config template
    ├── SETUP_TABLES.sql      Database schema
    └── (documentation)
```

## 🚀 Quick Start

### Frontend (Portfolio Website)

```bash
cd frontend

# Install dependencies
npm install
# or
pnpm install

# Run development server
npm run dev
# or
pnpm dev

# Visit http://localhost:3000
```

### Backend (Admin API)

```bash
cd backend

# Install dependencies
pip install -r requirements.txt

# Setup .env (copy .env.example)
cp .env.example .env

# Add your Supabase credentials to .env
# Then create database tables using SETUP_TABLES.sql

# Run API server
python -m app.main

# Visit http://localhost:8000/docs
```

## 📖 Documentation

### Frontend
- Uses **Next.js 16** with **TypeScript**
- **Tailwind CSS** for styling
- **Radix UI** components
- Dark mode with **next-themes**

### Backend
- **FastAPI** with async support
- **Supabase** PostgreSQL database
- **Pydantic** validation
- **42 API endpoints** for full content management

See respective README files:
- `frontend/README.md` (if exists)
- `backend/README.md` - Complete API docs
- `backend/QUICK_START.md` - Backend setup guide

## 🎯 Project Structure

### Frontend Features
- ✅ Beautiful, responsive portfolio site
- ✅ Dark mode support
- ✅ Smooth scrolling navigation
- ✅ Display profile, projects, skills, resume
- ✅ Static generation with dynamic updates

### Backend Features
- ✅ Admin API for content management
- ✅ Profile, Projects, Skills, Resume endpoints
- ✅ Full CRUD operations
- ✅ Auto-generated API documentation
- ✅ Production-ready code

## 🔗 Connecting Frontend & Backend

### Environment Variables

**Frontend** (`frontend/.env.local`):
```
NEXT_PUBLIC_API_URL=http://localhost:8000
# For production:
# NEXT_PUBLIC_API_URL=https://your-api.com
```

**Backend** (`backend/.env`):
```
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_KEY=your-anon-key
CORS_ORIGINS=http://localhost:3000
# For production:
# CORS_ORIGINS=https://your-portfolio.com
```

## 📱 Frontend Setup Steps

1. **Navigate to frontend folder**
   ```bash
   cd frontend
   ```

2. **Install dependencies**
   ```bash
   npm install
   # or pnpm install
   ```

3. **Create environment file**
   ```bash
   # Copy example if exists
   cp .env.example .env.local
   ```

4. **Start development server**
   ```bash
   npm run dev
   ```

5. **Build for production**
   ```bash
   npm run build
   npm start
   ```

## 🔧 Backend Setup Steps

1. **Navigate to backend folder**
   ```bash
   cd backend
   ```

2. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment**
   ```bash
   cp .env.example .env
   # Edit .env with Supabase credentials
   ```

4. **Create database tables**
   - Go to Supabase SQL Editor
   - Run contents of `SETUP_TABLES.sql`

5. **Start development server**
   ```bash
   python -m app.main
   ```

## 🌐 Deployment

### Frontend
- **Vercel** - Recommended for Next.js
- **Netlify** - Great alternative
- **GitHub Pages** - Static export
- Any Node.js hosting

### Backend
- **Railway** - Simple Python deployment
- **Render** - Good alternative
- **Heroku** - Classic hosting
- **AWS Lambda** - Serverless
- Any Python hosting

## 📚 Documentation Links

### Frontend
- Next.js Docs: https://nextjs.org
- Tailwind CSS: https://tailwindcss.com
- Radix UI: https://radix-ui.com

### Backend
- FastAPI Docs: https://fastapi.tiangolo.com
- Supabase Docs: https://supabase.com/docs
- Pydantic: https://docs.pydantic.dev

See detailed guides:
- `backend/QUICK_START.md`
- `backend/README.md`
- `backend/API_EXAMPLES.md`

## 🎓 Architecture

```
┌─────────────────────────┐
│   User Browser          │
└────────────┬────────────┘
             ↓
┌─────────────────────────┐
│ Frontend (Next.js)      │  (localhost:3000)
│ - Display portfolio     │
│ - Beautiful UI          │
│ - Static + Dynamic      │
└────────────┬────────────┘
             ↓
    (API calls via fetch)
             ↓
┌─────────────────────────┐
│ Backend (FastAPI)       │  (localhost:8000)
│ - Manage content        │
│ - CRUD operations       │
│ - Auto-docs             │
└────────────┬────────────┘
             ↓
┌─────────────────────────┐
│ Database (Supabase)     │
│ - PostgreSQL            │
│ - Real-time ready       │
└─────────────────────────┘
```

## 🔐 Security

- **Frontend**: No sensitive data stored
- **Backend**: Environment variables for secrets
- **Database**: Supabase RLS policies
- **CORS**: Configured for secure requests
- **Secrets**: Never commit .env files

## 🚀 Development Workflow

1. **Develop Frontend**
   - Edit components in `frontend/components/`
   - Test at http://localhost:3000

2. **Develop Backend**
   - Edit routes in `backend/app/routes/`
   - Test at http://localhost:8000/docs

3. **Add Content**
   - Create profile, projects, skills via API
   - Frontend fetches and displays

4. **Deploy**
   - Frontend to Vercel/Netlify
   - Backend to Railway/Render
   - Update CORS origins

## 💡 Tips

- **Hot Reload**: Both frontend and backend support live reload
- **API Testing**: Use Swagger UI at `/docs` instead of cURL
- **Database**: Manage in Supabase dashboard
- **Environment**: Keep .env files in .gitignore
- **Versioning**: Tag releases as you deploy

## 📞 Support

- **Frontend issues**: Check Next.js docs
- **Backend issues**: Check `backend/README.md`
- **Setup issues**: Check `backend/QUICK_START.md`
- **API questions**: Check `backend/API_EXAMPLES.md`

## 📦 Version Info

- **Frontend**: Next.js 16, React, TypeScript
- **Backend**: FastAPI, Supabase, PostgreSQL
- **Deployment**: Ready for production

---

**Status**: ✅ Complete & Production-Ready

**Total**: 70+ files, 2000+ lines of code, 10+ guides

**Next Step**: Start with `cd frontend && npm install`

Happy coding! 🎉
