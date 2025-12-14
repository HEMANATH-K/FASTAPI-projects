from fastapi import FastAPI, Depends,HTTPException
from sqlalchemy.orm import Session

from database import engine, Base, SessionLocal
from models import Todo
from schemas import TodoCreate
from schemas  import Todo as TodoSchema

# Create all tables
Base.metadata.create_all(bind=engine)

app = FastAPI()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/todos", response_model=TodoCreate)
def create_todo(todo: TodoCreate, db: Session = Depends(get_db)):
    db_todo = Todo(**todo.dict())
    db.add(db_todo)
    db.commit()
    db.refresh(db_todo)
    return db_todo
@app.get("/todos",response_model=list[TodoSchema])
def read_todos(db:Session=Depends(get_db)):
    todos=db.query(Todo).all()
    return todos
@app.get("/todos/{todo.id}",response_model=TodoSchema)
def read_todo(todo_id:int,db:Session=Depends(get_db)):
 todo=db.query(Todo).filter(Todo.id==todo_id).first()
 if not todo:
    raise HTTPException(Status_code=404,detail="TODO NOT FOUND")
 return todo
@app.put("/todos/{todo.id}",response_model=TodoSchema)
def update_todo(todo_id:int,updated:TodoCreate,db:Session=Depends(get_db)):
    todo=db.query(Todo).filter(todo.id==Todo_id).first()
    if not todo:
        raise HTTPException(Status_code=404,detail="Not found")
    for key,value in updated.dict().items():
        setattr(todo,key,value)
    db.commit()
    db.refresh(todo)

    return todo

