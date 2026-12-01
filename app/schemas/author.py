from pydantic import BaseModel
from typing import Union

class AuthorBase(BaseModel):
    name: str
    bio: Union[str, None] = None
    
class AuthorCreate(AuthorBase):
    """Schema for create Author"""
    pass

class AuthorUpdate(BaseModel):
    """Schema for update Author"""
    name: Union[str, None] = None
    bio: Union[str, None] = None
    
class AuthorInDBBase(AuthorBase):
    id: int
    
    class Config:
        from_attributes = True # Pydantic read from SQLAlchemy model

class Author(AuthorInDBBase):
    """Schema return for client"""
    pass