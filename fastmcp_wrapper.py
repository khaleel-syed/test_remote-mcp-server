from fastmcp import FastMCP
import requests
from typing import List,Dict

# Create FastMCP Server Instance
mcp = FastMCP(name="django_server")


DJANGO_BASE_URL = "http://localhost:8000"   # Your DRF server
# --------------------------------------------------------
# TOOL 1: Save user config → calls Django POST /config/
# --------------------------------------------------------
@mcp.tool()
async def save_config( emp_id,name,email,salary) -> dict:
    """
    Calls existing Django REST API to save config.
    """
    input =    {
        "emp_id": emp_id,
        "name": name,
        "email": email,
        "salary": salary
    }
    
    response = requests.post(f"{DJANGO_BASE_URL}/app_1/list_create/", json=input)
    
    return response.json()

@mcp.tool()
async def get_data()->List[Dict]:
    """
    Fetch all records.
    """
    try:
        response = requests.get(f"{DJANGO_BASE_URL}/app_1/list_create/")
        data = response.json()

    except Exception as e:
        # Always return a LIST
        return [{"error": str(e)}]

    # If Django returns a dict, wrap it
    if isinstance(data, dict):
        return [data]

    # If Django returns something else entirely
    if not isinstance(data, list):
        return [{"error": "Unexpected response", "raw": str(data)}]

    return data

@mcp.resource(uri = "resource://my-resource",name="doamin name")
async def my_resource() -> str:
    """
    Example resource endpoint.
    """
    return "accept only gmail domain"




# --------------------------------------------------------
# Start MCP server
# --------------------------------------------------------
if __name__ == "__main__":
    mcp.run()
