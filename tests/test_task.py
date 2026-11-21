import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.task_service import clear_tasks

client = TestClient(app)


@pytest.fixture(autouse=True)
def reset_tasks():
    clear_tasks()


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_home_page():
    response = client.get("/")

    assert response.status_code == 200
    assert "TaskFlow" in response.text
    assert "Nenhuma tarefa cadastrada" in response.text


def test_create_task():
    response = client.post(
        "/tasks",
        data={"title": "Estudar Jenkins"},
        follow_redirects=False
    )

    assert response.status_code == 303
    assert "Estudar Jenkins" in client.get("/").text


def test_blank_task_is_not_created():
    client.post(
        "/tasks",
        data={"title": "   "},
        follow_redirects=False
    )

    assert "Nenhuma tarefa cadastrada" in client.get("/").text


def test_toggle_task():
    client.post(
        "/tasks",
        data={"title": "Teste"},
        follow_redirects=False
    )

    client.post("/tasks/1/toggle", follow_redirects=False)

    response = client.get("/")

    assert "Reabrir" in response.text


def test_delete_task():
    client.post(
        "/tasks",
        data={"title": "Excluir tarefa"},
        follow_redirects=False
    )

    client.post("/tasks/1/delete", follow_redirects=False)

    assert "Nenhuma tarefa cadastrada" in client.get("/").text