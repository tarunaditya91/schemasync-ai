from fastapi import FastAPI
from backend.routes.worker_routes import router
from database.init_db import create_tables
from database.seed_db import seed_workers

create_tables()
seed_workers()

app = FastAPI(title="SchemaSync AI")

app.include_router(router)

@app.get("/")
def home():
    return {"message": "SchemaSync API is running"}