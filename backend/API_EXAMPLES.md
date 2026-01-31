# API Usage Examples

Quick examples for using the Portfolio Admin API.

## Authentication Setup (Optional)

If you want to protect your endpoints, add this to `.env`:
```
API_SECRET_KEY=your-super-secret-key-here-change-in-production
```

## Using the Swagger UI

The easiest way to test the API is through Swagger UI:

1. Start the server: `python -m app.main`
2. Open: http://localhost:8000/docs
3. Click on any endpoint
4. Click "Try it out"
5. Enter data and click "Execute"

## cURL Examples

### Profile Management

**Create a Profile**
```bash
curl -X POST http://localhost:8000/api/admin/profile \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Jane Developer",
    "title": "Full-Stack Engineer",
    "bio": "Building amazing things with code",
    "email": "jane@example.com",
    "location": "New York, NY",
    "github_url": "https://github.com/janedeveloper",
    "linkedin_url": "https://linkedin.com/in/janedeveloper",
    "twitter_url": "https://twitter.com/janedeveloper",
    "portfolio_url": "https://janedeveloper.com"
  }'
```

**Get All Profiles**
```bash
curl http://localhost:8000/api/admin/profile
```

**Get Profile by ID**
```bash
curl http://localhost:8000/api/admin/profile/550e8400-e29b-41d4-a716-446655440000
```

**Update Profile**
```bash
curl -X PUT http://localhost:8000/api/admin/profile/550e8400-e29b-41d4-a716-446655440000 \
  -H "Content-Type: application/json" \
  -d '{
    "bio": "Updated bio here",
    "location": "San Francisco, CA"
  }'
```

**Delete Profile**
```bash
curl -X DELETE http://localhost:8000/api/admin/profile/550e8400-e29b-41d4-a716-446655440000
```

### Project Management

**Create a Project**
```bash
curl -X POST http://localhost:8000/api/admin/projects \
  -H "Content-Type: application/json" \
  -d '{
    "title": "AI Chat Application",
    "description": "Intelligent chatbot with natural language processing",
    "technologies": ["Python", "FastAPI", "React", "TensorFlow"],
    "image_url": "https://example.com/image.jpg",
    "github_url": "https://github.com/janedeveloper/ai-chat",
    "live_url": "https://ai-chat.example.com",
    "featured": true
  }'
```

**Get All Projects (Ordered by newest first)**
```bash
curl http://localhost:8000/api/admin/projects
```

**Get Featured Projects Only**
```bash
curl http://localhost:8000/api/admin/projects/featured
```

**Get Project by ID**
```bash
curl http://localhost:8000/api/admin/projects/550e8400-e29b-41d4-a716-446655440000
```

**Update Project**
```bash
curl -X PUT http://localhost:8000/api/admin/projects/550e8400-e29b-41d4-a716-446655440000 \
  -H "Content-Type: application/json" \
  -d '{
    "featured": false,
    "description": "Updated project description"
  }'
```

**Delete Project**
```bash
curl -X DELETE http://localhost:8000/api/admin/projects/550e8400-e29b-41d4-a716-446655440000
```

### Skills Management

**Create a Skill**
```bash
curl -X POST http://localhost:8000/api/admin/skills \
  -H "Content-Type: application/json" \
  -d '{
    "name": "React",
    "category": "Frontend",
    "proficiency": 95,
    "icon": "react"
  }'
```

**Get All Skills**
```bash
curl http://localhost:8000/api/admin/skills
```

**Get Skills by Category**
```bash
curl http://localhost:8000/api/admin/skills/category/Frontend
```

**Skill Categories Examples**
- Frontend: React, Vue, Angular, TypeScript
- Backend: Python, Node.js, Go, Rust
- Database: PostgreSQL, MongoDB, Redis
- DevOps: Docker, Kubernetes, AWS, Git

**Update Skill Proficiency**
```bash
curl -X PUT http://localhost:8000/api/admin/skills/550e8400-e29b-41d4-a716-446655440000 \
  -H "Content-Type: application/json" \
  -d '{
    "proficiency": 90
  }'
```

**Delete Skill**
```bash
curl -X DELETE http://localhost:8000/api/admin/skills/550e8400-e29b-41d4-a716-446655440000
```

### Resume Management

**Create Resume Entry (Work Experience)**
```bash
curl -X POST http://localhost:8000/api/admin/resume \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Senior Developer",
    "company": "Tech Company Inc",
    "position": "Full-Stack Developer",
    "start_date": "2022-01-15",
    "end_date": null,
    "description": "Led development of microservices, mentored team, improved performance by 40%",
    "is_current": true
  }'
```

**Create Resume Entry (Education)**
```bash
curl -X POST http://localhost:8000/api/admin/resume \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Bachelor of Science in Computer Science",
    "company": "University Name",
    "position": "Computer Science",
    "start_date": "2015-09-01",
    "end_date": "2019-05-31",
    "description": "GPA: 3.8, Relevant coursework: Data Structures, Algorithms, Web Development",
    "is_current": false
  }'
```

**Get All Resume Entries**
```bash
curl http://localhost:8000/api/admin/resume
```

**Get Current Position**
```bash
curl http://localhost:8000/api/admin/resume/current
```

**Get Specific Resume Entry**
```bash
curl http://localhost:8000/api/admin/resume/550e8400-e29b-41d4-a716-446655440000
```

