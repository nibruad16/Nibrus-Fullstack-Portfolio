from fastapi import APIRouter, HTTPException, status
from app.schemas.project import ProjectCreate, ProjectUpdate, ProjectResponse
from app.services.project import ProjectService

router = APIRouter(prefix="/api/admin/projects", tags=["admin", "projects"])


@router.get("", response_model=list[ProjectResponse])
async def get_projects():
    """Get all projects"""
    try:
        projects = await ProjectService.get_all_projects()
        return projects
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/featured", response_model=list[ProjectResponse])
async def get_featured_projects():
    """Get featured projects"""
    try:
        projects = await ProjectService.get_featured_projects()
        return projects
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{project_id}", response_model=ProjectResponse)
async def get_project(project_id: str):
    """Get a specific project"""
    try:
        project = await ProjectService.get_project(project_id)
        if not project:
            raise HTTPException(status_code=404, detail="Project not found")
        return project
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("", response_model=ProjectResponse, status_code=status.HTTP_201_CREATED)
async def create_project(project: ProjectCreate):
    """Create a new project"""
    try:
        new_project = await ProjectService.create_project(project)
        if not new_project:
            raise HTTPException(status_code=400, detail="Failed to create project")
        return new_project
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.put("/{project_id}", response_model=ProjectResponse)
async def update_project(project_id: str, project: ProjectUpdate):
    """Update a project"""
    try:
        existing = await ProjectService.get_project(project_id)
        if not existing:
            raise HTTPException(status_code=404, detail="Project not found")
        
        updated = await ProjectService.update_project(project_id, project)
        if not updated:
            raise HTTPException(status_code=400, detail="Failed to update project")
        return updated
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/{project_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_project(project_id: str):
    """Delete a project"""
    try:
        existing = await ProjectService.get_project(project_id)
        if not existing:
            raise HTTPException(status_code=404, detail="Project not found")
        
        await ProjectService.delete_project(project_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
