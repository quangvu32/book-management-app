from pydantic import BaseModel
from typing import Union

class CategoryBase(BaseModel):
    name: str
    description: Union[str, None] = None
    
class CategoryCreate(CategoryBase):
    """Schema for create category"""
    pass

class CategoryUpdate(BaseModel):
    """Schema for update category"""
    name: Union[str, None] = None
    description: Union[str, None] = None
    
class CategoryInDBBase(CategoryBase):
    id: int
    
    class Config:
        from_attributes = True # Pydantic read from SQLAlchemy model

class Category(CategoryInDBBase):
    """Schema return for client"""
    pass