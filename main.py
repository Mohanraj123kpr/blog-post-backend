from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List
import crud
import models
import schemas
from database import SessionLocal, engine, get_db

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Blog Post API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Blog Post API"}

@app.post("/posts/", response_model=schemas.BlogPost)
def create_blog_post(post: schemas.BlogPostCreate, db: Session = Depends(get_db)):
    return crud.create_blog_post(db=db, post=post)

@app.get("/posts/", response_model=List[schemas.BlogPost])
def read_blog_posts(skip: int = 0, limit: int = 100, search: str = None, db: Session = Depends(get_db)):
    posts = crud.get_blog_posts(db, skip=skip, limit=limit, search=search)
    return posts

@app.get("/posts/{post_id}", response_model=schemas.BlogPost)
def read_blog_post(post_id: int, db: Session = Depends(get_db)):
    db_post = crud.get_blog_post(db, post_id=post_id)
    if db_post is None:
        raise HTTPException(status_code=404, detail="Blog post not found")
    return db_post

@app.put("/posts/{post_id}", response_model=schemas.BlogPost)
def update_blog_post(post_id: int, post: schemas.BlogPostUpdate, db: Session = Depends(get_db)):
    db_post = crud.update_blog_post(db, post_id=post_id, post=post)
    if db_post is None:
        raise HTTPException(status_code=404, detail="Blog post not found")
    return db_post

@app.delete("/posts/{post_id}")
def delete_blog_post(post_id: int, db: Session = Depends(get_db)):
    db_post = crud.delete_blog_post(db, post_id=post_id)
    if db_post is None:
        raise HTTPException(status_code=404, detail="Blog post not found")
    return {"message": "Blog post deleted successfully"}

@app.get("/posts/tag/{tag}", response_model=List[schemas.BlogPost])
def read_posts_by_tag(tag: str, skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    posts = crud.get_posts_by_tag(db, tag=tag, skip=skip, limit=limit)
    return posts