tasks = []
next_task_id = 1 


class TaskRepository:
    
    def get_all(self):
        return tasks #as we'll refer the same list 
    
    def get_by_id(self, task_id: int):
        for task in tasks : 
            if task["id"] == task_id : 
                return task 
        return None 
    
    def create(self, task_data: dict):
        global next_task_id #as we'll change the address

        task = {
            "id" : next_task_id,
            **task_data
        }

        tasks.append(task)

        next_task_id += 1 

        return task

    def update(self, task_id: int, task_data: dict):
        task = self.get_by_id(task_id)

        if task is None : 
            return None 
        
        task["title"] = task_data["title"]
        task["description"] = task_data["description"]
        task["status"] = task_data["status"]
        task["project_id"] = task_data["project_id"]

        return task

    def patch(self, task_id: int, task_data: dict):
        task = self.get_by_id(task_id)

        if task is None : 
            return None 
        
        task.update(task_data)

        return task

    def delete(self, task_id):
        task = self.get_by_id(task_id)

        if task is None:
            return False
        
        tasks.remove(task)
        return True
    

