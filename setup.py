#!/usr/bin/env python3
"""
Database setup script for Todo API
Run this script to initialize the PostgreSQL database with required tables
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

from database import engine, Base
from models import Todo

def create_tables():
    """Create all database tables"""
    try:
        print("Creating database tables...")
        Base.metadata.create_all(bind=engine)
        print("Tables created successfully!")
        return True
    except Exception as e:
        print(f"Error creating tables: {e}")
        return False

if __name__ == "__main__":
    print("Todo API Database Setup")
    print("=" * 30)
    
    if create_tables():
        print("\nDatabase setup completed successfully!")
        print("You can now run: python main.py")
    else:
        print("\nDatabase setup failed!")
        print("Please check your database connection in .env file")
