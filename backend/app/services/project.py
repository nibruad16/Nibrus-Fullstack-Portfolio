from app.database.supabase import db
from app.schemas.project import ProjectCreate, ProjectUpdate
from typing import List, Optional


class ProjectService:
    """Project service for database operations"""
    
    TABLE_NAME = "projects"
    
    @staticmethod
    async def get_project(project_id: str) -> Optional[dict]:
        """Get a project by ID"""
        try:
            response = db.get_table(ProjectService.TABLE_NAME).select("*").eq("id", project_id).execute()
            return response.data[0] if response.data else None
        except Exception as e:
            raise Exception(f"Error fetching project: {str(e)}")
    
    @staticmethod
    async def get_all_projects() -> List[dict]:
        """Get all projects"""
        try:
            response = db.get_table(ProjectService.TABLE_NAME).select("*").order("created_at", desc=True).execute()
            return response.data
        except Exception as e:
            raise Exception(f"Error fetching projects: {str(e)}")
    
    @staticmethod
    async def get_featured_projects() -> List[dict]:
        """Get featured projects"""
        try:
            response = db.get_table(ProjectService.TABLE_NAME).select("*").eq("featured", True).order("created_at", desc=True).execute()
            return response.data
        except Exception as e:
            raise Exception(f"Error fetching featured projects: {str(e)}")
    
    @staticmethod
    async def create_project(project: ProjectCreate) -> dict:
        """Create a new project"""
        try:
            data = project.model_dump()
            response = db.get_table(ProjectService.TABLE_NAME).insert(data).execute()
            return response.data[0] if response.data else None
        except Exception as e:
            raise Exception(f"Error creating project: {str(e)}")
    
    @staticmethod
    async def update_project(project_id: str, project: ProjectUpdate) -> dict:
        """Update a project"""
        try:
            data = project.model_dump(exclude_unset=True)
            if not data:
                return await ProjectService.get_project(project_id)
            
            response = db.get_table(ProjectService.TABLE_NAME).update(data).eq("id", project_id).execute()
            return response.data[0] if response.data else None
        except Exception as e:
            raise Exception(f"Error updating project: {str(e)}")
    
    @staticmethod
    async def delete_project(project_id: str) -> bool:
        """Delete a project"""
        try:
            db.get_table(ProjectService.TABLE_NAME).delete().eq("id", project_id).execute()
            return True
        except Exception as e:
            raise Exception(f"Error deleting project: {str(e)}")
