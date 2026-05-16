from app.mcp.server import mcp
from app.mcp.container import get_container
from app.mcp.schemas import success_response, error_response
from app.mcp.deps import get_current_user_id


@mcp.tool()
async def create_project(name: str, token: str):
    try:
        user_id = get_current_user_id(token)

        async with get_container() as c:
            project = await c["project_service"].create_project(
                name=name,
                owner_id=user_id
            )

            return success_response({
                "id": project.id,
                "name": project.name
            })

    except Exception as e:
        return error_response(str(e))
