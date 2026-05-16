from app.mcp.server import mcp
from app.mcp.container import get_container
from app.mcp.schemas import success_response, error_response


@mcp.tool()
async def login(email: str, password: str):
    try:
        async with get_container() as c:
            token = await c["auth_service"].login(email, password)

            return success_response({
                "access_token": token
            })

    except Exception as e:
        return error_response(str(e))
