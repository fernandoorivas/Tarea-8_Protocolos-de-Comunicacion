
from bson import ObjectId
from app.db import db


def mark_task_as_done(task_id: str) -> float:
    tasks_col = db.tasks
    projects_col = db.projects

    try:
        task_oid = ObjectId(task_id)
    except Exception:
        raise ValueError("task_id inválido")

    task = tasks_col.find_one({"_id": task_oid})
    if not task:
        raise ValueError("Tarea no encontrada")

    tasks_col.update_one(
        {"_id": task_oid},
        {"$set": {"status": "done"}}
    )

    project_id = task["project_id"]

    project_filters = []
    if isinstance(project_id, ObjectId):
        project_filters.append({"project_id": project_id})
        project_filters.append({"project_id": str(project_id)})
        project_oid = project_id
    else:
        project_filters.append({"project_id": project_id})
        try:
            project_oid = ObjectId(project_id)
            project_filters.append({"project_id": project_oid})
        except Exception:
            project_oid = project_id  

    query = {"$or": project_filters}

    all_tasks = list(tasks_col.find(query))
    total = len(all_tasks)
    done_count = sum(1 for t in all_tasks if t.get("status") == "done")

    progress = (done_count / total * 100) if total > 0 else 0.0

    try:
        projects_col.update_one(
            {"_id": project_oid if isinstance(project_oid, ObjectId) else ObjectId(str(project_oid))},
            {"$set": {"progress": progress}},
        )
    except Exception:
        pass

    return progress
