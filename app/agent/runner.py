import asyncio

from app.agent.client import MCPClient
from app.agent.agent import MCPAgent
from app.agent.config import SYSTEM_PROMPT


class AgentRunner:
    def __init__(self):
        self.mcp = MCPClient()
        self.agent = None

    async def initialize(self):
        await self.mcp.connect()

        tools = await self.mcp.get_tools()

        self.agent = MCPAgent(
            tools=tools,
            system_prompt=SYSTEM_PROMPT
        )

    async def chat(self, message: str):
        if not self.agent:
            await self.initialize()

        return await self.agent.run(message)
