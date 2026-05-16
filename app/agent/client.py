from mcp import MultiServerMCPClient


class MCPClient:
    def __init__(self):
        self.client = MultiServerMCPClient({
            "local_mcp": {
                "transport": "stdio",
                "command": ["python", "run_mcp.py"]
            }
        })

    async def connect(self):
        await self.client.connect()

    async def get_tools(self):
        return await self.client.get_tools()

    async def call_tool(self, server: str, tool: str, args: dict):
        return await self.client.call_tool(server, tool, args)
