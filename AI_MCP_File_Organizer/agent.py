
import asyncio
from pathlib import Path

from langchain.agents import create_agent
from langchain.mcp import MCPAdapter
from langchain_ollama import ChatOllama


BASE_DIR = Path(__file__).parent
MCP_SERVER_PATH = BASE_DIR / "mcp_server.py"

llm = ChatOllama(
    model="qwen2.5:3b",
    temperature=0
)


async def main():
    async with MCPAdapter(MCP_SERVER_PATH) as adapter:

        tools = await adapter.list_tools()

        print("\nMCP Tools Connected:")
        for tool in tools:
            print(f"- {tool.name}")

        # Store MCP tools by name for direct invocation
        tool_map = {tool.name: tool for tool in tools}

        agent = create_agent(
            model=llm,
            tools=tools,
            system_prompt="""
You are an AI File Organizer Agent.

Rules:
1. Use MCP tools for file-related questions.
2. Never invent filenames or file information.
3. Only report information returned by MCP tools.
4. Never claim files have been moved unless the tool confirms it.
5. For organization requests, preview the organization first.
6. Do not execute organization unless the user confirms.
"""
        )

        print("\nAI MCP File Organizer Started!")
        print("Type 'exit' to stop.\n")

        while True:
            user_input = input("You: ").strip()

            if user_input.lower() == "exit":
                print("Goodbye!")
                break

            # Handle organization requests directly
            if "organiz" in user_input.lower():

                preview_tool = tool_map.get("preview_organization")
                organize_tool = tool_map.get("organize_files")

                if not preview_tool or not organize_tool:
                    print("\nAI: Organization tools are not connected.\n")
                    continue

                print("\nGenerating organization preview...\n")

                preview_result = await preview_tool.ainvoke({})

                print("PREVIEW:")
                print(preview_result)

                confirmation = input(
                    "\nDo you want to move these files? (yes/no): "
                ).strip().lower()

                if confirmation in ["yes", "y"]:
                    print("\nMoving files...\n")

                    result = await organize_tool.ainvoke(
                        {"confirm": True}
                    )

                    print("ORGANIZATION RESULT:")
                    print(result)

                else:
                    print("\nOrganization cancelled. No files moved.")

                print()
                continue

            # Normal AI conversation
            response = await agent.ainvoke(
                {
                    "messages": [
                        {
                            "role": "user",
                            "content": user_input
                        }
                    ]
                }
            )

            print(
                "\nAI:",
                response["messages"][-1].content,
                "\n"
            )


if __name__ == "__main__":
    asyncio.run(main())
