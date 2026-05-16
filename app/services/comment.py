from app.models.comment import Comment

class CommentService:

    def __init__(self, comment_repo, membership_repo):
        self.comment_repo = comment_repo
        self.membership_repo = membership_repo

    async def add_comment(self, content, task_id, user_id):

        comment = Comment(
            content=content,
            task_id=task_id,
            user_id=user_id
        )

        return await self.comment_repo.create(comment)
