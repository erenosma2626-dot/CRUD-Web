from motor.motor_asyncio import AsyncIOMotorDatabase
from app.repositories.task_repository import TaskRepository
from bson import ObjectId


class MongoTaskRepository(TaskRepository):
    def __init__(self, db: AsyncIOMotorDatabase):
        self.collection = db["tasks"]

    async def create(self, title: str, description: str) -> dict:
        task = {"title": title, "description": description}
        result = await self.collection.insert_one(task)
        return {"id": str(result.inserted_id), "title": title, "description": description}

    async def get_all(self) -> list[dict]:
        tasks = []
        async for task in self.collection.find():
            tasks.append({
                "id": str(task["_id"]),
                "title": task["title"],
                "description": task.get("description"),
            })
        return tasks
    
    async def delete(self, task_id: str) -> bool:
        result = await self.collection.delete_one({"_id": ObjectId(task_id)})
        return result.deleted_count > 0