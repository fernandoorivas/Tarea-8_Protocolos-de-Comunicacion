import os
from typing import Optional
from bson import ObjectId
from dotenv import load_dotenv

import google.genai as genai
from google.genai import errors as genai_errors

from app.db import db
from app.schemas.knowledge import QuestionRequest, AnswerResponse

# ================== CONFIG GEMINI ==================

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise RuntimeError("❌ GEMINI_API_KEY no está configurada en .env")

client = genai.Client(api_key=API_KEY)

# Modelo de la API nueva (si tu cuenta lo soporta)
MODEL_ID = "models/gemini-2.5-flash"


# ================== CONTEXTO DEL PROYECTO ==================

def _get_project_context(project_id: Optional[str]) -> str:
    if not project_id:
        return ""

    projects_col = db.projects
    tasks_col = db.tasks

    try:
        pid = ObjectId(project_id)
    except Exception:
        pid = project_id

    project = projects_col.find_one({"_id": pid})
    if not project:
        return ""

    ctx = []
    ctx.append(f"Título del proyecto: {project.get('title')}")
    ctx.append(f"Materia: {project.get('subject')}")
    ctx.append(f"Descripción: {project.get('description')}")
    ctx.append(f"Fecha límite: {project.get('final_deadline')}")
    ctx.append("")

    tasks = list(tasks_col.find({"project_id": project_id}))
    if tasks:
        ctx.append("Tareas registradas:")
        for t in tasks:
            ctx.append(f"- {t.get('title')} (estado: {t.get('status', 'pendiente')})")

    return "\n".join(ctx)


def _build_prompt(req: QuestionRequest) -> str:
    context = _get_project_context(req.project_id)

    prompt = (
        "Eres un asistente experto en organización escolar. "
        "Ayudas a estudiantes a entender y avanzar sus proyectos.\n\n"
    )

    if context:
        prompt += "📌 CONTEXTO DEL PROYECTO:\n"
        prompt += context + "\n\n"

    prompt += f" PREGUNTA DEL ESTUDIANTE:\n{req.question}\n\n"
    prompt += "Responde de forma clara, útil, práctica y en español."

    return prompt


def _call_gemini(prompt: str) -> str:
    try:
        response = client.models.generate_content(
            model=MODEL_ID,
            contents=prompt,
        )
        return response.text or "Gemini no retornó texto."
    except genai_errors.ClientError as e:
        print("Error de Gemini:", repr(e))
        return (
            "No pude contactar a Gemini (error de API). "
            "Revisa que tu API key tenga acceso al modelo "
            f"'{MODEL_ID}'. Detalle técnico: {e}"
        )
    except Exception as e:
        print("Error inesperado con Gemini:", repr(e))
        return "Ocurrió un error inesperado al llamar a Gemini."


# ================== FUNCIÓN PÚBLICA QUE USA FASTAPI ==================

def answer_question(req: QuestionRequest) -> AnswerResponse:
    prompt = _build_prompt(req)
    answer = _call_gemini(prompt)

    return AnswerResponse(
        answer=answer,
        used_project_id=req.project_id,
        used_sources=["project_context", "tasks_collection"]
    )
