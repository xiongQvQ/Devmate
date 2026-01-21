"""LangChain tools for DevMate agent."""

import asyncio
from typing import Optional, Type
from pydantic import BaseModel, Field
from langchain_core.tools import BaseTool
from langchain_core.callbacks import CallbackManagerForToolRun

from .mcp_client.client import MCPClient


class SearchWebInput(BaseModel):
    """Input schema for search_web tool."""
    query: str = Field(description="The search query")
    max_results: int = Field(
        default=5,
        description="Maximum number of results to return"
    )


class SearchWebTool(BaseTool):
    """LangChain tool for web search using MCP."""
    
    name: str = "search_web"
    description: str = (
        "Search the web for current information, documentation, or answers. "
        "Use this when you need up-to-date information that may not be in your training data. "
        "Input should be a search query string."
    )
    args_schema: Type[BaseModel] = SearchWebInput
    
    def _run(
        self,
        query: str,
        max_results: int = 5,
        run_manager: Optional[CallbackManagerForToolRun] = None,
    ) -> str:
        """
        Execute web search synchronously.
        
        Args:
            query: Search query
            max_results: Maximum number of results
            run_manager: Callback manager
        
        Returns:
            Search results as formatted string
        """
        # Handle async execution in sync context
        try:
            loop = asyncio.get_running_loop()
        except RuntimeError:
            # No event loop running, safe to use asyncio.run()
            return asyncio.run(self._async_search(query, max_results))
        else:
            # Event loop is running, create a task
            import concurrent.futures
            with concurrent.futures.ThreadPoolExecutor() as pool:
                future = pool.submit(
                    asyncio.run,
                    self._async_search(query, max_results)
                )
                return future.result()
    
    async def _async_search(self, query: str, max_results: int) -> str:
        """
        Execute web search asynchronously via MCP.
        
        Args:
            query: Search query
            max_results: Maximum number of results
        
        Returns:
            Search results as formatted string
        """
        client = MCPClient("src.mcp_server.server")
        
        try:
            async with client.connect():
                result = await client.call_tool(
                    "search_web",
                    {"query": query, "max_results": max_results}
                )
                return result
        except Exception as e:
            return f"Search failed: {str(e)}"


def get_tools():
    """Get all available tools for the agent."""
    return [SearchWebTool()]


if __name__ == "__main__":
    """Test SearchWebTool."""
    print("Testing SearchWebTool...")
    
    tool = SearchWebTool()
    print(f"✓ Tool created: {tool.name}")
    print(f"  Description: {tool.description}")
    
    # Test search
    query = "LangChain agent tools"
    print(f"\nSearching for: {query}")
    
    result = tool._run(query, max_results=3)
    print(f"\n✓ Search completed")
    print(f"\nResults:\n{result[:500]}...")
