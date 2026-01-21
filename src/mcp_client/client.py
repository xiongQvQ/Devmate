"""MCP Client implementation for connecting to MCP servers."""

import asyncio
import sys
from typing import Optional, Dict, Any, List
from contextlib import asynccontextmanager

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


class MCPClient:
    """Client for connecting to MCP servers."""
    
    def __init__(self, server_script_path: str):
        """
        Initialize MCP client.
        
        Args:
            server_script_path: Path to the MCP server script
        """
        self.server_script_path = server_script_path
        self.session: Optional[ClientSession] = None
        self._read = None
        self._write = None
    
    @asynccontextmanager
    async def connect(self):
        """Connect to MCP server."""
        server_params = StdioServerParameters(
            command=sys.executable,
            args=["-m", self.server_script_path],
            env=None,
        )
        
        async with stdio_client(server_params) as (read, write):
            async with ClientSession(read, write) as session:
                await session.initialize()
                self.session = session
                yield session
    
    async def list_tools(self) -> List[Dict[str, Any]]:
        """List available tools from the server."""
        if not self.session:
            raise RuntimeError("Client not connected. Use 'async with client.connect()' first.")
        
        response = await self.session.list_tools()
        return [tool.model_dump() for tool in response.tools]
    
    async def call_tool(self, tool_name: str, arguments: Dict[str, Any]) -> str:
        """
        Call a tool on the MCP server.
        
        Args:
            tool_name: Name of the tool to call
            arguments: Arguments to pass to the tool
        
        Returns:
            Tool response as string
        """
        if not self.session:
            raise RuntimeError("Client not connected. Use 'async with client.connect()' first.")
        
        result = await self.session.call_tool(tool_name, arguments)
        
        # Extract text content from result
        if result.content:
            return "\n".join(
                item.text for item in result.content 
                if hasattr(item, "text")
            )
        return ""


async def test_client():
    """Test MCP client connection and tool calling."""
    print("Testing MCP Client...")
    
    client = MCPClient("src.mcp_server.server")
    
    async with client.connect():
        print("✓ Connected to MCP server")
        
        # List tools
        tools = await client.list_tools()
        print(f"\n✓ Available tools: {len(tools)}")
        for tool in tools:
            print(f"  - {tool['name']}: {tool['description']}")
        
        # Test search_web tool
        print("\n✓ Testing search_web tool...")
        query = "Python async programming"
        result = await client.call_tool(
            "search_web",
            {"query": query, "max_results": 3}
        )
        
        print(f"\nSearch results:\n{result[:500]}...")


if __name__ == "__main__":
    """Run client test."""
    asyncio.run(test_client())
