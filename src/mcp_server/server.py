"""MCP Server implementation with Tavily search tool."""

import asyncio
import os
from typing import Any
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Tool, TextContent

from .tavily_client import TavilySearchClient


# Initialize Tavily client
tavily_client = TavilySearchClient()

# Create MCP server
app = Server("devmate-search-server")


@app.list_tools()
async def list_tools() -> list[Tool]:
    """List available tools."""
    return [
        Tool(
            name="search_web",
            description=(
                "Search the web for information using Tavily API. "
                "Use this when you need current information, documentation, "
                "or answers to questions that require web search."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "The search query",
                    },
                    "max_results": {
                        "type": "integer",
                        "description": "Maximum number of results to return (default: 5)",
                        "default": 5,
                    },
                },
                "required": ["query"],
            },
        )
    ]


@app.call_tool()
async def call_tool(name: str, arguments: Any) -> list[TextContent]:
    """Handle tool calls."""
    if name != "search_web":
        raise ValueError(f"Unknown tool: {name}")
    
    query = arguments.get("query")
    if not query:
        raise ValueError("Missing required argument: query")
    
    max_results = arguments.get("max_results", 5)
    
    try:
        # Perform search
        results = tavily_client.search(query, max_results=max_results)
        
        # Format response
        response_text = f"Search results for: {query}\n\n"
        
        if results.get("answer"):
            response_text += f"Summary: {results['answer']}\n\n"
        
        response_text += "Sources:\n"
        for i, result in enumerate(results.get("results", []), 1):
            response_text += f"{i}. {result.get('title', 'No title')}\n"
            response_text += f"   URL: {result.get('url', 'No URL')}\n"
            response_text += f"   {result.get('content', 'No content')[:200]}...\n\n"
        
        return [TextContent(type="text", text=response_text)]
    
    except Exception as e:
        error_msg = f"Search failed: {str(e)}"
        return [TextContent(type="text", text=error_msg)]


async def main():
    """Run the MCP server."""
    async with stdio_server() as (read_stream, write_stream):
        await app.run(
            read_stream,
            write_stream,
            app.create_initialization_options()
        )


if __name__ == "__main__":
    """Start MCP server."""
    print("Starting DevMate MCP Search Server...")
    print("Server is running on stdio")
    asyncio.run(main())
