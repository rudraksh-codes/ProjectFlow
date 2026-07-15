from fastapi import APIRouter, status, Query, Response
from app.services.project_service import ProjectService
from app.schemas.project_schema import (ProjectCreate,
                                        ProjectUpdate,
                                        ProjectPatch,
                                        ProjectResponse)
from typing import List

router = APIRouter(
    prefix="/projects",
    tags=["Project"]
)

service = ProjectService()

@router.get("/", response_model=List[ProjectResponse],
            status_code=status.HTTP_200_OK)
async def get_projects(skip: int = Query(default=0, ge=0), limit: int = Query(default=10, ge=1)):
    
    projects = service.get_projects()

    return projects[skip: skip + limit] 


@router.get(
    "/{project_id}", 
    response_model=ProjectResponse,
    status_code=status.HTTP_200_OK
)
async def get_project(project_id: int):
    return service.get_project(project_id)


@router.post(
    "/",
    response_model=ProjectResponse,
    status_code=status.HTTP_201_CREATED
)
async def create_project(project: ProjectCreate):
    return service.create_project(project)

@router.put(
    "/{project_id}",
    response_model=ProjectResponse,
    status_code=status.HTTP_200_OK
)
async def update_project(project_id: int, project: ProjectUpdate):
    return service.update_project(project_id, project) 

@router.patch(
    "/{project_id}",
    response_model=ProjectResponse,
    status_code=status.HTTP_200_OK
)
async def patch_project(project_id: int, project: ProjectPatch  ):
    return service.patch_project(project_id, project)


@router.delete(
    "/{project_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
async def delete_project(project_id: int):
    service.delete_project(project_id)
