from uuid import UUID
from fastapi.testclient import TestClient
from tz import app


class TestBasicFunctionality:
    """Базовые тесты приложения"""

    def test_create_task(self):
        """Тест создания задачи"""
        with TestClient(app) as client:  # ← Используем TestClient!
            response = client.post("/tasks/", json={
                "title": "Тестовая задача",
                "description": "Тестовое описание"
            })

            assert response.status_code == 201
            data = response.json()
            assert data["title"] == "Тестовая задача"
            assert data["description"] == "Тестовое описание"
            assert data["status"] == "created"
            assert UUID(data["id"])

    def test_get_all_tasks(self):
        """Тест получения всех задач"""
        with TestClient(app) as client:
            # Создаем задачу
            client.post("/tasks/", json={"title": "Задача 1"})

            # Получаем все задачи
            response = client.get("/tasks/")

            assert response.status_code == 200
            tasks = response.json()
            assert len(tasks) == 2
            assert tasks[1]["title"] == "Задача 1"

    def test_update_task(self):
        """Тест обновления задачи"""
        with TestClient(app) as client:
            # Создаем задачу
            create_response = client.post("/tasks/", json={
                "title": "Старое название"
            })
            task_id = create_response.json()["id"]

            # Обновляем задачу
            update_response = client.patch(f"/tasks/{task_id}", json={
                "title": "Новое название",
                "status": "completed"
            })

            assert update_response.status_code == 200
            data = update_response.json()
            assert data["title"] == "Новое название"
            assert data["status"] == "completed"

    def test_delete_task(self):
        """Тест удаления задачи"""
        with TestClient(app) as client:
            create_response = client.post("/tasks/", json={
                "title": "Задача для удаления"
            })
            task_id = create_response.json()["id"]

            delete_response = client.delete(f"/tasks/{task_id}")
            assert delete_response.status_code == 200

            get_response = client.get(f"/tasks/{task_id}")
            assert get_response.status_code == 404