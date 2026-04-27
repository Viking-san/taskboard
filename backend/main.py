from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import asyncio
from database import init_db, get_tasks_db, post_task_db, get_task_db_by_id, del_task_db_by_id, upd_task_db
from models import TaskCreate, TaskUpdate, TaskResponse
import aiosqlite
from contextlib import asynccontextmanager


DATABASE_URL = "taskboard.db"

@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    # всё что до yield — выполняется при старте сервера (startup)
    yield
    # всё что после yield — выполняется при остановке сервера (cleanup)

app = FastAPI(title="TaskBoard API", lifespan=lifespan)


# CORS — это разрешение браузеру обращаться к API с другого адреса
# Без этого твой frontend не сможет делать запросы к backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "TaskBoard API is running"}

@app.get("/tasks")
async def get_tasks():
    return {"tasks": await get_tasks_db()}

@app.get("/tasks/{task_id}")
async def get_task(task_id: int):
    task = await get_task_db_by_id(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

@app.delete("/tasks/{task_id}")
async def del_task(task_id: int):
    is_success = await del_task_db_by_id(task_id)
    if not is_success:
        raise HTTPException(status_code=404, detail="Task not found")
    return {'message': 'Task deleted successfully'}
    
@app.post("/tasks")
async def add_task(task: TaskCreate):
    is_success = await post_task_db(task)
    if not is_success:
        raise HTTPException(status_code=500, detail="Failed to create task")
    return {'message': 'Task created successfully'}
    
@app.patch('/tasks/{task_id}')
async def edit_task(task_id: int, task: TaskUpdate):
    is_success = await upd_task_db(task_id, task)
    if not is_success:
        raise HTTPException(status_code=404, detail="Task not found")
    return {'message': 'Task updated successfully'}
    