#!/bin/bash

echo "Adding sample blog posts to your application..."
echo "Make sure your FastAPI backend is running on http://localhost:8000"
echo ""

# Install requests if not already installed
pip install requests

# Run the sample posts script
python sample_posts.py

echo ""
echo "Sample posts have been added to your blog!"
echo "Visit http://localhost:4200 to see them in action."