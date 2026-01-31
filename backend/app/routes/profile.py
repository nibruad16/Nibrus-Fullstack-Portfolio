from fastapi import APIRouter, HTTPException, status
from app.schemas.profile import ProfileCreate, ProfileUpdate, ProfileResponse
from app.services.profile import ProfileService

router = APIRouter(prefix="/api/admin/profile", tags=["admin", "profile"])


@router.get("", response_model=list[ProfileResponse])
async def get_profiles():
    """Get all profiles"""
    try:
        profiles = await ProfileService.get_all_profiles()
        return profiles
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{profile_id}", response_model=ProfileResponse)
async def get_profile(profile_id: str):
    """Get a specific profile"""
    try:
        profile = await ProfileService.get_profile(profile_id)
        if not profile:
            raise HTTPException(status_code=404, detail="Profile not found")
        return profile
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("", response_model=ProfileResponse, status_code=status.HTTP_201_CREATED)
async def create_profile(profile: ProfileCreate):
    """Create a new profile"""
    try:
        new_profile = await ProfileService.create_profile(profile)
        if not new_profile:
            raise HTTPException(status_code=400, detail="Failed to create profile")
        return new_profile
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.put("/{profile_id}", response_model=ProfileResponse)
async def update_profile(profile_id: str, profile: ProfileUpdate):
    """Update a profile"""
    try:
        existing = await ProfileService.get_profile(profile_id)
        if not existing:
            raise HTTPException(status_code=404, detail="Profile not found")
        
        updated = await ProfileService.update_profile(profile_id, profile)
        if not updated:
            raise HTTPException(status_code=400, detail="Failed to update profile")
        return updated
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/{profile_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_profile(profile_id: str):
    """Delete a profile"""
    try:
        existing = await ProfileService.get_profile(profile_id)
        if not existing:
            raise HTTPException(status_code=404, detail="Profile not found")
        
        await ProfileService.delete_profile(profile_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
