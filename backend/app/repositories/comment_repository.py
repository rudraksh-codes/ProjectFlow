comments = []
next_comment_id = 1


class CommentRepository:

    def get_all(self):
        return comments

    def get_by_id(self, comment_id: int):
        for comment in comments:
            if comment["id"] == comment_id:
                return comment
        return None

    def create(self, comment_data: dict):
        global next_comment_id

        comment = {
            "id": next_comment_id,
            **comment_data
        }

        comments.append(comment)

        next_comment_id += 1

        return comment

    def update(self, comment_id: int, comment_data: dict):
        comment = self.get_by_id(comment_id)

        if comment is None:
            return None

        comment["content"] = comment_data["content"]
        comment["task_id"] = comment_data["task_id"]
        comment["user_id"] = comment_data["user_id"]

        return comment

    def patch(self, comment_id: int, comment_data: dict):
        comment = self.get_by_id(comment_id)

        if comment is None:
            return None

        comment.update(comment_data)

        return comment

    def delete(self, comment_id: int):
        comment = self.get_by_id(comment_id)

        if comment is None:
            return False

        comments.remove(comment)

        return True