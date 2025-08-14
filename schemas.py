from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List

class BlogPostBase(BaseModel):
    title: str
    content: str
    author: str
    image_url: Optional[str] = None
    excerpt: Optional[str] = None
    tags: Optional[List[str]] = None
    read_time: Optional[int] = None

class BlogPostCreate(BaseModel):
    title: str
    content: str
    author: str
    image_url: Optional[str] = None
    excerpt: Optional[str] = None
    tags: Optional[List[str]] = None
    read_time: Optional[int] = None

class BlogPostUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    author: Optional[str] = None
    image_url: Optional[str] = None
    excerpt: Optional[str] = None
    tags: Optional[List[str]] = None
    read_time: Optional[int] = None

class BlogPost(BlogPostBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True