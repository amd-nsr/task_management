from app.models.membership import Membership

class MembershipService:

    def __init__(self, membership_repo):
        self.membership_repo = membership_repo

    async def add_member(self, user_id, project_id):

        membership = Membership(
            user_id=user_id,
            project_id=project_id,
            role="member"
        )

        return await self.membership_repo.add_member(membership)

    async def is_member(self, user_id, project_id):
        return await self.membership_repo.is_member(user_id, project_id)
