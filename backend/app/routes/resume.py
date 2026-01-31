from fastapi import APIRouter, HTTPException, status
from app.schemas.resume import ResumeCreate, ResumeUpdate, ResumeResponse
from app.services.resume import ResumeService

router = APIRouter(prefix="/api/admin/resume", tags=["admin", "resume"])


@router.get("", response_model=list[ResumeResponse])
async def get_resume_entries():
    """Get all resume entries"""
    try:
        entries = await ResumeService.get_all_resume_entries()
        return entries
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/current", response_model=ResumeResponse)
async def get_current_position():
    """Get current job position"""
    try:
        current = await ResumeService.get_current_position()
        if not current:
            raise HTTPException(status_code=404, detail="No current position found")
        return current
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{entry_id}", response_model=ResumeResponse)
async def get_resume_entry(entry_id: str):
    """Get a specific resume entry"""
    try:
        entry = await ResumeService.get_resume_entry(entry_id)
        if not entry:
            raise HTTPException(status_code=404, detail="Resume entry not found")
        return entry
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("", response_model=ResumeResponse, status_code=status.HTTP_201_CREATED)
async def create_resume_entry(entry: ResumeCreate):
    """Create a new resume entry"""
    try:
        new_entry = await ResumeService.create_resume_entry(entry)
        if not new_entry:
            raise HTTPException(status_code=400, detail="Failed to create resume entry")
        return new_entry
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.put("/{entry_id}", response_model=ResumeResponse)
async def update_resume_entry(entry_id: str, entry: ResumeUpdate):
    """Update a resume entry"""
    try:
        existing = await ResumeService.get_resume_entry(entry_id)
        if not existing:
            raise HTTPException(status_code=404, detail="Resume entry not found")
        
        updated = await ResumeService.update_resume_entry(entry_id, entry)
        if not updated:
            raise HTTPException(status_code=400, detail="Failed to update resume entry")
        return updated
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/{entry_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_resume_entry(entry_id: str):
    """Delete a resume entry"""
    try:
        existing = await ResumeService.get_resume_entry(entry_id)
        if not existing:
            raise HTTPException(status_code=404, detail="Resume entry not found")
        
        await ResumeService.delete_resume_entry(entry_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
