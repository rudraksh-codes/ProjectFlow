from fastapi import HTTPException

from app.repositories.project_repository import ProjectRepository


class ProjectService:

    def __init__(self):
        self.repository = ProjectRepository()

    def get_projects(self):
        return self.repository.get_all()

    def get_project(self, project_id: int):

        project = self.repository.get_by_id(project_id)

        if project is None:
            raise HTTPException(
                status_code=404,
                detail="Project not found"
            )

        return project

    def create_project(self, project):

        return self.repository.create(project.model_dump())

    def update_project(self, project_id: int, project):

        updated = self.repository.update(
            project_id,
            project.model_dump()
        )

        if updated is None:
            raise HTTPException(
                status_code=404,
                detail="Project not found"
            )

        return updated

    def patch_project(self, project_id: int, project):

        updated = self.repository.patch(
            project_id,
            project.model_dump(exclude_unset=True)
        )

        if updated is None:
            raise HTTPException(
                status_code=404,
                detail="Project not found"
            )

        return updated

    def delete_project(self, project_id: int):

        deleted = self.repository.delete(project_id)

        if not deleted:
            raise HTTPException(
                status_code=404,
                detail="Project not found"
            )