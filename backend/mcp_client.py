
import asyncio
import sys
from pathlib import Path
from langchain.mcp import MCPAdapter

async def connect_mcp():

    project_root = Path(__file__).resolve().parent.parent

    config = {
        "mcpServers": {
            "finance": {
                "command": sys.executable,
                "args": ["-m", "backend.mcp_server"],
                "cwd": str(project_root)
            }
        }
    }

    async with MCPAdapter(config) as adapter:
        tools = await adapter.list_tools()

        for tool in tools:
            print(tool.name)

asyncio.run(connect_mcp())
