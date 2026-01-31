from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class ProfileBase(BaseModel):
    """Base profile schema"""
    name: str = Field(..., min_length=1, max_length=255)
    title: str = Field(..., min_length=1, max_length=255)
    bio: str = Field(..., min_length=1)
    email: str = Field(..., max_length=255)
    location: str = Field(default="", max_length=255)
    github_url: Optional[str] = Field(default=None, max_length=500)
    linkedin_url: Optional[str] = Field(default=None, max_length=500)
    twitter_url: Optional[str] = Field(default=None, max_length=500)
    portfolio_url: Optional[str] = Field(default=None, max_length=500)


class ProfileCreate(ProfileBase):
    """Create profile schema"""
    pass


class ProfileUpdate(BaseModel):
    """Update profile schema"""
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    title: Optional[str] = Field(None, min_length=1, max_length=255)
    bio: Optional[str] = None
    email: Optional[str] = Field(None, max_length=255)
    location: Optional[str] = Field(None, max_length=255)
    github_url: Optional[str] = Field(None, max_length=500)
    linkedin_url: Optional[str] = Field(None, max_length=500)
    twitter_url: Optional[str] = Field(None, max_length=500)
    portfolio_url: Optional[str] = Field(None, max_length=500)


class ProfileResponse(ProfileBase):
    """Profile response schema"""
    id: str
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True
