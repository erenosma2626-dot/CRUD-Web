from sqlalchemy.orm import Session
from app.repositories.task_repository import TaskRepository
from app.models.task import Task


class MSSQLTaskRepository(TaskRepository):
    def __init__(self, db: Session):
        self.db = db

    async def create(self, title: str, description: str) -> dict:
        new_task = Task(title=title, description=description)
        self.db.add(new_task)
        self.db.commit()
        self.db.refresh(new_task)
        return {"id": new_task.id, "title": new_task.title, "description": new_task.description}

    async def get_all(self) -> list[dict]:
        tasks = self.db.query(Task).all()
        return [{"id": t.id, "title": t.title, "description": t.description} for t in tasks]
    
    async def delete(self, task_id: str) -> bool:
        task = self.db.query(Task).filter(Task.id == int(task_id)).first()
        if not task:
            return False
        self.db.delete(task)
        self.db.commit()
        return True