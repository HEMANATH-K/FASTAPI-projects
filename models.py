from sqlalchemy import Column, Integer, String, Boolean
from database import Base  

class Todo(Base):
    __tablename__ = "todos_list"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)        # Added length
    description = Column(String(1000), nullable=False) # Added length
    completed = Column(Boolean, default=False)

