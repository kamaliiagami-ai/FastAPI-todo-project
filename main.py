from fastapi import FastAPI, Depends, HTTPException
from schema import Todo as TodoSchema, TodoCreate
from sqlalchemy.orm import Session
from database import sessionLocal, Base, engine
from models import Todo as TodoModel

Base.metadata.create_all(bind = engine)

app = FastAPI()

# dependency to get the database session
def get_db():
    db = sessionLocal()
    try:
        yield db
    finally:
        db.close()


#creating a new todo item
@app.post("/todos/", response_model = TodoSchema)
def create(todo: TodoCreate, db: Session = Depends(get_db)):
    db_todo = TodoModel(**todo.dict())
    db.add(db_todo)
    db.commit()
    db.refresh(db_todo)
    return db_todo

#getting all todo items
@app.get("/todos/", response_model = list[TodoSchema])
def read_todos(db: Session = Depends(get_db)):
    return db.query(TodoModel).all()

#getting a specific todo item by id
@app.get("/todos/{todo_id}", response_model = TodoSchema)
def read_todo(todo_id: int, db: Session = Depends(get_db)):
    db_todo = db.query(TodoModel).filter(TodoModel.id ==todo_id).first()
    if not db_todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    return db_todo

#put - updating a specific todo item by id
@app.put("/todos/{todo_id}", response_model = TodoSchema)
def update_todo(todo_id: int, updated: TodoCreate, db: Session = Depends(get_db)):
    db_todo = db.query(TodoModel).filter(TodoModel.id == todo_id).first()
    if not db_todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    for key, value in updated.dict().items():
        setattr(db_todo, key, value)
    db.commit()
    db.refresh(db_todo)
    return db_todo

#delete - deleting a specific todo item by id
@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int, db: Session = Depends(get_db)):
    db_todo = db.query(TodoModel).filter(TodoModel.id == todo_id).first()
    if not db_todo:
        raise HTTPException(status_code=404, detail = "Todo not found")
    db.delete(db_todo)
    db.commit()
    return {"message":"Todo deleted"}