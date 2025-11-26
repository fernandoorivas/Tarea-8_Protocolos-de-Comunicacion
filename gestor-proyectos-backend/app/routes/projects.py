from datetime import datetime, time
from typing import List

from bson import ObjectId
from fastapi import APIRouter, HTTPException

from app.db import get_projects_collection
from app.schemas.project import ProjectCreate, ProjectResponse, ProjectUpdate

from app.agents.planner_agent import planner_agent_generate_tasks


router = APIRouter()


def project_doc_to_response(doc) -> ProjectResponse:

    final_deadline_dt = doc.get("final_deadline")
    if isinstance(final_deadline_dt, datetime):
        final_deadline = final_deadline_dt.date()
    else:
        final_deadline = final_deadline_dt

    return ProjectResponse(
        id=str(doc["_id"]),
        title=doc["title"],
        description=doc.get("description"),
        subject=doc.get("subject"),
        final_deadline=final_deadline,
        status=doc.get("status", "Pendiente"),
        progress=doc.get("progress", 0.0),
        created_at=doc.get("created_at", datetime.utcnow()),
    )


@router.post("/", response_model=ProjectResponse)
def create_project(project: ProjectCreate):
    collection = get_projects_collection()

    data = project.dict()

    data["final_deadline"] = datetime.combine(
        data["final_deadline"], time.min
    )

    data["created_at"] = datetime.utcnow()
    data["progress"] = 0.0
    result = collection.insert_one(data)
    created = collection.find_one({"_id": result.inserted_id})
    created_tasks = planner_agent_generate_tasks(created)
    print("Subtareas creadas por el Planner Agent:", created_tasks)

    return project_doc_to_response(created)


@router.get("/", response_model=List[ProjectResponse])
def list_projects():
    collection = get_projects_collection()
    docs = list(collection.find())
    return [project_doc_to_response(doc) for doc in docs]


@router.get("/{project_id}", response_model=ProjectResponse)
def get_project(project_id: str):
    collection = get_projects_collection()
    try:
        oid = ObjectId(project_id)
    except Exception:
        raise HTTPException(status_code=400, detail="ID inválido")

    doc = collection.find_one({"_id": oid})
    if not doc:
        raise HTTPException(status_code=404, detail="Proyecto no encontrado")

    return project_doc_to_response(doc)

@router.patch("/{project_id}", response_model=ProjectResponse)
def update_project(project_id: str, updates: ProjectUpdate):
    collection = get_projects_collection()

    try:
        oid = ObjectId(project_id)
    except Exception:
        raise HTTPException(status_code=400, detail="ID inválido")

    update_data = updates.dict(exclude_unset=True)

    if "final_deadline" in update_data and update_data["final_deadline"] is not None:
        update_data["final_deadline"] = datetime.combine(
            update_data["final_deadline"], time.min
        )

    if not update_data:
        raise HTTPException(status_code=400, detail="No hay campos para actualizar")

    result = collection.update_one({"_id": oid}, {"$set": update_data})
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Proyecto no encontrado")

    doc = collection.find_one({"_id": oid})
    return project_doc_to_response(doc)