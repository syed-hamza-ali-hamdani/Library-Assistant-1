"""
Data models for the Library Assistant
"""

from typing import Optional
from pydantic import BaseModel, Field

class UserContext(BaseModel):
    """User context model"""
    name: str = Field(..., description="User's name")
    member_id: Optional[str] = Field(None, description="Library member ID")

class BookSearchResult(BaseModel):
    """Book search result model"""
    exists: bool = Field(..., description="Whether the book exists in the catalog")
    message: str = Field(..., description="Detailed message about the search result")
    title: Optional[str] = Field(None, description="Title of the book")

class AvailabilityResult(BaseModel):
    """Book availability result model"""
    allowed: bool = Field(..., description="Whether the user is allowed to check availability")
    message: str = Field(..., description="Detailed message about the availability")
    available_copies: Optional[int] = Field(None, description="Number of available copies")
    title: Optional[str] = Field(None, description="Title of the book")