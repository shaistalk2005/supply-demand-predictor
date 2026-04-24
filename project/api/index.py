import sys
import os

# Add the parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Import Flask app from parent directory
from app import app

# Export app for Vercel WSGI handler
__all__ = ['app']
