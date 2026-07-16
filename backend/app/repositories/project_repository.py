#in memory for now
projects = [] #List[dict]
next_project_id = 1

class ProjectRepository: 
    def get_all(self):
        return projects 
    
    def get_by_id(self, project_id: int):
        for project in projects:
            if project_id == project["id"]:
                return project
        return None 
    
    def create(self, project_data : dict):
        global next_project_id
        
        project = {
            "id" : next_project_id, 
            **project_data
        }

        projects.append(project)

        next_project_id += 1 

        return project
    
    def update(self, project_id : int, project_data : dict):
        project = self.get_by_id(project_id)

        if not project: 
            return None

        project["name"] = project_data["name"]
        project["description"] = project_data["description"] 

        return project
    
    def patch(self, project_id : int, project_data : dict):
        project = self.get_by_id(project_id)

        if project is None:
            return None 

        project.update(project_data)

        return project         
    
    def delete(self, project_id: int):
        project = self.get_by_id(project_id)

        if project is None:
            return False 
        
        projects.remove(project)
        
        return True 