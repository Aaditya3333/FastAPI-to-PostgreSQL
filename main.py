from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List
import uvicorn
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Import database components
try:
    from database import get_db, engine
    from models import Base
    from schemas import TodoCreate, TodoResponse, TodoUpdate
    from crud import get_todos, get_todo, create_todo, update_todo, delete_todo
    
    # Create tables
    Base.metadata.create_all(bind=engine)
    DATABASE_CONNECTED = True
except Exception as e:
    DATABASE_CONNECTED = False

app = FastAPI(
    title="Todo API", 
    description="A FastAPI application with PostgreSQL database",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {
        "message": "Todo API with PostgreSQL",
        "status": "running",
        "database": "connected" if DATABASE_CONNECTED else "disconnected"
    }

@app.get("/health")
async def health_check():
    try:
        if DATABASE_CONNECTED:
            from database import SessionLocal
            from sqlalchemy import text
            db = SessionLocal()
            db.execute(text("SELECT 1"))
            db.close()
            return {"status": "healthy", "database": "connected"}
        else:
            return {"status": "unhealthy", "database": "disconnected"}
    except Exception as e:
        return {"status": "unhealthy", "database": "error", "error": str(e)}

# Todo endpoints
@app.get("/todos", response_model=List[TodoResponse])
def read_todos(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    todos = get_todos(db, skip=skip, limit=limit)
    return todos

@app.get("/todos/{todo_id}", response_model=TodoResponse)
def read_todo(todo_id: int, db: Session = Depends(get_db)):
    db_todo = get_todo(db, todo_id=todo_id)
    if db_todo is None:
        raise HTTPException(status_code=404, detail="Todo not found")
    return db_todo

@app.post("/todos", response_model=TodoResponse, status_code=status.HTTP_201_CREATED)
def create_todo_route(todo: TodoCreate, db: Session = Depends(get_db)):
    return create_todo(db=db, todo=todo)

@app.put("/todos/{todo_id}", response_model=TodoResponse)
def update_todo_route(todo_id: int, todo: TodoUpdate, db: Session = Depends(get_db)):
    db_todo = update_todo(db, todo_id=todo_id, todo=todo)
    if db_todo is None:
        raise HTTPException(status_code=404, detail="Todo not found")
    return db_todo

@app.delete("/todos/{todo_id}")
def delete_todo_route(todo_id: int, db: Session = Depends(get_db)):
    db_todo = delete_todo(db, todo_id=todo_id)
    if db_todo is None:
        raise HTTPException(status_code=404, detail="Todo not found")
    return {"message": "Todo deleted successfully"}

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
