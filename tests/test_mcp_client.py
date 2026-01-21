"""Test MCP client functionality."""

import asyncio
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.mcp_client.client import MCPClient


async def test_mcp_client_connection():
    """Test MCP client connection to server."""
    print("=" * 60)
    print("Testing MCP Client Connection")
    print("=" * 60)
    
    try:
        client = MCPClient("src.mcp_server.server")
        print("✓ MCP client created")
        
        async with client.connect():
            print("✓ Connected to MCP server")
            
            # List tools
            tools = await client.list_tools()
            print(f"✓ Listed {len(tools)} tools:")
            for tool in tools:
                print(f"  - {tool['name']}: {tool['description'][:60]}...")
            
            return True
    
    except Exception as e:
        print(f"✗ Error: {e}")
        import traceback
        traceback.print_exc()
        return False


async def test_search_web_tool():
    """Test search_web tool via MCP client."""
    print("\n" + "=" * 60)
    print("Testing search_web Tool")
    print("=" * 60)
    
    try:
        client = MCPClient("src.mcp_server.server")
        
        async with client.connect():
            print("✓ Connected to MCP server")
            
            # Call search_web tool
            query = "Python async programming best practices"
            print(f"\nSearching for: '{query}'")
            
            result = await client.call_tool(
                "search_web",
                {"query": query, "max_results": 3}
            )
            
            print("✓ Search completed successfully")
            print(f"\nResults preview:\n{result[:400]}...")
            
            return True
    
    except Exception as e:
        print(f"✗ Error: {e}")
        import traceback
        traceback.print_exc()
        return False


async def test_langchain_tool():
    """Test LangChain tool wrapper."""
    print("\n" + "=" * 60)
    print("Testing LangChain Tool Wrapper")
    print("=" * 60)
    
    try:
        from src.tools import SearchWebTool
        
        tool = SearchWebTool()
        print(f"✓ Tool created: {tool.name}")
        print(f"  Description: {tool.description[:60]}...")
        
        # Test search
        query = "LangChain tools tutorial"
        print(f"\nSearching for: '{query}'")
        
        result = tool._run(query, max_results=2)
        print("✓ Search via LangChain tool completed")
        print(f"\nResults preview:\n{result[:400]}...")
        
        return True
    
    except Exception as e:
        print(f"✗ Error: {e}")
        import traceback
        traceback.print_exc()
        return False


async def main():
    """Run all client tests."""
    print("\n🧪 DevMate MCP Client Tests\n")
    
    results = []
    
    # Test 1: Client Connection
    results.append(await test_mcp_client_connection())
    
    # Test 2: Search Tool
    results.append(await test_search_web_tool())
    
    # Test 3: LangChain Tool
    results.append(await test_langchain_tool())
    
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
