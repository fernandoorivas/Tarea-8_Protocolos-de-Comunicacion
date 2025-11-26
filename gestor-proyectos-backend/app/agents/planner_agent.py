from datetime import datetime
from app.db import db

def planner_agent_generate_tasks(project):

    title = project.get("title", "").lower()

    tasks_base = [
        "Revisar instrucciones del profesor",
        "Calendarizar tiempos",
        "Revisar rúbrica de evaluación"
    ]

    if "física" in title or "fisica" in title:
        tasks_extra = [
            "Montar experimento",
            "Registrar resultados",
            "Realizar análisis",
            "Escribir reporte final",
            "Revisar formato y ortografía"
        ]

    elif "química" in title or "quimica" in title:
        tasks_extra = [
            "Preparar reactivos",
            "Hacer pruebas de laboratorio",
            "Anotar datos",
            "Crear conclusiones",
            "Hacer portada oficial"
        ]

    elif "programación" in title or "codigo" in title:
        tasks_extra = [
            "Analizar requerimientos",
            "Diseñar el algoritmo",
            "Codificar primera versión",
            "Probar y depurar",
            "Preparar entrega final"
        ]

    else:
        tasks_extra = [
            "Investigar tema principal",
            "Crear borrador",
            "Mejorar contenido",
            "Crear presentación final"
        ]

    all_tasks = tasks_base + tasks_extra

    tasks_collection = db.tasks
    
    created_task_ids = []

    for t in all_tasks:
        result = tasks_collection.insert_one({
            "project_id": str(project["_id"]),
            "title": t,
            "status": "pending",
            "created_at": datetime.utcnow()
        })
        created_task_ids.append(str(result.inserted_id))

    return created_task_ids
