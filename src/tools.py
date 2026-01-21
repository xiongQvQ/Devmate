"""LangChain tools for DevMate agent."""

import asyncio
from typing import Optional, Type
from pydantic import BaseModel, Field
from langchain_core.tools import BaseTool
from langchain_core.callbacks import CallbackManagerForToolRun

from .mcp_client.client import MCPClient
from .rag.retriever import search_knowledge_base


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


class SearchKnowledgeBaseInput(BaseModel):
    """Input schema for search_knowledge_base tool."""
    query: str = Field(description="The search query")
    k: int = Field(
        default=5,
        description="Number of relevant documents to return"
    )


class SearchKnowledgeBaseTool(BaseTool):
    """LangChain tool for searching local knowledge base using RAG."""
    
    name: str = "search_knowledge_base"
    description: str = (
        "Search the local knowledge base for internal documentation, guidelines, "
        "project templates, and coding standards. Use this when you need information "
        "about internal best practices, project structure, or coding conventions. "
        "Input should be a search query string."
    )
    args_schema: Type[BaseModel] = SearchKnowledgeBaseInput
    
    def _run(
        self,
        query: str,
        k: int = 5,
        run_manager: Optional[CallbackManagerForToolRun] = None,
    ) -> str:
        """
        Execute knowledge base search.
        
        Args:
            query: Search query
            k: Number of results to return
            run_manager: Callback manager
        
        Returns:
            Search results as formatted string
        """
        try:
            result = search_knowledge_base(query, k=k)
            return result
        except Exception as e:
            return f"Knowledge base search failed: {str(e)}"


def get_tools():
    """Get all available tools for the agent."""
    return [
        SearchWebTool(),
        SearchKnowledgeBaseTool(),
    ]


if __name__ == "__main__":
    """Test tools."""
    print("Testing DevMate Tools...")
    
    # Test SearchWebTool
    print("\n" + "=" * 60)
    print("Testing SearchWebTool")
    print("=" * 60)
    web_tool = SearchWebTool()
    print(f"✓ Tool: {web_tool.name}")
    print(f"  Description: {web_tool.description[:60]}...")
    
    # Test SearchKnowledgeBaseTool
    print("\n" + "=" * 60)
    print("Testing SearchKnowledgeBaseTool")
    print("=" * 60)
    kb_tool = SearchKnowledgeBaseTool()
    print(f"✓ Tool: {kb_tool.name}")
    print(f"  Description: {kb_tool.description[:60]}...")
    
    # Test knowledge base search
    query = "FastAPI best practices"
    print(f"\nSearching knowledge base for: '{query}'")
    result = kb_tool._run(query, k=2)
    print(f"\nResults:\n{result[:400]}...")
    
    # List all tools
    print("\n" + "=" * 60)
    print("All Available Tools")
    print("=" * 60)
    tools = get_tools()
    for i, tool in enumerate(tools, 1):
        print(f"{i}. {tool.name}: {tool.description[:60]}...")
