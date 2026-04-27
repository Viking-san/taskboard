from pydantic import BaseModel
from typing import Optional

class TaskCreate(BaseModel):   # для создания (без id)
    title: str
    description: Optional[str] = ""
    status: str = "TODO"

class TaskUpdate(BaseModel):   # для обновления (всё опционально)
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None

class TaskResponse(BaseModel): # для ответа (с id)
    id: int
    title: str
    description: str
    status: str