from sqlalchemy.orm import Session
from sqlalchemy import or_
from models import BlogPost
from schemas import BlogPostCreate, BlogPostUpdate
from typing import Optional

def get_blog_posts(db: Session, skip: int = 0, limit: int = 100, search: Optional[str] = None):
    query = db.query(BlogPost)
    if search:
        query = query.filter(
            or_(
                BlogPost.title.contains(search),
                BlogPost.content.contains(search),
                BlogPost.author.contains(search)
            )
        )
    return query.order_by(BlogPost.created_at.desc()).offset(skip).limit(limit).all()

def get_blog_post(db: Session, post_id: int):
    return db.query(BlogPost).filter(BlogPost.id == post_id).first()

def create_blog_post(db: Session, post: BlogPostCreate):
    post_data = post.model_dump()
    post_data.pop('updated_at', None)  # Remove updated_at if present
    db_post = BlogPost(**post_data)
    db.add(db_post)
    db.commit()
    db.refresh(db_post)
    return db_post

def update_blog_post(db: Session, post_id: int, post: BlogPostUpdate):
    db_post = db.query(BlogPost).filter(BlogPost.id == post_id).first()
    if db_post:
        update_data = post.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_post, field, value)
        db.commit()
        db.refresh(db_post)
    return db_post

def delete_blog_post(db: Session, post_id: int):
    db_post = db.query(BlogPost).filter(BlogPost.id == post_id).first()
    if db_post:
        db.delete(db_post)
        db.commit()
    return db_post

def get_posts_by_tag(db: Session, tag: str, skip: int = 0, limit: int = 100):
    return db.query(BlogPost).filter(BlogPost.tags.contains([tag])).order_by(BlogPost.created_at.desc()).offset(skip).limit(limit).all()