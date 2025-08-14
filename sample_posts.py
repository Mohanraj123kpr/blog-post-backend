import requests
import json

# Sample blog posts data
sample_posts = [
    {
        "title": "The Future of Web Development: Trends to Watch in 2024",
        "content": """Web development is evolving at an unprecedented pace, and 2024 promises to bring exciting new trends that will reshape how we build and interact with digital experiences.

**AI-Powered Development Tools**

Artificial Intelligence is revolutionizing the development process. From code generation to automated testing, AI tools are becoming indispensable for modern developers. GitHub Copilot, ChatGPT, and other AI assistants are helping developers write code faster and with fewer bugs.

**The Rise of Edge Computing**

Edge computing is moving processing closer to users, reducing latency and improving performance. This trend is particularly important for real-time applications and IoT devices.

**WebAssembly Goes Mainstream**

WebAssembly (WASM) is enabling high-performance applications in the browser. Languages like Rust, C++, and Go can now run at near-native speeds in web browsers, opening up new possibilities for web applications.

**Micro-Frontends Architecture**

Large applications are being broken down into smaller, manageable pieces. Micro-frontends allow teams to work independently while maintaining a cohesive user experience.

**Enhanced Developer Experience**

Tools like Vite, esbuild, and SWC are making development faster and more enjoyable. Hot module replacement, instant builds, and better debugging tools are becoming standard.

The future of web development is bright, with technologies that prioritize performance, developer experience, and user satisfaction.""",
        "author": "Sarah Chen",
        "excerpt": "Explore the cutting-edge trends shaping web development in 2024, from AI-powered tools to edge computing and micro-frontends.",
        "image_url": "https://images.unsplash.com/photo-1461749280684-dccba630e2f6?w=800&h=400&fit=crop",
        "tags": ["Web Development", "Technology", "AI", "Future Trends"],
        "read_time": 5
    },
    {
        "title": "Building Scalable APIs with FastAPI and PostgreSQL",
        "content": """FastAPI has quickly become one of the most popular frameworks for building modern APIs. Combined with PostgreSQL, it provides a powerful foundation for scalable web applications.

**Why FastAPI?**

FastAPI offers several advantages over traditional frameworks:
- Automatic API documentation with Swagger UI
- Built-in data validation using Pydantic
- Excellent performance comparable to Node.js and Go
- Native async/await support
- Type hints for better code quality

**Setting Up Your Environment**

First, install the required dependencies:

```bash
pip install fastapi uvicorn sqlalchemy psycopg2-binary
```

**Database Design Best Practices**

When designing your PostgreSQL schema:
1. Use proper indexing for frequently queried columns
2. Implement foreign key constraints for data integrity
3. Consider using UUIDs for primary keys in distributed systems
4. Normalize your data to reduce redundancy

**API Security**

Always implement proper authentication and authorization:
- Use JWT tokens for stateless authentication
- Implement rate limiting to prevent abuse
- Validate all input data
- Use HTTPS in production

**Performance Optimization**

- Use connection pooling for database connections
- Implement caching with Redis for frequently accessed data
- Use async database operations
- Monitor your API with tools like Prometheus

FastAPI and PostgreSQL together provide a robust foundation for building production-ready APIs that can scale with your business needs.""",
        "author": "Michael Rodriguez",
        "excerpt": "Learn how to build high-performance, scalable APIs using FastAPI and PostgreSQL with best practices for security and optimization.",
        "image_url": "https://images.unsplash.com/photo-1555066931-4365d14bab8c?w=800&h=400&fit=crop",
        "tags": ["FastAPI", "PostgreSQL", "API Development", "Python"],
        "read_time": 7
    },
    {
        "title": "The Art of Clean Code: Writing Maintainable Software",
        "content": """Clean code is not just about making your code work—it's about making it readable, maintainable, and elegant. Here are the principles that separate good developers from great ones.

**Meaningful Names**

Choose names that reveal intent. Instead of:
```python
d = 10  # days
```

Write:
```python
days_since_last_update = 10
```

**Functions Should Do One Thing**

Each function should have a single responsibility. If you can't describe what your function does in one sentence without using "and" or "or", it's probably doing too much.

**The Boy Scout Rule**

Always leave the code cleaner than you found it. Make small improvements whenever you touch existing code.

**Comments Should Explain Why, Not What**

Good code is self-documenting. Comments should explain the reasoning behind decisions, not what the code is doing.

**Consistent Formatting**

Use consistent indentation, spacing, and naming conventions throughout your codebase. Tools like Prettier and Black can help automate this.

**Error Handling**

Handle errors gracefully and provide meaningful error messages. Don't ignore exceptions or return null values without good reason.

**Testing**

Write tests that are easy to understand and maintain. Good tests serve as documentation for how your code should behave.

Remember: Code is read far more often than it's written. Optimize for readability.""",
        "author": "Emily Johnson",
        "excerpt": "Discover the principles of writing clean, maintainable code that your future self and teammates will thank you for.",
        "image_url": "https://images.unsplash.com/photo-1542831371-29b0f74f9713?w=800&h=400&fit=crop",
        "tags": ["Clean Code", "Best Practices", "Software Development", "Programming"],
        "read_time": 6
    },
    {
        "title": "Getting Started with Docker: A Beginner's Guide",
        "content": """Docker has revolutionized how we develop, ship, and run applications. If you're new to containerization, this guide will get you started with the basics.

**What is Docker?**

Docker is a platform that uses containerization to package applications and their dependencies into lightweight, portable containers. Think of containers as lightweight virtual machines that share the host OS kernel.

**Key Benefits**

- **Consistency**: Your app runs the same everywhere
- **Isolation**: Applications don't interfere with each other
- **Portability**: Run anywhere Docker is installed
- **Efficiency**: Containers use fewer resources than VMs

**Basic Docker Commands**

```bash
# Pull an image from Docker Hub
docker pull nginx

# Run a container
docker run -d -p 8080:80 nginx

# List running containers
docker ps

# Stop a container
docker stop container_id

# Remove a container
docker rm container_id
```

**Creating Your First Dockerfile**

```dockerfile
FROM node:16-alpine
WORKDIR /app
COPY package*.json ./
RUN npm install
COPY . .
EXPOSE 3000
CMD ["npm", "start"]
```

**Docker Compose for Multi-Container Apps**

```yaml
version: '3.8'
services:
  web:
    build: .
    ports:
      - "3000:3000"
  db:
    image: postgres:13
    environment:
      POSTGRES_PASSWORD: password
```

**Best Practices**

- Use official base images when possible
- Keep images small by using multi-stage builds
- Don't run containers as root
- Use .dockerignore to exclude unnecessary files
- Tag your images properly

Docker simplifies deployment and ensures your applications run consistently across different environments.""",
        "author": "David Kim",
        "excerpt": "Learn Docker fundamentals and start containerizing your applications with this comprehensive beginner's guide.",
        "image_url": "https://images.unsplash.com/photo-1605745341112-85968b19335b?w=800&h=400&fit=crop",
        "tags": ["Docker", "DevOps", "Containerization", "Tutorial"],
        "read_time": 8
    },
    {
        "title": "Mastering CSS Grid: Modern Layout Techniques",
        "content": """CSS Grid has transformed how we approach web layouts. It's time to move beyond floats and flexbox for complex layouts and embrace the power of Grid.

**Grid vs Flexbox: When to Use What**

- **Flexbox**: One-dimensional layouts (rows OR columns)
- **Grid**: Two-dimensional layouts (rows AND columns)

**Basic Grid Setup**

```css
.container {
  display: grid;
  grid-template-columns: 1fr 2fr 1fr;
  grid-template-rows: auto 1fr auto;
  gap: 20px;
  min-height: 100vh;
}
```

**Grid Template Areas**

Create semantic layouts with named grid areas:

```css
.layout {
  display: grid;
  grid-template-areas:
    "header header header"
    "sidebar main aside"
    "footer footer footer";
  grid-template-columns: 200px 1fr 200px;
}

.header { grid-area: header; }
.sidebar { grid-area: sidebar; }
.main { grid-area: main; }
```

**Responsive Grids**

Use `auto-fit` and `minmax()` for responsive layouts:

```css
.gallery {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 20px;
}
```

**Advanced Grid Techniques**

**Subgrid** (when supported):
```css
.card {
  display: grid;
  grid-template-rows: subgrid;
}
```

**Grid Line Names**:
```css
.container {
  grid-template-columns: [start] 1fr [middle] 1fr [end];
}
```

**Common Grid Patterns**

1. **Holy Grail Layout**: Header, footer, sidebar, main content
2. **Card Grid**: Responsive card layouts
3. **Magazine Layout**: Complex multi-column designs
4. **Dashboard**: Widget-based layouts

CSS Grid gives you unprecedented control over layout. Start simple and gradually incorporate more advanced features as you become comfortable with the basics.""",
        "author": "Lisa Wang",
        "excerpt": "Master CSS Grid and create sophisticated, responsive layouts with modern CSS techniques and best practices.",
        "image_url": "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=800&h=400&fit=crop",
        "tags": ["CSS", "Web Design", "Frontend", "Layout"],
        "read_time": 6
    }
]

def create_posts():
    base_url = "http://localhost:8000"
    
    for post in sample_posts:
        try:
            response = requests.post(f"{base_url}/posts/", json=post)
            if response.status_code == 200:
                print(f"✅ Created post: {post['title']}")
            else:
                print(f"❌ Failed to create post: {post['title']} - {response.status_code}")
        except requests.exceptions.ConnectionError:
            print("❌ Could not connect to the API. Make sure the backend is running on http://localhost:8000")
            break
        except Exception as e:
            print(f"❌ Error creating post: {e}")

if __name__ == "__main__":
    print("Creating sample blog posts...")
    create_posts()
    print("Done!")