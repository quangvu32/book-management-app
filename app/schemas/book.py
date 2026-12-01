from pydantic import BaseModel
from typing import Union
from datetime import datetime

from app.schemas.author import Author
from app.schemas.category import Category

class BookBase(BaseModel):
    title: str
    description: str
    published_year: int
    category_id: int
    author_id: int
    
class BookCreate(BookBase):
    """Schema for create Book"""
    pass

class BookUpdate(BaseModel):
    """Schema for update Book"""
    title: Union[str, None] = None
    description: Union[str, None] = None
    published_year: Union[int, None] = None
    category_id: Union[int, None] = None
    author_id: Union[int, None] = None
    
class BookInDBBase(BookBase):
    id: int
    title: str
    description: str
    published_year: int
    category_id: int
    author_id: int
    cover_image: Union[str, None] = None
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True # Pydantic read from SQLAlchemy model
        
# Schema nested for aithor and category

class Book(BookInDBBase):
    """Schema return for client"""
    author: Author
    category: Category