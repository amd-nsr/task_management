import anyio
from langchain.tools import Tool


def build_tool_wrapper(client, server_name, tool_meta, token=None):
    tool_name = tool_meta["name"]

    async def _arun(**kwargs):
        if token:
            kwargs["token"] = token

        result = await client.call_tool(server_name, tool_name, kwargs)
        return result.get("data", result)

    def _run(input_data):
        return anyio.run(_arun, **input_data)

    return Tool(
        name=tool_name,
        func=_run,
        description=tool_meta.get("description", f"MCP tool: {tool_name}")
    )


async def load_mcp_tools(client, server_name):
    tools_meta = await client.list_tools(server_name)

    tools = [
        build_tool_wrapper(client, server_name, t)
        for t in tools_meta
    ]

    return tools
