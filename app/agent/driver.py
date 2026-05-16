import asyncio
from app.agent.runner import AgentRunner

async def main():
    runner = AgentRunner()

    response = await runner.chat(
        "Create a task called Fix login bug in project 1"
    )

    print(response)

asyncio.run(main())
