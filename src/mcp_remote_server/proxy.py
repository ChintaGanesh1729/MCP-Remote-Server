from fastmcp import FastMCP, Client
from fastmcp.server import create_proxy

# Create a proxy to your remote FastMCP Cloud server
# FastMCP Cloud uses Streamable HTTP (default), so just use the /mcp URL
mcp = create_proxy(
    Client("https://expense-tracker-new-remote-mcp.fastmcp.app/mcp",auth="oauth"),
    name="Expense Tracker Remote MCP"
)

if __name__ == "__main__":
    # This runs via STDIO, which Claude Desktop can connect to
    mcp.run()