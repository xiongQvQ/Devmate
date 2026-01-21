"""Test MCP server functionality."""

import asyncio
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.mcp_server.tavily_client import TavilySearchClient


async def test_tavily_client():
    """Test Tavily client directly."""
    print("=" * 60)
    print("Testing Tavily Client")
    print("=" * 60)
    
    try:
        client = TavilySearchClient()
        print("✓ Tavily client initialized")
        
        # Test search
        query = "Python FastAPI tutorial"
        print(f"\nSearching for: '{query}'")
        
        results = client.search(query, max_results=3)
        print(f"✓ Search successful")
        
        if results.get("answer"):
            print(f"\nAI Answer:\n{results['answer']}")
        
        print(f"\nFound {len(results.get('results', []))} results:")
        for i, result in enumerate(results.get("results", []), 1):
            print(f"\n{i}. {result.get('title')}")
            print(f"   URL: {result.get('url')}")
            print(f"   Content: {result.get('content', '')[:150]}...")
        
        return True
    
    except Exception as e:
        print(f"✗ Error: {e}")
        return False


async def test_mcp_server():
    """Test MCP server by importing and checking structure."""
    print("\n" + "=" * 60)
    print("Testing MCP Server Structure")
    print("=" * 60)
    
    try:
        from src.mcp_server import server
        print("✓ MCP server module imported successfully")
        
        # Check if server has required components
        assert hasattr(server, 'app'), "Server missing 'app' attribute"
        assert hasattr(server, 'list_tools'), "Server missing 'list_tools' function"
        assert hasattr(server, 'call_tool'), "Server missing 'call_tool' function"
        
        print("✓ MCP server has all required components")
        print("  - app (Server instance)")
        print("  - list_tools (tool listing)")
        print("  - call_tool (tool execution)")
        
        return True
    
    except Exception as e:
        print(f"✗ Error: {e}")
        return False


async def main():
    """Run all tests."""
    print("\n🧪 DevMate MCP Server Tests\n")
    
    results = []
    
    # Test 1: Tavily Client
    results.append(await test_tavily_client())
    
    # Test 2: MCP Server Structure
    results.append(await test_mcp_server())
    
    # Summary
    print("\n" + "=" * 60)
    print("Test Summary")
    print("=" * 60)
    passed = sum(results)
    total = len(results)
    print(f"Passed: {passed}/{total}")
    
    if passed == total:
        print("✓ All tests passed!")
    else:
        print("✗ Some tests failed")
    
    return passed == total


if __name__ == "__main__":
    success = asyncio.run(main())
    sys.exit(0 if success else 1)
