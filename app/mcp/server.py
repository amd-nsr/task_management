from fastmcp import FastMCP


mcp = FastMCP("Tasks Management")

# Tools Registeration
from app.mcp.tools.task_tools import *
from app.mcp.tools.project_tools import *
from app.mcp.tools.auth_tools import *
