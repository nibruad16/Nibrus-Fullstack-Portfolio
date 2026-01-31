from app.database.supabase import db
from app.schemas.profile import ProfileCreate, ProfileUpdate, ProfileResponse
from typing import List, Optional


class ProfileService:
    """Profile service for database operations"""
    
    TABLE_NAME = "profiles"
    
    @staticmethod
    async def get_profile(profile_id: str) -> Optional[dict]:
        """Get a profile by ID"""
        try:
            response = db.get_table(ProfileService.TABLE_NAME).select("*").eq("id", profile_id).execute()
            return response.data[0] if response.data else None
        except Exception as e:
            raise Exception(f"Error fetching profile: {str(e)}")
    
    @staticmethod
    async def get_all_profiles() -> List[dict]:
        """Get all profiles"""
        try:
            response = db.get_table(ProfileService.TABLE_NAME).select("*").execute()
            return response.data
        except Exception as e:
            raise Exception(f"Error fetching profiles: {str(e)}")
    
    @staticmethod
    async def create_profile(profile: ProfileCreate) -> dict:
        """Create a new profile"""
        try:
            data = profile.model_dump()
            response = db.get_table(ProfileService.TABLE_NAME).insert(data).execute()
            return response.data[0] if response.data else None
        except Exception as e:
            raise Exception(f"Error creating profile: {str(e)}")
    
    @staticmethod
    async def update_profile(profile_id: str, profile: ProfileUpdate) -> dict:
        """Update a profile"""
        try:
            data = profile.model_dump(exclude_unset=True)
            if not data:
                return await ProfileService.get_profile(profile_id)
            
            response = db.get_table(ProfileService.TABLE_NAME).update(data).eq("id", profile_id).execute()
            return response.data[0] if response.data else None
        except Exception as e:
            raise Exception(f"Error updating profile: {str(e)}")
    
    @staticmethod
    async def delete_profile(profile_id: str) -> bool:
        """Delete a profile"""
        try:
            db.get_table(ProfileService.TABLE_NAME).delete().eq("id", profile_id).execute()
            return True
        except Exception as e:
            raise Exception(f"Error deleting profile: {str(e)}")
