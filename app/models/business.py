from datetime import datetime
from typing import Optional
from uuid import UUID
from pydantic import BaseModel


class BusinessProfileCreate(BaseModel):
    business_name: str
    description: Optional[str] = None
    logo_url: Optional[str] = None
    address: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None


class BusinessProfileUpdate(BaseModel):
    business_name: Optional[str] = None
    description: Optional[str] = None
    logo_url: Optional[str] = None
    address: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None


class BusinessProfileResponse(BaseModel):
    profile_id: UUID
    user_id: UUID
    business_name: str
    description: Optional[str] = None
    logo_url: Optional[str] = None
    address: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    created_at: datetime
    updated_at: datetime


class BusinessCreateRequest(BaseModel):
    """Combined request for creating a business user and profile"""
    display_name: Optional[str] = None
    business_name: str
    description: Optional[str] = None
    logo_url: Optional[str] = None
    address: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None
