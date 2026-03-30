# app/models/task.py (updated)
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, JSON
from sqlalchemy.orm import relationship
import datetime
from app.db.database import Base

class Task(Base):
    __tablename__ = "tasks"  # lowercase recommended for consistency

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)  # assuming User model has "id"
    algorithm_id = Column(Integer, ForeignKey("algorithms.id"), nullable=False)
    params = Column(JSON, nullable=True)  # Stores dynamic parameters as JSON
    status = Column(String, default="pending", nullable=False)  # Status of the task: pending, processing, success, failed

    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    # Relationships
    algorithm = relationship("Algorithm", backref="tasks")
    file_params = relationship("FileParam", back_populates="task", cascade="all, delete-orphan")