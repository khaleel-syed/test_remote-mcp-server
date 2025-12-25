import random
from fastmcp import FastMCP
import json


# Create FastMCP Server Instance
mcp = FastMCP(name="Simple Calculator Server")

@mcp.tool
def roll_die(n_dice : int=1)->list[int]:
    """Roll n_dice 6-sided dice and return the results.
    """
    return [random.randint(1,6) for _ in range(n_dice)]

@mcp.tool
def add_numbers(a:float, b:float)->float:
    """Add two numbers together"""
    return a+b

@mcp.resource("info://server")
def server_info()->str:

    """Get the information about this server
    """
    info = {
        "name" : "Simple Calculator Server",
        "version" : "1.0.0",
        "description" : "A basic MCP server with math tools",
        "tools" : ['add_numbers','roll_die'],
        "author" : "khaleel"

    }

    return json.dumps(obj=info,indent=2)

# Start server
if __name__ == "__main__":
    mcp.run(transport="http",host="0.0.0.0",port=8002)