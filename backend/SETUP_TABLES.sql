-- Portfolio Admin Backend Database Setup
-- Run these queries in Supabase SQL Editor

-- Enable UUID extension if not already enabled
create extension if not exists "uuid-ossp";

-- ============================================
-- PROFILES TABLE
-- ============================================
-- Stores main portfolio profile information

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

-- Create index for faster queries
create index if not exists idx_profiles_email on profiles(email);

-- ============================================
-- PROJECTS TABLE
-- ============================================
-- Stores portfolio projects with metadata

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

-- Create indexes for common queries
create index if not exists idx_projects_featured on projects(featured);
create index if not exists idx_projects_created_at on projects(created_at desc);

-- ============================================
-- SKILLS TABLE
-- ============================================
-- Stores technical skills organized by category

create table if not exists skills (
  id uuid default uuid_generate_v4() primary key,
  name text not null,
  category text not null,
  proficiency integer default 50 check (proficiency >= 0 and proficiency <= 100),
  icon text,
  created_at timestamp with time zone default timezone('utc'::text, now()) not null,
  updated_at timestamp with time zone default timezone('utc'::text, now()) not null
);

-- Create indexes for category queries
create index if not exists idx_skills_category on skills(category);
create index if not exists idx_skills_name on skills(name);

-- ============================================
-- RESUME_ENTRIES TABLE
-- ============================================
-- Stores work experience and education entries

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

-- Create indexes for date and current position queries
create index if not exists idx_resume_is_current on resume_entries(is_current);
create index if not exists idx_resume_start_date on resume_entries(start_date desc);

-- ============================================
-- SAMPLE DATA (Optional - Remove in production)
-- ============================================

-- Insert sample profile
insert into profiles (name, title, bio, email, location, github_url, linkedin_url, twitter_url)
values (
  'John Developer',
  'Full-Stack Developer',
  'Passionate about building scalable web applications with modern technologies',
  'john@example.com',
  'San Francisco, CA',
  'https://github.com/johndeveloper',
  'https://linkedin.com/in/johndeveloper',
  'https://twitter.com/johndeveloper'
) on conflict do nothing;

-- Insert sample skills
insert into skills (name, category, proficiency, icon)
values
  ('React', 'Frontend', 90, 'react'),
  ('TypeScript', 'Frontend', 85, 'typescript'),
  ('Next.js', 'Frontend', 90, 'nextjs'),
  ('Node.js', 'Backend', 88, 'nodejs'),
  ('Python', 'Backend', 80, 'python'),
  ('FastAPI', 'Backend', 85, 'fastapi'),
  ('PostgreSQL', 'Database', 85, 'postgresql'),
  ('MongoDB', 'Database', 75, 'mongodb'),
  ('Docker', 'DevOps', 80, 'docker'),
  ('Git', 'DevOps', 95, 'git'),
  ('AWS', 'DevOps', 75, 'aws'),
  ('Supabase', 'Database', 85, 'supabase')
on conflict do nothing;

-- Insert sample projects
insert into projects (title, description, technologies, featured, github_url, live_url)
values
  (
    'E-Commerce Platform',
    'Full-stack e-commerce application with payment integration, inventory management, and admin dashboard',
    array['React', 'Node.js', 'PostgreSQL', 'Stripe'],
    true,
    'https://github.com/johndeveloper/ecommerce',
    'https://ecommerce-demo.example.com'
  ),
  (
    'Social Media Analytics',
    'Real-time analytics dashboard for social media metrics with data visualization',
    array['React', 'D3.js', 'Node.js', 'MongoDB'],
    true,
    'https://github.com/johndeveloper/analytics',
    'https://analytics-demo.example.com'
  ),
  (
    'AI Chat Application',
    'Intelligent chatbot with NLP capabilities and machine learning integration',
    array['Python', 'FastAPI', 'React', 'TensorFlow'],
    false,
    'https://github.com/johndeveloper/ai-chat',
    'https://ai-chat-demo.example.com'
  )
on conflict do nothing;

-- Insert sample resume entries
insert into resume_entries (title, position, company, start_date, end_date, description, is_current)
values
  (
    'Senior Full-Stack Developer',
    'Lead Developer',
    'Tech Innovations Inc',
    '2021-06-01',
    null,
    'Leading development of microservices architecture, mentoring junior developers, and architecting scalable solutions. Responsible for code quality, performance optimization, and technical decision making.',
    true
  ),
  (
    'Full-Stack Developer',
    'Developer',
    'Digital Solutions Ltd',
    '2019-03-15',
    '2021-05-31',
    'Developed and maintained multiple web applications using React and Node.js. Implemented RESTful APIs, optimized database queries, and improved application performance by 40%.',
    false
  ),
  (
    'Junior Developer',
    'Web Developer',
    'StartUp Labs',
    '2017-09-01',
    '2019-02-28',
    'Built responsive web interfaces using HTML, CSS, and JavaScript. Collaborated with designers and backend developers to create seamless user experiences.',
    false
  )
on conflict do nothing;

-- ============================================
-- ROW LEVEL SECURITY (Optional but Recommended)
-- ============================================
-- Enable RLS for production security

alter table profiles enable row level security;
alter table projects enable row level security;
alter table skills enable row level security;
alter table resume_entries enable row level security;

-- Allow public read access (adjust as needed)
create policy "Allow public read profiles" on profiles for select using (true);
create policy "Allow public read projects" on projects for select using (true);
create policy "Allow public read skills" on skills for select using (true);
create policy "Allow public read resume" on resume_entries for select using (true);

-- For admin access (you can set up auth in your API)
-- This is a simple example - in production, implement proper authentication
