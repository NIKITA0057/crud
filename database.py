from datetime import datetime
from typing import Dict, List, Optional
from uuid import UUID
from models import TaskDB, TaskStatus


class TaskManager:
    def __init__(self):
        self.tasks: Dict[UUID, TaskDB] = {}

    async def create_task(self, task_data: TaskDB) -> TaskDB:
        task = TaskDB(
            title=task_data.title,
            description=task_data.description,
            status=TaskStatus.CREATED
        )
        self.tasks[task.id] = task
        return task

    async def update_task(self, task_id: UUID, **kwargs) -> Optional[TaskDB]:
        if task_id not in self.tasks:
            return None
        task = self.tasks[task_id]
        updated = False

        allowed_fields = {'title', 'description', 'status'}
        print('1')
        for field, value in kwargs.items():
            print('2')
            if field in allowed_fields:
                print('3')
                setattr(task, field, value)
            if hasattr(task, field) and field in allowed_fields:
                print('4')
                setattr(task, field, value)
                updated = True
                print(f"Обновлено поле: {field} = {value}")
            else:
                print(f"  Пропущено поле: {field} (не существует или запрещено)")

        if updated:
            print('5')
            # Обновляем время изменения
            task.updated_at = datetime.now()
            print(f"🔄 Время обновления: {task.updated_at}")

        return task if updated else None

    async def get_all_tasks(self) -> List[TaskDB]:
        print(list(self.tasks.values()))
        return list(self.tasks.values())

    async def get_task_by_id(self, task_id: UUID) -> Optional[TaskDB]:
        return self.tasks.get(task_id)

    async def delete_task(self, task_id: UUID) -> bool:
        if task_id in self.tasks:
            del self.tasks[task_id]
            return True
        return False


task_manager = TaskManager()