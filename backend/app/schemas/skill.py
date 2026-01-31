from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class SkillBase(BaseModel):
    """Base skill schema"""
    name: str = Field(..., min_length=1, max_length=100)
    category: str = Field(..., min_length=1, max_length=100)
    proficiency: int = Field(default=50, ge=0, le=100)
    icon: Optional[str] = Field(None, max_length=100)


class SkillCreate(SkillBase):
    """Create skill schema"""
    pass


class SkillUpdate(BaseModel):
    """Update skill schema"""
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    category: Optional[str] = Field(None, min_length=1, max_length=100)
    proficiency: Optional[int] = Field(None, ge=0, le=100)
    icon: Optional[str] = Field(None, max_length=100)


class SkillResponse(SkillBase):
    """Skill response schema"""
    id: str
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True
