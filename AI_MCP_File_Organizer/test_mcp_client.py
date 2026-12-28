
import asyncio
from pathlib import Path
from langchain.mcp import MCPAdapter

MCP_SERVER_PATH = Path(__file__).parent / "mcp_server.py"


async def main():
    async with MCPAdapter(MCP_SERVER_PATH) as adapter:
        tools = await adapter.list_tools()

        for tool in tools:
            if tool.name == "preview_organization":
                result = await tool.ainvoke({})
                print("\nPREVIEW TOOL RESULT:")
                print(result)

asyncio.run(main())
