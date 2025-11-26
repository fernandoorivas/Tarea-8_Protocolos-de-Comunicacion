from fastapi import APIRouter, HTTPException, Query
from typing import List, Optional
from bson import ObjectId
from datetime import datetime
from app.agents.executor_agent import mark_task_as_done
from app.db import db
from app.schemas.task import TaskResponse, TaskCreate, TaskStatusUpdate  

router = APIRouter()


def task_doc_to_response(doc) -> TaskResponse:
    return TaskResponse(
        id=str(doc["_id"]),
        title=doc["title"],
        status=doc.get("status", "pending"),
        project_id=str(doc["project_id"]),
        created_at=doc["created_at"],
    )


@router.get("/", response_model=List[TaskResponse])
def list_tasks(
    project_id: Optional[str] = Query(
        default=None,
        description="Filtrar por proyecto (opcional)",
    )
):
    collection = db.tasks
    query: dict = {}

    if project_id is not None:
        try:
            oid = ObjectId(project_id)
            query = {
                "$or": [
                    {"project_id": project_id}, 
                    {"project_id": oid},        
                ]
            }
        except Exception:
            query = {"project_id": project_id}

    docs = list(collection.find(query).sort("created_at", 1))
    return [task_doc_to_response(d) for d in docs]


@router.get("/{task_id}", response_model=TaskResponse)
def get_task(task_id: str):
    collection = db.tasks
    doc = collection.find_one({"_id": ObjectId(task_id)})
    if not doc:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")
    return task_doc_to_response(doc)


@router.post("/", response_model=TaskResponse)
def create_task(task: TaskCreate):
    collection = db.tasks

    data = {
        "title": task.title,
        "project_id": ObjectId(task.project_id),
        "status": "pending",
        "created_at": datetime.utcnow(),
    }

    result = collection.insert_one(data)
    doc = collection.find_one({"_id": result.inserted_id})
    return task_doc_to_response(doc)


@router.patch("/{task_id}/status", response_model=TaskResponse)
def update_task_status_endpoint(task_id: str, body: TaskStatusUpdate):
    collection = db.tasks

    result = collection.update_one(
        {"_id": ObjectId(task_id)},
        {"$set": {"status": body.status}},
    )
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")

    doc = collection.find_one({"_id": ObjectId(task_id)})
    return task_doc_to_response(doc)

@router.post("/{task_id}/complete")
def complete_task(task_id: str):
    try:
        new_progress = mark_task_as_done(task_id)
    except ValueError:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")

    return {
        "message": "Tarea marcada como completada",
        "new_project_progress": new_progress,
    }
