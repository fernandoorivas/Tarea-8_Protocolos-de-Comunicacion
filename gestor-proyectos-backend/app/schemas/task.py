from datetime import datetime
from pydantic import BaseModel, Field
from typing import Optional
from typing import Literal


class TaskBase(BaseModel):
    title: str = Field(..., description="Nombre de la subtarea")
    status: str = Field(
        "pending",
        description="Estado de la tarea: pending | in_progress | done"
    )
    project_id: str


class TaskCreate(BaseModel):
    title: str
    project_id: str


class TaskUpdateStatus(BaseModel):
    status: str = Field(..., description="Nuevo estado: pending | in_progress | done")


class TaskResponse(TaskBase):
    id: str
    created_at: datetime

    class Config:
        from_attributes = True  # equivalente a orm_mode en Pydantic v2

class TaskStatusUpdate(BaseModel):
    status: Literal["pending", "in_progress", "done"]

