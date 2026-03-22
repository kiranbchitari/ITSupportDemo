from fastmcp import FastMCP

# Create MCP server
mcp = FastMCP("IT Support MCP Server")

# Mock database
tickets = {
    "IT-1001": "Open",
    "IT-1002": "In Progress",
    "IT-1003": "Resolved"
}

# Define MCP tool
@mcp.tool()
def get_ticket_status(ticket_id: str) -> str:
    """
    Get the status of an IT support ticket.
    """
    return tickets.get(ticket_id, "Ticket not found")

# Run server
if __name__ == "__main__":
    mcp.run()
