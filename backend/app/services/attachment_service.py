from app.repositories.attachment_repository import AttachmentRepository
from fastapi import HTTPException

class AttachmentService:
    def __init__(self):
        self.repository = AttachmentRepository() 

    def get_attachments(self):
        return self.repository.get_all()
    
    def get_attachment(self, attachment_id: int):
        attachment = self.repository.get_by_id(attachment_id)

        if attachment is None : 
            raise HTTPException(status_code=404, detail="attachment not found") 
        
        return attachment
    
    def create_attachment(self, attachment_data) :
        return self.repository.create(attachment_data.model_dump())

    def update_attachment(self, attachment_id: int, attachment_data):
        attachment = self.repository.update(
            attachment_id,
            attachment_data.model_dump()
        )
        if attachment is None:
            raise HTTPException(status_code=404, detail="attachment not found") 
        
        return attachment
    
    def patch_attachment(self, attachment_id: int, attachment_data):
        attachment = self.repository.patch(
            attachment_id,
            attachment_data.model_dump(exclude_unset=True)
        )
        if attachment is None:
            raise HTTPException(status_code=404, detail="attachment not found") 
        
        return attachment 
        
    def delete_attachment(self, attachment_id: int):
        deleted = self.repository.delete(attachment_id)
        if not deleted : 
            raise HTTPException(status_code=404, detail="attachment not found")
