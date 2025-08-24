# main.py
import uvicorn
from fastapi import FastAPI, HTTPException, status, Body
from uuid import UUID
from typing import List, Optional
from models import TaskDB,  TaskStatus
from database import task_manager

app = FastAPI(description='crud system')

@app.post("/tasks/", 
          response_model=TaskDB,
          status_code=status.HTTP_201_CREATED,
          summary='Create task',
          description='Create new task with parameters')
async def create_task(task: TaskDB):
    """Создать новую задачу"""
    return await task_manager.create_task(task)

@app.get("/tasks/", response_model=List[TaskDB])
async def get_all_tasks():
    """Посмотреть все задачи"""
    return await task_manager.get_all_tasks()

@app.get("/tasks/{task_id}", response_model=TaskDB)
async def get_task_by_id(task_id: UUID):
    task = await task_manager.get_task_by_id(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Задача не найдена")
    return task

@app.delete("/tasks/{task_id}")
async def delete_task(task_id: UUID):
    success = await task_manager.delete_task(task_id)
    if not success:
        raise HTTPException(status_code=404, detail="Задача не найдена")
    return {"message": "Задача удалена"}


@app.patch("/tasks/{task_id}", response_model=TaskDB)
async def update_task(
        task_id: UUID,
        title: Optional[str] = Body(None),
        description: Optional[str] = Body(None),
        status: Optional[TaskStatus] = Body(None)
):
    """Обновить задачу через TaskManager"""
    update_kwargs = {}
    if title is not None:
        update_kwargs['title'] = title
    if description is not None:
        update_kwargs['description'] = description
    if status is not None:
        update_kwargs['status'] = status
    task = await task_manager.update_task(task_id, **update_kwargs)
    if not task:
        raise HTTPException(status_code=404, detail="Задача не найдена или нечего обновлять")
    return task




if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)