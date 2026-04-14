from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import asyncio

app = FastAPI(title="TaskBoard API")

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

@app.get("/health")
async def health():
    await asyncio.sleep(4)  # имитируем async операцию (например, запрос к БД)
    return {"status": "healthy"}