from datetime import datetime, timezone
from typing import List

from bson import ObjectId

from app.db import db
from app.schemas.notifier import NotifierRequest, NotifierResponse, Notification


def _days_between(today: datetime, deadline: datetime) -> int:
    return (deadline.date() - today.date()).days


def build_notifications(req: NotifierRequest) -> NotifierResponse:
 
    projects_col = db.projects

    query = {}
    if req.project_id:
        try:
            oid = ObjectId(req.project_id)
            query = {"_id": oid}
        except Exception:
            query = {"_id": req.project_id}

    docs = list(projects_col.find(query or {}))

    today = datetime.now(timezone.utc)
    notifs: List[Notification] = []

    for p in docs:
        deadline = p.get("final_deadline")
        if not isinstance(deadline, datetime):
            continue

        days = _days_between(today, deadline)
        progress = float(p.get("progress", 0.0))

        if days < 0:
            msg = (
                f"Proyecto atrasado: '{p.get('title')}' venció hace "
                f"{-days} día(s) y lleva {progress:.0f}% de avance."
            )
        elif days == 0:
            msg = (
                f"Se entrega HOY: '{p.get('title')}' y va en "
                f"{progress:.0f}% de avance."
            )
        elif days <= req.days_ahead:
            msg = (
                f"Entrega próxima: '{p.get('title')}' se entrega "
                f"en {days} día(s). Avance actual: {progress:.0f}%."
            )
        else:
            continue

        notifs.append(
            Notification(
                project_id=str(p["_id"]),
                project_title=p.get("title", ""),
                subject=p.get("subject"),
                final_deadline=deadline,
                days_to_deadline=days,
                progress=progress,
                message=msg,
            )
        )

    return NotifierResponse(notifications=notifs)
