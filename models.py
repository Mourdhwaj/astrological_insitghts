"""
Data Models
Pydantic models for API request/response validation.
"""

from pydantic import BaseModel, Field, validator
from typing import Optional
from datetime import datetime


class BirthDetails(BaseModel):
    """Input model for birth details."""
    
    name: str = Field(..., description="User's name", example="Mourdhwaj Kumar")
    birth_date: str = Field(..., description="Birth date in YYYY-MM-DD format", example="2000-07-01")
    birth_time: Optional[str] = Field(None, description="Birth time in HH:MM format (24-hour)", example="14:30")
    birth_place: Optional[str] = Field(None, description="Birth place/location", example="Jaipur, India")
    language: Optional[str] = Field("en", description="Output language code (en, hi)", example="en")
    
    @validator("birth_date")
    def validate_date(cls, v):
        """Validate date format."""
        try:
            datetime.strptime(v, "%Y-%m-%d")
            return v
        except ValueError:
            raise ValueError("birth_date must be in YYYY-MM-DD format")
    
    @validator("birth_time")
    def validate_time(cls, v):
        """Validate time format."""
        if v is None:
            return v
        try:
            datetime.strptime(v, "%H:%M")
            return v
        except ValueError:
            raise ValueError("birth_time must be in HH:MM format (24-hour)")
    
    @validator("language")
    def validate_language(cls, v):
        """Validate language code."""
        if v not in ["en", "hi"]:
            raise ValueError("language must be 'en' or 'hi'")
        return v


class AstrologicalInsight(BaseModel):
    """Output model for astrological insight."""
    
    zodiac: str = Field(..., description="Zodiac sign", example="Leo")
    element: str = Field(..., description="Element (Fire, Earth, Air, Water)", example="Fire")
    insight: str = Field(..., description="Personalized daily insight", example="Your innate leadership...")
    language: str = Field(..., description="Output language code", example="en")
    user_name: Optional[str] = Field(None, description="User's name", example="Mourdhwaj Kumar")
    birth_date: Optional[str] = Field(None, description="Birth date", example="2000-07-01")
    cached: Optional[bool] = Field(False, description="Whether the result was from cache")


class HealthCheck(BaseModel):
    """Health check response model."""
    
    status: str = Field(..., description="Service status", example="healthy")
    timestamp: str = Field(..., description="Current timestamp", example="2024-01-01T12:00:00")
    cache_stats: Optional[dict] = Field(None, description="Cache statistics")

