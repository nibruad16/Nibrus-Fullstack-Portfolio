from app.database.supabase import db
from app.schemas.skill import SkillCreate, SkillUpdate
from typing import List, Optional


class SkillService:
    """Skill service for database operations"""
    
    TABLE_NAME = "skills"
    
    @staticmethod
    async def get_skill(skill_id: str) -> Optional[dict]:
        """Get a skill by ID"""
        try:
            response = db.get_table(SkillService.TABLE_NAME).select("*").eq("id", skill_id).execute()
            return response.data[0] if response.data else None
        except Exception as e:
            raise Exception(f"Error fetching skill: {str(e)}")
    
    @staticmethod
    async def get_all_skills() -> List[dict]:
        """Get all skills"""
        try:
            response = db.get_table(SkillService.TABLE_NAME).select("*").order("category", desc=False).execute()
            return response.data
        except Exception as e:
            raise Exception(f"Error fetching skills: {str(e)}")
    
    @staticmethod
    async def get_skills_by_category(category: str) -> List[dict]:
        """Get skills by category"""
        try:
            response = db.get_table(SkillService.TABLE_NAME).select("*").eq("category", category).execute()
            return response.data
        except Exception as e:
            raise Exception(f"Error fetching skills by category: {str(e)}")
    
    @staticmethod
    async def create_skill(skill: SkillCreate) -> dict:
        """Create a new skill"""
        try:
            data = skill.model_dump()
            response = db.get_table(SkillService.TABLE_NAME).insert(data).execute()
            return response.data[0] if response.data else None
        except Exception as e:
            raise Exception(f"Error creating skill: {str(e)}")
    
    @staticmethod
    async def update_skill(skill_id: str, skill: SkillUpdate) -> dict:
        """Update a skill"""
        try:
            data = skill.model_dump(exclude_unset=True)
            if not data:
                return await SkillService.get_skill(skill_id)
            
            response = db.get_table(SkillService.TABLE_NAME).update(data).eq("id", skill_id).execute()
            return response.data[0] if response.data else None
        except Exception as e:
            raise Exception(f"Error updating skill: {str(e)}")
    
    @staticmethod
    async def delete_skill(skill_id: str) -> bool:
        """Delete a skill"""
        try:
            db.get_table(SkillService.TABLE_NAME).delete().eq("id", skill_id).execute()
            return True
        except Exception as e:
            raise Exception(f"Error deleting skill: {str(e)}")
