from fastapi import FastAPI
from backend.routes.worker_routes import router

app = FastAPI(title="SchemaSync AI")

app.include_router(router)

@app.get("/")
def home():
    return {"message": "SchemaSync API is running"}