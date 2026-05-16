from app.mcp.deps import get_current_user_id
from app.mcp.container import get_container
from app.mcp.server import mcp
from app.mcp.schemas import success_response, error_response


@mcp.tool()
async def create_task(title: str, project_id: int, token):

    try:
        user_id = get_current_user_id(token)
        
        async with get_container() as c:
            task_service = c.get("task_service")
            task = await task_service.create_task(
                title,
                project_id,
                user_id
            )
        return success_response({
            "id": task.id,
            "title": task.title
        })
    except Exception as e:
        return error_response(str(e))
