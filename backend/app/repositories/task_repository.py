from abc import ABC, abstractmethod

class TaskRepository(ABC):
    @abstractmethod
    async def create(self, title: str, description: str) -> dict:
        ...

    @abstractmethod
    async def get_all(self) -> list[dict]:
        ...

    @abstractmethod
    async def delete(self, task_id: str) -> bool:
        ...