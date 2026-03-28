import asyncio

from mcp.server.fastmcp import FastMCP
from tools.leave_tools import registerable_tools as leave_tools
from tools.employee_tools import registerable_tools as employee_tools
from utils.logger import get_logger

from db.database import init_db

from utils.config import (
    MCP_SERVER_PORT
)

logger = get_logger("mcp_server")

mcp = FastMCP("prodevans-hr-mcp", 
              port=MCP_SERVER_PORT)

# Register all the tools
def _register(tools_fn):
    for tool in tools_fn():
        mcp.tool()(tool)
        logger.info(f"[MCP] Tools Registered: {tool.__name__}")

# all_tools = employee_tools

# _register(all_tools)

all_tools = [employee_tools, leave_tools]

for tools in all_tools:
    _register(tools)

async def run_server():
    """
    Initialize DB and run MCP server in the SAME event loop.
    ONE thread
    ONE event loop
    DB + MCP share everything safely
    """
    await init_db()
    logger.info("[MCP] Database initialized")
    await mcp.run_sse_async()  

if __name__ == "__main__":
    logger.info("[MCP] Starting server on port {MCP_SERVER_PORT}...")
    asyncio.run(run_server())


'''
async def run_server():
    """Initialize DB and run MCP server in the SAME event loop."""
    await init_db()
    logger.info("[MCP] Database initialized")
    await mcp.run_sse_async()  # fixed


if __name__ == "__main__":
    logger.info("[MCP] Starting server on port 8001")
    asyncio.run()

    

# Before the fix, we had:
mcp = FastMCP("prodevans-hr-mcp", port=8001)

all_tools = leave_tools()  # ← also fix this, remove extra ()

for tool in all_tools:     # ← and this
    mcp.tool()(tool)

if __name__ == "__main__":
    mcp.run(transport="sse")



## Just changed
# def _register(tools_fn):
#     for tool in tools_fn():
#         mcp.tool()(tool)
#         logger.info(f"[MCP] Registered: {tool.__name__}")

# _register(employee_tools)
'''