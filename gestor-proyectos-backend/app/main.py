from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import projects, tasks, knowledge, notifier

app = FastAPI(
    title="Gestor de Proyectos Escolares Multiagente",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(projects.router,  prefix="/projects",  tags=["Projects"])
app.include_router(tasks.router,     prefix="/tasks",     tags=["Tasks"])
app.include_router(knowledge.router, prefix="/knowledge", tags=["Knowledge"])
app.include_router(notifier.router,  prefix="/notifier",  tags=["Notifier"])


@app.get("/")
def root():
    return {"message": "Sistema Multiagente para proyectos escolares 🚀"}
