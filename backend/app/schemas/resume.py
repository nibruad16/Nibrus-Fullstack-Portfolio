from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class ResumeBase(BaseModel):
    """Base resume schema"""
    title: str = Field(..., min_length=1, max_length=255)
    company: str = Field(..., min_length=1, max_length=255)
    position: str = Field(..., min_length=1, max_length=255)
    start_date: str = Field(..., max_length=10)  # YYYY-MM-DD
    end_date: Optional[str] = Field(None, max_length=10)  # YYYY-MM-DD or null for current
    description: str = Field(..., min_length=1)
    is_current: bool = Field(default=False)


class ResumeCreate(ResumeBase):
    """Create resume entry schema"""
    pass


class ResumeUpdate(BaseModel):
    """Update resume entry schema"""
    title: Optional[str] = Field(None, min_length=1, max_length=255)
    company: Optional[str] = Field(None, min_length=1, max_length=255)
    position: Optional[str] = Field(None, min_length=1, max_length=255)
    start_date: Optional[str] = Field(None, max_length=10)
    end_date: Optional[str] = Field(None, max_length=10)
    description: Optional[str] = None
    is_current: Optional[bool] = None


class ResumeResponse(ResumeBase):
    """Resume entry response schema"""
    id: str
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True
