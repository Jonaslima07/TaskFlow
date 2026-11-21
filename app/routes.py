from fastapi import APIRouter, Request, Form
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates

from app.task_service import (
    create_task,
    get_tasks,
    toggle_task,
    delete_task
)

router = APIRouter()

templates = Jinja2Templates(directory="app/templates")


@router.get("/")
def home(request: Request):
    tasks = get_tasks()

    completed = sum(task.completed for task in tasks)
    pending = len(tasks) - completed

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "tasks": tasks,
            "total": len(tasks),
            "completed": completed,
            "pending": pending
        }
    )


@router.post("/tasks")
def add_task(title: str = Form(...)):
    title = title.strip()

    if title:
        create_task(title)

    return RedirectResponse("/", status_code=303)


@router.post("/tasks/{task_id}/toggle")
def change_task_status(task_id: int):
    toggle_task(task_id)

    return RedirectResponse("/", status_code=303)


@router.post("/tasks/{task_id}/delete")
def remove_task(task_id: int):
    delete_task(task_id)

    return RedirectResponse("/", status_code=303)