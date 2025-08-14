# Blog Post Backend API

A FastAPI backend for managing blog posts with PostgreSQL database.

## Setup

1. Create and activate virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Setup PostgreSQL database and update `.env` file with your database credentials.

4. Create the database:
```bash
python create_db.py
```

5. Run the application:
```bash
uvicorn main:app --reload
```

## API Endpoints

- `GET /` - Root endpoint
- `POST /posts/` - Create a new blog post
- `GET /posts/` - Get all blog posts (with pagination)
- `GET /posts/{post_id}` - Get a specific blog post
- `PUT /posts/{post_id}` - Update a blog post
- `DELETE /posts/{post_id}` - Delete a blog post

## API Documentation

Visit `http://localhost:8000/docs` for interactive API documentation.

## Database Schema

Blog posts contain:
- id (auto-generated)
- title
- content
- author
- created_at (auto-generated)
- updated_at (auto-updated)