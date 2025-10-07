import asyncio
import json

from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client
from dotenv import load_dotenv
from openai import AsyncOpenAI

# Load environment variables
load_dotenv()

# Global variables to store session state
openai_client = AsyncOpenAI()
model = "gpt-5"


async def get_mcp_tools(session):
    """Get available tools from the MCP server in OpenAI format.

    Returns:
        A list of tools in OpenAI format.
    """
    tools_result = await session.list_tools()
    return [
        {
            "type": "function",
            "function": {
                "name": tool.name,
                "description": tool.description,
                "parameters": tool.inputSchema,
            },
        }
        for tool in tools_result.tools
    ]


async def process_query(openai_client, session, query):
    """Process a query using OpenAI and available MCP tools.

    Args:
        query: The user query.

    Returns:
        The response from OpenAI.
    """
    # Get available tools
    tools = await get_mcp_tools(session)

    # Initial OpenAI API call
    response = await openai_client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": query}],
        tools=tools,
        tool_choice="auto",
    )

    # Get response
    response_message = response.choices[0].message

    # Initialize conversation with user query and assistant response
    messages = [
        {"role": "user", "content": query},
        response_message,
    ]

    # Handle tool calls if present
    if response_message.tool_calls:
        # Process each tool call
        for tool_call in response_message.tool_calls:
            # Execute tool call
            result = await session.call_tool(
                tool_call.function.name,
                arguments=json.loads(tool_call.function.arguments),
            )

            # Add tool response to conversation
            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": result.content[0].text,
                }
            )

        # Get final response from OpenAI with tool results
        final_response = await openai_client.chat.completions.create(
            model=model,
            messages=messages,
            tools=tools,
            tool_choice="none",  # Don't allow more tool calls
        )

        messages.append(final_response.choices[0].message)

        return messages, final_response.choices[0].message.content

    # No tool calls, just return the direct response
    return messages, response_message.content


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

            # Example: Ask about company vacation policy
            query = "How much is 125365889/35668?"
            print(f"\nQuery: {query}")

            conversation, answer = await process_query(openai_client, session, query)
            for msg in conversation:
                print(msg)

            print(f"\nAnswer: {answer}")


if __name__ == "__main__":
    asyncio.run(main())
