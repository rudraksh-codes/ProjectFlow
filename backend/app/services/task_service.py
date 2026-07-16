from app.repositories.task_repository import TaskRepository
from fastapi import HTTPException

class TaskService:
    def __init__(self):
        self.repository = TaskRepository() 

    def get_tasks(self):
        return self.repository.get_all()
    
    def get_task(self, task_id: int):
        task = self.repository.get_by_id(task_id)

        if task is None : 
            raise HTTPException(status_code=404, detail="task not found") 
        
        return task
    
    def create_task(self, task_data) :
        return self.repository.create(task_data.model_dump())

    def update_task(self, task_id: int, task_data):
        task = self.repository.update(
            task_id,
            task_data.model_dump()
        )
        if task is None:
            raise HTTPException(status_code=404, detail="task not found") 
        
        return task
    
    def patch_task(self, task_id: int, task_data):
        task = self.repository.patch(
            task_id,
            task_data.model_dump(exclude_unset=True)
        )
        if task is None:
            raise HTTPException(status_code=404, detail="task not found") 
        
        return task 
        
    def delete_task(self, task_id: int):
        deleted = self.repository.delete(task_id)
        if not deleted : 
            raise HTTPException(status_code=404, detail="task not found")
