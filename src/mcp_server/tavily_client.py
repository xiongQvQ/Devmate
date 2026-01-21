"""Tavily API client wrapper for web search."""

from typing import Optional, Dict, Any
from tavily import TavilyClient


class TavilySearchClient:
    """Wrapper for Tavily API client with error handling."""
    
    def __init__(self, api_key: Optional[str] = None):
        """
        Initialize Tavily client.
        
        Args:
            api_key: Tavily API key (uses settings.tavily_api_key if not provided)
        """
        if api_key is None:
            # Import here to avoid circular imports
            from ..config import settings
            api_key = settings.tavily_api_key
        
        if not api_key or api_key == "your-tavily-api-key-here":
            raise ValueError(
                "Tavily API key not configured. "
                "Set TAVILY_API_KEY in your .env file."
            )
        
        self.api_key = api_key
        self.client = TavilyClient(api_key=self.api_key)
    
    def search(
        self,
        query: str,
        max_results: int = 5,
        search_depth: str = "basic",
        include_answer: bool = True,
    ) -> Dict[str, Any]:
        """
        Perform web search using Tavily API.
        
        Args:
            query: Search query string
            max_results: Maximum number of results to return (default: 5)
            search_depth: Search depth - "basic" or "advanced" (default: "basic")
            include_answer: Whether to include AI-generated answer (default: True)
        
        Returns:
            Dictionary containing search results
        
        Raises:
            Exception: If search fails
        """
        try:
            response = self.client.search(
                query=query,
                max_results=max_results,
                search_depth=search_depth,
                include_answer=include_answer,
            )
            return response
        except Exception as e:
            raise Exception(f"Tavily search failed: {str(e)}")
    
    def get_search_context(
        self,
        query: str,
        max_results: int = 5,
    ) -> str:
        """
        Get search context as a formatted string.
        
        Args:
            query: Search query string
            max_results: Maximum number of results
        
        Returns:
            Formatted search results as string
        """
        try:
            response = self.search(query, max_results=max_results)
            
            # Format results
            context = f"Search results for: {query}\n\n"
            
            if response.get("answer"):
                context += f"Summary: {response['answer']}\n\n"
            
            context += "Sources:\n"
            for i, result in enumerate(response.get("results", []), 1):
                context += f"{i}. {result.get('title', 'No title')}\n"
                context += f"   URL: {result.get('url', 'No URL')}\n"
                context += f"   {result.get('content', 'No content')}\n\n"
            
            return context
        except Exception as e:
            return f"Search failed: {str(e)}"


if __name__ == "__main__":
    """Test Tavily client."""
    print("Testing Tavily Search Client...")
    
    try:
        client = TavilySearchClient()
        print("✓ Tavily client initialized")
        
        # Test search
        query = "Python programming best practices"
        print(f"\nSearching for: {query}")
        
        results = client.search(query, max_results=3)
        print(f"✓ Search successful, found {len(results.get('results', []))} results")
        
        if results.get("answer"):
            print(f"\nAnswer: {results['answer'][:200]}...")
        
        print("\nTop results:")
        for i, result in enumerate(results.get("results", [])[:3], 1):
            print(f"{i}. {result.get('title')}")
            print(f"   {result.get('url')}")
        
    except Exception as e:
        print(f"✗ Error: {e}")
        print("\nMake sure TAVILY_API_KEY is set in your .env file")