**Update Resume Entry**
```bash
curl -X PUT http://localhost:8000/api/admin/resume/550e8400-e29b-41d4-a716-446655440000 \
  -H "Content-Type: application/json" \
  -d '{
    "description": "Updated responsibilities and achievements"
  }'
```

**Delete Resume Entry**
```bash
curl -X DELETE http://localhost:8000/api/admin/resume/550e8400-e29b-41d4-a716-446655440000
```

## JavaScript/Node.js Examples

### Basic Fetch Examples

**Get All Projects**
```javascript
const API_URL = 'http://localhost:8000';

async function getAllProjects() {
  const response = await fetch(`${API_URL}/api/admin/projects`);
  const data = await response.json();
  console.log(data);
  return data;
}

getAllProjects();
```

**Create a New Project**
```javascript
async function createProject(project) {
  const response = await fetch(`${API_URL}/api/admin/projects`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(project)
  });
  const data = await response.json();
  console.log('Created:', data);
  return data;
}

createProject({
  title: 'My New Project',
  description: 'Amazing project description',
  technologies: ['React', 'Node.js'],
  featured: true
});
```

**Update a Project**
```javascript
async function updateProject(projectId, updates) {
  const response = await fetch(`${API_URL}/api/admin/projects/${projectId}`, {
    method: 'PUT',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(updates)
  });
  const data = await response.json();
  console.log('Updated:', data);
  return data;
}

updateProject('550e8400-e29b-41d4-a716-446655440000', {
  featured: false
});
```

**Delete a Project**
```javascript
async function deleteProject(projectId) {
  const response = await fetch(`${API_URL}/api/admin/projects/${projectId}`, {
    method: 'DELETE'
  });
  console.log('Deleted, status:', response.status);
  return response.ok;
}

deleteProject('550e8400-e29b-41d4-a716-446655440000');
```

## React Component Example

```typescript
import { useState, useEffect } from 'react';

const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

function ProjectsList() {
  const [projects, setProjects] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchProjects();
  }, []);

  async function fetchProjects() {
    try {
      const response = await fetch(`${API_URL}/api/admin/projects`);
      const data = await response.json();
      setProjects(data);
    } catch (error) {
      console.error('Error fetching projects:', error);
    } finally {
      setLoading(false);
    }
  }

  async function deleteProject(id) {
    try {
      const response = await fetch(`${API_URL}/api/admin/projects/${id}`, {
        method: 'DELETE'
      });
      if (response.ok) {
        setProjects(projects.filter(p => p.id !== id));
      }
    } catch (error) {
      console.error('Error deleting project:', error);
    }
  }

  if (loading) return <div>Loading...</div>;

  return (
    <div>
      <h1>My Projects</h1>
      <div className="projects-grid">
        {projects.map(project => (
          <div key={project.id} className="project-card">
            <h3>{project.title}</h3>
            <p>{project.description}</p>
            <div className="technologies">
              {project.technologies.map(tech => (
                <span key={tech}>{tech}</span>
              ))}
            </div>
            {project.featured && <span className="featured">Featured</span>}
            <button onClick={() => deleteProject(project.id)}>Delete</button>
          </div>
        ))}
      </div>
    </div>
  );
}

export default ProjectsList;
```

## Environment Variables

Create a `.env.local` file in your React/Next.js app:

```
REACT_APP_API_URL=http://localhost:8000
# or for Next.js
NEXT_PUBLIC_API_URL=http://localhost:8000
```

Then use:
```typescript
const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';
```

## Response Formats

### Success Response (201 Created)
```json
{
  "id": "550e8400-e29b-41d4-a716-446655440000",
  "title": "My Project",
  "description": "Project description",
  "technologies": ["React", "Node.js"],
  "featured": true,
  "github_url": "https://github.com/...",
  "live_url": "https://...",
  "created_at": "2024-01-20T10:30:00.000Z",
  "updated_at": "2024-01-20T10:30:00.000Z"
}
```

### Error Response (404 Not Found)
```json
{
  "detail": "Project not found"
}
```

### Error Response (422 Validation Error)
```json
{
  "detail": [
    {
      "loc": ["body", "title"],
      "msg": "field required",
      "type": "value_error.missing"
    }
  ]
}
```

## Status Codes

- `200 OK` - Request successful
- `201 Created` - Resource created successfully
- `204 No Content` - Resource deleted successfully
- `400 Bad Request` - Invalid input
- `404 Not Found` - Resource not found
- `500 Internal Server Error` - Server error

## Testing with Postman

1. Download [Postman](https://www.postman.com/downloads/)
2. Create new requests:
   - Method: POST/GET/PUT/DELETE
   - URL: http://localhost:8000/api/admin/...
   - Body (for POST/PUT): JSON raw
3. Save requests in a collection for reuse

## Debugging Tips

**Check API is running:**
```bash
curl http://localhost:8000/health
# Should return: {"status": "ok"}
```

**Check API documentation:**
Visit http://localhost:8000/docs in browser

**Check specific endpoint:**
```bash
curl http://localhost:8000/api/admin/projects
```

**Check error logs:**
Watch the terminal where you ran `python -m app.main`

## Performance Tips

- Use `/api/admin/projects/featured` instead of filtering in frontend
- Use `/api/admin/skills/category/{category}` for category filtering
- Use `/api/admin/resume/current` to get current position only
- All queries are ordered optimally by the backend

Enjoy building! 🚀
