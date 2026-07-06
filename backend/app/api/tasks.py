from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app.core.exceptions import NotFoundError

from app.core.database import get_db, get_mongo_db
from app.core.security import get_current_user_email
from app.repositories.mssql_task_repository import MSSQLTaskRepository
from app.repositories.mongo_task_repository import MongoTaskRepository
from app.schemas.task import TaskCreate, TaskResponse

router = APIRouter(prefix="/tasks", tags=["tasks"])


def get_task_repository(db_choice: str, db: Session, mongo_db):
    if db_choice == "mongo":
        return MongoTaskRepository(mongo_db)
    return MSSQLTaskRepository(db)


@router.post("/", response_model=TaskResponse)
async def create_task(
    task_data: TaskCreate,
    db_choice: str = Query(default="mssql", pattern="^(mssql|mongo)$"),
    db: Session = Depends(get_db),
    mongo_db=Depends(get_mongo_db),
    current_user_email: str = Depends(get_current_user_email),
):
    repository = get_task_repository(db_choice, db, mongo_db)
    result = await repository.create(task_data.title, task_data.description)
    result["id"] = str(result["id"])
    return result


@router.get("/", response_model=list[TaskResponse])
async def list_tasks(
    db_choice: str = Query(default="mssql", pattern="^(mssql|mongo)$"),
    db: Session = Depends(get_db),
    mongo_db=Depends(get_mongo_db),
    current_user_email: str = Depends(get_current_user_email),
):
    repository = get_task_repository(db_choice, db, mongo_db)
    results = await repository.get_all()
    for r in results:
        r["id"] = str(r["id"])
    return results


@router.delete("/{task_id}")
async def delete_task(
    task_id: str,
    db_choice: str = Query(default="mssql", pattern="^(mssql|mongo)$"),
    db: Session = Depends(get_db),
    mongo_db=Depends(get_mongo_db),
    current_user_email: str = Depends(get_current_user_email),
):
    repository = get_task_repository(db_choice, db, mongo_db)
    deleted = await repository.delete(task_id)
    if not deleted:
        raise NotFoundError("Gorev bulunamadi")
    return {"message": "Gorev silindi"}