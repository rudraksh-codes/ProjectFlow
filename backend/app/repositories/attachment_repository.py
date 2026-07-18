attachments = []
next_attachment_id = 1


class AttachmentRepository:

    def get_all(self):
        return attachments

    def get_by_id(self, attachment_id: int):
        for attachment in attachments:
            if attachment["id"] == attachment_id:
                return attachment
        return None

    def create(self, attachment_data: dict):
        global next_attachment_id

        attachment = {
            "id": next_attachment_id,
            **attachment_data
        }

        attachments.append(attachment)

        next_attachment_id += 1

        return attachment

    def update(self, attachment_id: int, attachment_data: dict):
        attachment = self.get_by_id(attachment_id)

        if attachment is None:
            return None

        attachment["filename"] = attachment_data["filename"]
        attachment["task_id"] = attachment_data["task_id"]

        return attachment

    def patch(self, attachment_id: int, attachment_data: dict):
        attachment = self.get_by_id(attachment_id)

        if attachment is None:
            return None

        attachment.update(attachment_data)

        return attachment

    def delete(self, attachment_id: int):
        attachment = self.get_by_id(attachment_id)

        if attachment is None:
            return False

        attachments.remove(attachment)

        return True