
import asyncio
import os

from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()


async def main():

    # Configure multiple MCP servers
    client = MultiServerMCPClient(
        {
            "math": {
                "command": "python",
                "args": ["mathserver.py"],
                "transport": "stdio",
            },

            "weather": {
                "url": "http://127.0.0.1:8000/mcp",
                "transport": "streamable-http",
            }
        }
    )

    # Get tools from both MCP servers
    tools = await client.get_tools()

    print("Available tools:")
    for tool in tools:
        print(tool.name)

    # Initialize Groq LLM
    model = ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=0
    )

    # Create LangGraph agent
    agent = create_react_agent(
        model=model,
        tools=tools
    )

    # Ask question
    math_response = await agent.ainvoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": "What's (3+5) x 12?"
                }
            ]
        }
    )

    print(math_response["messages"][-1].content)


if __name__ == "__main__":
    asyncio.run(main())
