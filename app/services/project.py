from app.models.project import Project
from app.models.membership import Membership

class ProjectService:

    def __init__(self, project_repo, membership_repo, db):
        self.project_repo = project_repo
        self.membership_repo = membership_repo
        self.db = db

    async def create_project(self, name, description, user_id):

        project = Project(
            name=name,
            description=description,
            owner_id=user_id
        )

        project = await self.project_repo.create(project)

        membership = Membership(
            user_id=user_id,
            project_id=project.id,
            role="admin"
        )

        await self.membership_repo.add_member(membership)

        return project
