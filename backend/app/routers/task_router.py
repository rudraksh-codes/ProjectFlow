from fastapi import APIRouter, Query, status, Path
from app.services.task_service import TaskService
from app.schemas.task_schema import (
    TaskCreate,
    TaskPatch,
    TaskResponse,
    TaskUpdate
)
from typing import List
from app.schemas.task_schema import TaskStatus

router = APIRouter(
    prefix="/tasks",
    tags=["Task"]
)

service = TaskService()

@router.get(
    "/",
    response_model=List[TaskResponse],
    status_code=status.HTTP_200_OK
)
async def get_tasks(
    status_filter: TaskStatus | None = Query(
        default = None,
        alias = "status",
        description="show tasks having status : "
    )
):
    tasks = service.get_tasks()

    if status_filter: 
        return [
            task
            for task in tasks
            if status_filter == task["status"]
        ]
    
    return tasks


@router.get(
    "/{task_id}",
    response_model = TaskResponse,
    status_code=status.HTTP_200_OK
)
async def get_task(
    task_id: int = Path(
        ..., 
        ge=1,
        description="task_id"
    )
):
    return service.get_task(task_id)


@router.post(
    "/",
    response_model= TaskResponse,
    status_code=status.HTTP_201_CREATED
)
async def create_task(
    task_data: TaskCreate
):
    return service.create_task(task_data)


@router.put(
    "/{task_id}",
    response_model=TaskResponse,
    status_code=status.HTTP_200_OK
)
async def update_task(
    task_data: TaskUpdate,
    task_id: int = Path(
        ..., 
        ge=1,
        description="task_id"
    )
):
    return service.update_task(task_id, task_data)


@router.patch(
    "/{task_id}",
    response_model=TaskPatch,
    status_code=status.HTTP_200_OK
)
async def patch_task(
    task_data: TaskPatch, 
    task_id: int = Path(
        ..., 
        ge=1,
        description="task_id"
    )
):
    return service.patch_task(task_id, task_data)

@router.delete(
    "/{task_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
async def delete_task(
    task_id: int = Path(
        ..., 
        ge=1,
        description="task_id"
    )
):
    service.delete_task(task_id)