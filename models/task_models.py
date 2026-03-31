from datetime import datetime
from pydantic import BaseModel, Field
from typing import Optional
from enum import Enum

# Define Enums for Task Priority and Status to ensure strict validation
class Priority(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"

class Status(str, Enum):
    PENDING = "pending"
    COMPLETED = "completed"

# Basic Task properties shared across creation and representation
class TaskBase(BaseModel):
    title: str = Field(..., description="The title of the task", example="Learn FastAPI Basics")
    description: Optional[str] = Field(None, description="Detailed description of the task", example="Read documentation and practice building API endpoints")
    priority: Priority = Field(default=Priority.MEDIUM, description="Task urgency level")
    status: Status = Field(default=Status.PENDING, description="Current status of the task")

# Model for creating a new task - inherits all fields from TaskBase
class TaskCreate(TaskBase):
    pass

# Model for updating an existing task - all fields are optional
class TaskUpdate(BaseModel):
    title: Optional[str] = Field(None, description="New title for the task")
    description: Optional[str] = Field(None, description="New description for the task")
    priority: Optional[Priority] = Field(None, description="New priority for the task")
    status: Optional[Status] = Field(None, description="New status for the task")

# Full Task model including ID and creation timestamp
class Task(TaskBase):
    id: int = Field(..., description="Unique identifier for the task")
    created_at: datetime = Field(default_factory=datetime.now, description="Timestamp of when the task was created")
