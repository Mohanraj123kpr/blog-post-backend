# Blog Post Backend

A FastAPI backend for the blog post application with PostgreSQL database.

## Features

- **CRUD Operations** - Create, read, update, and delete blog posts
- **Image Support** - Store image URLs for blog posts
- **Tags System** - Categorize posts with tags
- **Search Functionality** - Search posts by title, content, or author
- **Tag Filtering** - Filter posts by specific tags
- **PostgreSQL Database** - Reliable data storage
- **CORS Support** - Frontend integration ready

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Set up environment variables in `.env`:
```
DATABASE_URL=postgresql://username:password@localhost/blog_db
```

3. Create the database:
```bash
python create_db.py
```

4. Run the server:
```bash
uvicorn main:app --reload
```

## API Endpoints

- `GET /` - API status
- `GET /posts/` - Get all posts (with optional search)
- `GET /posts/{id}` - Get specific post
- `POST /posts/` - Create new post
- `PUT /posts/{id}` - Update post
- `DELETE /posts/{id}` - Delete post
- `GET /posts/tag/{tag}` - Get posts by tag

## Database Schema

### BlogPost Model
- `id` - Primary key
- `title` - Post title (required)
- `content` - Post content (required)
- `author` - Author name (required)
- `image_url` - Featured image URL (optional)
- `excerpt` - Brief description (optional)
- `tags` - Array of tags (optional)
- `read_time` - Estimated reading time in minutes (optional)
- `created_at` - Creation timestamp
- `updated_at` - Last update timestamp

## Admin Access

Access the admin panel at: `http://localhost:4200/admin`

This allows you to:
- Create new blog posts
- Edit existing posts
- Delete posts
- Manage all content

The public interface only shows published posts without edit/delete options.