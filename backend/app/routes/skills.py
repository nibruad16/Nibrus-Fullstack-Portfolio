from fastapi import APIRouter, HTTPException, status
from app.schemas.skill import SkillCreate, SkillUpdate, SkillResponse
from app.services.skill import SkillService

router = APIRouter(prefix="/api/admin/skills", tags=["admin", "skills"])


@router.get("", response_model=list[SkillResponse])
async def get_skills():
    """Get all skills"""
    try:
        skills = await SkillService.get_all_skills()
        return skills
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/category/{category}", response_model=list[SkillResponse])
async def get_skills_by_category(category: str):
    """Get skills by category"""
    try:
        skills = await SkillService.get_skills_by_category(category)
        return skills
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{skill_id}", response_model=SkillResponse)
async def get_skill(skill_id: str):
    """Get a specific skill"""
    try:
        skill = await SkillService.get_skill(skill_id)
        if not skill:
            raise HTTPException(status_code=404, detail="Skill not found")
        return skill
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("", response_model=SkillResponse, status_code=status.HTTP_201_CREATED)
async def create_skill(skill: SkillCreate):
    """Create a new skill"""
    try:
        new_skill = await SkillService.create_skill(skill)
        if not new_skill:
            raise HTTPException(status_code=400, detail="Failed to create skill")
        return new_skill
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.put("/{skill_id}", response_model=SkillResponse)
async def update_skill(skill_id: str, skill: SkillUpdate):
    """Update a skill"""
    try:
        existing = await SkillService.get_skill(skill_id)
        if not existing:
            raise HTTPException(status_code=404, detail="Skill not found")
        
        updated = await SkillService.update_skill(skill_id, skill)
        if not updated:
            raise HTTPException(status_code=400, detail="Failed to update skill")
        return updated
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/{skill_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_skill(skill_id: str):
    """Delete a skill"""
    try:
        existing = await SkillService.get_skill(skill_id)
        if not existing:
            raise HTTPException(status_code=404, detail="Skill not found")
        
        await SkillService.delete_skill(skill_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
