import os
from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()

MONGO_URL = os.getenv("MONGO_URL")
MONGO_DB_NAME = os.getenv("MONGO_DB_NAME", "gestor_proyectos_escolares")

if not MONGO_URL:
    raise RuntimeError("MONGO_URL no está definida. Revisa tu archivo .env")

print(">>> Conectando a Mongo en:", MONGO_URL)

client = MongoClient(MONGO_URL)
db = client[MONGO_DB_NAME]

def get_projects_collection():
    return db["projects"]

def get_tasks_collection():
    return db["tasks"]
