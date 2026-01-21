"""Quick verification test for MCP implementation (without API keys)."""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_imports():
    """Test that all modules can be imported."""
    print("=" * 60)
    print("Testing Module Imports")
    print("=" * 60)
    
    try:
        # Test MCP server imports
        from src.mcp_server import server
        print("✓ MCP server module imported")
        
        # Test MCP client imports  
        from src.mcp_client import client
        print("✓ MCP client module imported")
        
        # Test tools imports
        from src import tools
        print("✓ Tools module imported")
        
        # Test Tavily client (without initialization)
        from src.mcp_server.tavily_client import TavilySearchClient
        print("✓ Tavily client class imported")
        
        return True
    except Exception as e:
        print(f"✗ Import error: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_structure():
    """Test that key components exist."""
    print("\n" + "=" * 60)
    print("Testing Code Structure")
    print("=" * 60)
    
    try:
        from src.mcp_server import server
        from src.mcp_client.client import MCPClient
        from src.tools import SearchWebTool, get_tools
        
        # Check server components
        assert hasattr(server, 'app'), "Server missing 'app'"
        assert hasattr(server, 'list_tools'), "Server missing 'list_tools'"
        assert hasattr(server, 'call_tool'), "Server missing 'call_tool'"
        print("✓ MCP server has required components")
        
        # Check client components
        assert hasattr(MCPClient, 'connect'), "Client missing 'connect'"
        assert hasattr(MCPClient, 'list_tools'), "Client missing 'list_tools'"
        assert hasattr(MCPClient, 'call_tool'), "Client missing 'call_tool'"
        print("✓ MCP client has required methods")
        
        # Check tool components
        tool = SearchWebTool()
        assert tool.name == "search_web", "Tool has wrong name"
        assert hasattr(tool, '_run'), "Tool missing '_run' method"
        print("✓ SearchWebTool properly structured")
        
        # Check get_tools function
        tools = get_tools()
        assert len(tools) > 0, "get_tools() returned empty list"
        assert isinstance(tools[0], SearchWebTool), "get_tools() returned wrong type"
        print("✓ get_tools() function works")
        
        return True
    except Exception as e:
        print(f"✗ Structure error: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_configuration():
    """Test configuration loading."""
    print("\n" + "=" * 60)
    print("Testing Configuration")
    print("=" * 60)
    
    try:
        from src.config import settings
        
        print(f"✓ Configuration loaded")
        print(f"  Model Provider: {settings.model_provider}")
        print(f"  Model Name: {settings.model_name}")
        print(f"  Embedding Model: {settings.embedding_model_name}")
        
        # Check if Tavily key is configured
        if settings.tavily_api_key and settings.tavily_api_key != "your-tavily-api-key-here":
            print(f"✓ Tavily API key is configured")
        else:
            print(f"⚠ Tavily API key not configured (expected for initial setup)")
        
        return True
    except Exception as e:
        print(f"⚠ Configuration not fully set up (expected): {e}")
        return True  # This is OK for initial setup


def main():
    """Run all verification tests."""
    print("\n🔍 DevMate MCP Implementation Verification\n")
    
    results = []
    
    # Test 1: Imports
    results.append(test_imports())
    
    # Test 2: Structure
    results.append(test_structure())
    
    # Test 3: Configuration
    results.append(test_configuration())
    
    # Summary
    print("\n" + "=" * 60)
    print("Verification Summary")
    print("=" * 60)
    passed = sum(results)
    total = len(results)
    print(f"Passed: {passed}/{total}")
    
    if passed == total:
        print("\n✓ All structural tests passed!")
        print("\nℹ️  To test with actual API calls:")
        print("   1. Set TAVILY_API_KEY in your .env file")
        print("   2. Run: uv run python tests/test_mcp_server.py")
        print("   3. Run: uv run python tests/test_mcp_client.py")
    else:
        print("\n✗ Some tests failed")
    
    return passed == total


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
