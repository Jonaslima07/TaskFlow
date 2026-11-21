from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.routes import router

app = FastAPI(
    title="TaskFlow",
    description="Gerenciador de tarefas",
    version="1.0.0"
)

app.mount(
    "/static",
    StaticFiles(directory="app/static"),
    name="static"
)

app.include_router(router)


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }