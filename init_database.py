#!/usr/bin/env python3
"""
Database initialization script for Todo API
Run this script to create the required tables in PostgreSQL
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

from database import engine, Base
from models import Todo

def main():
    """Initialize database tables"""
    try:
        print("Initializing database tables...")
        
        # Create all tables
        Base.metadata.create_all(bind=engine)
        
        print("Tables created successfully!")
        for table_name in Base.metadata.tables.keys():
            print(f"  - {table_name}")
            
        print("\nDatabase initialization completed!")
        return True
        
    except Exception as e:
        print(f"Error: {e}")
        return False

if __name__ == "__main__":
    main()
