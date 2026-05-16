from langchain.agents import create_react_agent, AgentExecutor
from langchain_openai import ChatOpenAI


class MCPAgent:
    def __init__(self, tools, system_prompt: str):
        self.llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
        self.tools = tools
        self.system_prompt = system_prompt

        self.agent = create_react_agent(
            llm=self.llm,
            tools=self.tools,
            prompt=self.system_prompt
        )

        self.executor = AgentExecutor(
            agent=self.agent,
            tools=self.tools,
            verbose=True
        )

    async def run(self, query: str):
        return await self.executor.ainvoke({
            "input": query
        })
