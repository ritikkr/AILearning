from mcp.server.mcpserver import MCPServer

mcp = MCPServer("mcp-documentation-server")

@mcp.tool()
def get_documentation() -> dict:
    """
    Get the documentation for the MCP server.
    """
    return {
        "title": "MCP Documentation",
        "description": "This is the documentation for the MCP server.",
        "source": "mcp-documentation-server"
    }

if __name__ == "__main__":
    mcp.run("stdio")