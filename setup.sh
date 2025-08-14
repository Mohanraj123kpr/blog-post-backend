#!/bin/bash

# Create virtual environment
python -m venv venv

# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

echo "Virtual environment created and dependencies installed!"
echo "To activate: source venv/bin/activate"
echo "To run app: uvicorn main:app --reload"