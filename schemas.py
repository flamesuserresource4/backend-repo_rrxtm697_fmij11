"""
Database Schemas

Define your MongoDB collection schemas here using Pydantic models.
These schemas are used for data validation in your application.

Each Pydantic model represents a collection in your database.
Model name is converted to lowercase for the collection name:
- User -> "user" collection
- Product -> "product" collection
- BlogPost -> "blogs" collection
"""

from pydantic import BaseModel, Field, EmailStr
from typing import Optional, Literal

# Example schemas (you can keep or remove if not used):

class User(BaseModel):
    """
    Users collection schema
    Collection name: "user" (lowercase of class name)
    """
    name: str = Field(..., description="Full name")
    email: str = Field(..., description="Email address")
    address: str = Field(..., description="Address")
    age: Optional[int] = Field(None, ge=0, le=120, description="Age in years")
    is_active: bool = Field(True, description="Whether user is active")

class Product(BaseModel):
    """
    Products collection schema
    Collection name: "product" (lowercase of class name)
    """
    title: str = Field(..., description="Product title")
    description: Optional[str] = Field(None, description="Product description")
    price: float = Field(..., ge=0, description="Price in dollars")
    category: str = Field(..., description="Product category")
    in_stock: bool = Field(True, description="Whether product is in stock")

# SealWorks lead/quote request schema
class Lead(BaseModel):
    """
    Leads collection schema for quote requests
    Collection name: "lead"
    """
    name: str = Field(..., min_length=2, description="Customer full name")
    phone: Optional[str] = Field(None, description="Contact phone number")
    email: Optional[EmailStr] = Field(None, description="Contact email address")
    suburb: Optional[str] = Field(None, description="Customer suburb or area")
    service_type: Literal[
        'High-pressure driveway cleaning',
        'Concrete sealing - clear',
        'Concrete sealing - coloured',
        'Concrete painting & restoration',
        'Paver washing & re-sanding',
        'Full exterior home wash',
        'Other'
    ] = Field(..., description="Requested service type")
    message: Optional[str] = Field(None, max_length=1000, description="Additional details from customer")
    source: Optional[str] = Field('website', description="Lead source e.g., website/google")

    # Optional details
    property_type: Optional[Literal['Residential', 'Commercial', 'Rural', 'Other']] = None
    preferred_date: Optional[str] = Field(None, description="Preferred service date (free text)")
