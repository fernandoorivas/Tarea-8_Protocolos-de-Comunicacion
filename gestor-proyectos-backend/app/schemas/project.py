from datetime import date, datetime
from typing import Optional
from pydantic import BaseModel, Field


class ProjectBase(BaseModel):
    title: str = Field(..., description="Nombre del proyecto escolar")
    description: Optional[str] = Field(
        None, description="Descripción general del proyecto"
    )
    subject: Optional[str] = Field(
        None, description="Materia o curso al que pertenece"
    )
    final_deadline: date = Field(
        ..., description="Fecha límite final del proyecto"
    )
    status: Optional[str] = Field(
        "Pendiente", description="Estado del proyecto (Pendiente / Hecha)"
    )


class ProjectCreate(ProjectBase):
    pass


class ProjectResponse(ProjectBase):
    id: str = Field(..., description="ID del proyecto (MongoDB)")
    progress: float = Field(
        0.0, description="Porcentaje de avance del proyecto (0-100)"
    )
    created_at: datetime = Field(
        ..., description="Fecha de creación del proyecto en el sistema"
    )

    class Config:
        orm_mode = True

class ProjectUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    subject: Optional[str] = None
    final_deadline: Optional[date] = None
    status: Optional[str] = None
    progress: Optional[float] = None
