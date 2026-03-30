# app/models/file_param.py
from sqlalchemy import Column, Integer, String, LargeBinary, ForeignKey
from sqlalchemy.orm import relationship
from app.db.database import Base

class FileParam(Base):
    __tablename__ = "file_params"

    id = Column(Integer, primary_key=True, index=True)
    filetype = Column(String(50), nullable=False)  # e.g., 'csv', 'json'
    data = Column(LargeBinary, nullable=False)  # Binary data (e.g., file content)

    # Foreign key to Task
    task_id = Column(Integer, ForeignKey("tasks.id"))
    task = relationship("Task", back_populates="file_params")