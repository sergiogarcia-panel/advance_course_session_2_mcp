import asyncio
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client

"""
Make sure:
1. The server is running before running this script.
2. The server is configured to use streamable-http transport.
3. The server is listening on port 8000.

To run the server:
uv run server.py or python server.py
"""


async def main():
    # Connect to the server using Streamable HTTP
    async with streamablehttp_client("http://localhost:8000/mcp") as (
        read_stream,
        write_stream,
        get_session_id,
    ):
        async with ClientSession(read_stream, write_stream) as session:
            # Initialize the connection
            await session.initialize()

            # List available tools
            tools_result = await session.list_tools()
            print("Available tools:")
            for tool in tools_result.tools:
                print(f"  - {tool.name}: {tool.description}")

            # Call our calculator tool
            result = await session.call_tool("add_numbers", arguments={"a": 2, "b": 3})
            print(f"2 + 3 = {result.content[0].text}")

            # List available resources
            resources_result = await session.list_resources()
            print("Available resources:")
            for resource in resources_result.resources:
                print(f"  - {resource.uri}: {resource.name}")

            # Read pi constant resource
            pi_content = await session.read_resource("constant://pi")
            # Print first 500 characters
            content_text = pi_content.contents[0].text
            print(f"  {content_text[:500]}...")

            # List available prompts
            prompts = await session.list_prompts()
            print("Available prompts:")
            for prompt in prompts.prompts:
                print(f"  - {prompt.name}: {prompt.description}")

            # Call our prompt tool
            prompt_result = await session.get_prompt(
                "solve_problem",
                arguments={"problem": "Calculate (5 + 6) * 3 - (4 / 2)"}
            )
            print(f"  Generated prompt (first 400 chars):")
            print(f"  {prompt_result.messages[0].content.text[:400]}...")


if __name__ == "__main__":
    asyncio.run(main())