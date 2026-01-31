from app.database.supabase import db
from app.schemas.resume import ResumeCreate, ResumeUpdate
from typing import List, Optional


class ResumeService:
    """Resume service for database operations"""
    
    TABLE_NAME = "resume_entries"
    
    @staticmethod
    async def get_resume_entry(entry_id: str) -> Optional[dict]:
        """Get a resume entry by ID"""
        try:
            response = db.get_table(ResumeService.TABLE_NAME).select("*").eq("id", entry_id).execute()
            return response.data[0] if response.data else None
        except Exception as e:
            raise Exception(f"Error fetching resume entry: {str(e)}")
    
    @staticmethod
    async def get_all_resume_entries() -> List[dict]:
        """Get all resume entries"""
        try:
            response = db.get_table(ResumeService.TABLE_NAME).select("*").order("start_date", desc=True).execute()
            return response.data
        except Exception as e:
            raise Exception(f"Error fetching resume entries: {str(e)}")
    
    @staticmethod
    async def get_current_position() -> Optional[dict]:
        """Get current job position"""
        try:
            response = db.get_table(ResumeService.TABLE_NAME).select("*").eq("is_current", True).execute()
            return response.data[0] if response.data else None
        except Exception as e:
            raise Exception(f"Error fetching current position: {str(e)}")
    
    @staticmethod
    async def create_resume_entry(entry: ResumeCreate) -> dict:
        """Create a new resume entry"""
        try:
            data = entry.model_dump()
            response = db.get_table(ResumeService.TABLE_NAME).insert(data).execute()
            return response.data[0] if response.data else None
        except Exception as e:
            raise Exception(f"Error creating resume entry: {str(e)}")
    
    @staticmethod
    async def update_resume_entry(entry_id: str, entry: ResumeUpdate) -> dict:
        """Update a resume entry"""
        try:
            data = entry.model_dump(exclude_unset=True)
            if not data:
                return await ResumeService.get_resume_entry(entry_id)
            
            response = db.get_table(ResumeService.TABLE_NAME).update(data).eq("id", entry_id).execute()
            return response.data[0] if response.data else None
        except Exception as e:
            raise Exception(f"Error updating resume entry: {str(e)}")
    
    @staticmethod
    async def delete_resume_entry(entry_id: str) -> bool:
        """Delete a resume entry"""
        try:
            db.get_table(ResumeService.TABLE_NAME).delete().eq("id", entry_id).execute()
            return True
        except Exception as e:
            raise Exception(f"Error deleting resume entry: {str(e)}")
