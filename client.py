from fastmcp import Client
from fastmcp.exceptions import ToolError

client = Client("http://127.0.0.1:8000/sse")


async def call_tool(tool_name, a=None, b=None):

    arguments = {}

    if a is not None:
        arguments["a"] = a

    if b is not None:
        arguments["b"] = b

    async with client:

        try:

            result = await client.call_tool(
                tool_name,
                arguments
            )
            print(result)
            return result.data

        except ToolError as e:

            return f"Tool Error: {e}"