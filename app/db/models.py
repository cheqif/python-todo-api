from sqlalchemy import Column, Integer, String, Boolean
from app.db.base import Base

class Todo(Base):
    __tablename__ = "todos"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False, index=True)
    description = Column(String(1024), nullable=True)
    completed = Column(Boolean, default=False, nullable=False)