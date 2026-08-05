from datetime import date, datetime
from sqlalchemy import Column, Integer, DateTime, String, Boolean
from database import Base


class Todo(Base):
    __tablename__ = 'TableToDo'
    id = Column(Integer, primary_key = True, index = True)
    title = Column(String, nullable = False)
    description = Column(String)
    due_time = Column(DateTime, default = datetime.utcnow)
    completed = Column(Boolean, default=False)    

