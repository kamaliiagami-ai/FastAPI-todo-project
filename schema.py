from pydantic import BaseModel, ConfigDict
from datetime import datetime

class TodoBase(BaseModel):
    title: str
    description: str| None = None
    due_time: datetime
    completed: bool = False

class TodoCreate(TodoBase):
    pass

class Todo(TodoBase):
    id: int

    class Config:
        model_config = ConfigDict(from_attributes=True)
        