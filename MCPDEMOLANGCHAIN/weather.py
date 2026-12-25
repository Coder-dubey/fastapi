from mcp.server.fastmcp import *

mcp = FastMCP("Weather")

@mcp.tool()
async def get_weather(location:str)->str:
    return "Its always raining in california"

if(__name__=="__main__"):
    mcp.run(transport="streamable-http")