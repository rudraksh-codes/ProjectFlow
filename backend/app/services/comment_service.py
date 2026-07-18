from fastapi import HTTPException

from app.repositories.comment_repository import CommentRepository


class CommentService:

    def __init__(self):
        self.repository = CommentRepository()

    def get_comments(self):
        return self.repository.get_all()

    def get_comment(self, comment_id: int):
        comment = self.repository.get_by_id(comment_id)

        if comment is None:
            raise HTTPException(
                status_code=404,
                detail="Comment not found"
            )

        return comment

    def create_comment(self, comment):
        return self.repository.create(
            comment.model_dump()
        )

    def update_comment(self, comment_id: int, comment):
        updated = self.repository.update(
            comment_id,
            comment.model_dump()
        )

        if updated is None:
            raise HTTPException(
                status_code=404,
                detail="Comment not found"
            )

        return updated

    def patch_comment(self, comment_id: int, comment):
        updated = self.repository.patch(
            comment_id,
            comment.model_dump(exclude_unset=True)
        )

        if updated is None:
            raise HTTPException(
                status_code=404,
                detail="Comment not found"
            )

        return updated

    def delete_comment(self, comment_id: int):
        deleted = self.repository.delete(comment_id)

        if not deleted:
            raise HTTPException(
                status_code=404,
                detail="Comment not found"
            )