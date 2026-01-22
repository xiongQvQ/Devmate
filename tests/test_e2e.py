"""End-to-end test script for DevMate agent."""

import sys
import os
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.agent.agent import create_agent


def print_section(title: str):
    """Print a section header."""
    print("\n" + "=" * 70)
    print(f"  {title}")
    print("=" * 70 + "\n")


def test_knowledge_base_search():
    """Test 1.1: Knowledge Base Search"""
    print_section("Test 1.1: Knowledge Base Search")
    
    agent = create_agent(session_id="test_kb")
    query = "What are our internal coding standards?"
    
    print(f"Query: {query}\n")
    response = agent.chat(query)
    print(f"Response:\n{response}\n")
    
    # Verify
    success = "coding" in response.lower() or "standard" in response.lower()
    print(f"✓ Test passed" if success else "✗ Test failed")
    return success


def test_web_search():
    """Test 1.2: Web Search"""
    print_section("Test 1.2: Web Search")
    
    agent = create_agent(session_id="test_web")
    query = "What are the latest FastAPI security best practices?"
    
    print(f"Query: {query}\n")
    response = agent.chat(query)
    print(f"Response:\n{response[:500]}...\n")
    
    # Verify
    success = "fastapi" in response.lower() or "security" in response.lower()
    print(f"✓ Test passed" if success else "✗ Test failed")
    return success


def test_combined_tools():
    """Test 1.3: Combined Tool Usage"""
    print_section("Test 1.3: Combined Tool Usage")
    
    agent = create_agent(session_id="test_combined")
    query = "Build a FastAPI user authentication service following our internal guidelines"
    
    print(f"Query: {query}\n")
    response = agent.chat(query)
    print(f"Response:\n{response[:800]}...\n")
    
    # Verify
    success = ("fastapi" in response.lower() and 
               ("auth" in response.lower() or "user" in response.lower()))
    print(f"✓ Test passed" if success else "✗ Test failed")
    return success


def test_simple_code_generation():
    """Test 2.1: Simple Code Generation"""
    print_section("Test 2.1: Simple Code Generation")
    
    agent = create_agent(session_id="test_simple_code")
    query = "Create a FastAPI hello world application"
    
    print(f"Query: {query}\n")
    response = agent.chat(query)
    print(f"Response:\n{response[:600]}...\n")
    
    # Verify
    success = ("fastapi" in response.lower() and 
               ("main.py" in response.lower() or "app" in response.lower()))
    print(f"✓ Test passed" if success else "✗ Test failed")
    return success


def test_hiking_website():
    """Test: Hiking Routes Website (from checklist)"""
    print_section("Checklist Test: Hiking Routes Website")
    
    agent = create_agent(session_id="test_hiking")
    query = "我想构建一个展示附近徒步路线的网站项目"
    
    print(f"Query: {query}\n")
    response = agent.chat(query)
    print(f"Response:\n{response}\n")
    
    # Verify
    success = len(response) > 100  # Got a substantial response
    print(f"✓ Test passed" if success else "✗ Test failed")
    return success


def test_multi_turn_conversation():
    """Test 4.1: Multi-turn Conversation"""
    print_section("Test 4.1: Multi-turn Conversation")
    
    agent = create_agent(session_id="test_multi_turn")
    
    # Turn 1
    query1 = "What are our coding standards?"
    print(f"Turn 1: {query1}\n")
    response1 = agent.chat(query1)
    print(f"Response 1:\n{response1[:300]}...\n")
    
    # Turn 2
    query2 = "Can you give me an example of proper error handling?"
    print(f"Turn 2: {query2}\n")
    response2 = agent.chat(query2)
    print(f"Response 2:\n{response2[:300]}...\n")
    
    # Turn 3
    query3 = "Now create a FastAPI endpoint with that error handling"
    print(f"Turn 3: {query3}\n")
    response3 = agent.chat(query3)
    print(f"Response 3:\n{response3[:300]}...\n")
    
    # Verify
    success = all([len(r) > 50 for r in [response1, response2, response3]])
    print(f"✓ Test passed" if success else "✗ Test failed")
    return success


def main():
    """Run all tests."""
    print("\n" + "=" * 70)
    print("  DevMate End-to-End Test Suite")
    print("=" * 70)
    
    results = {}
    
    # Run tests
    try:
        results["Knowledge Base Search"] = test_knowledge_base_search()
    except Exception as e:
        print(f"✗ Test failed with error: {e}")
        results["Knowledge Base Search"] = False
    
    try:
        results["Web Search"] = test_web_search()
    except Exception as e:
        print(f"✗ Test failed with error: {e}")
        results["Web Search"] = False
    
    try:
        results["Combined Tools"] = test_combined_tools()
    except Exception as e:
        print(f"✗ Test failed with error: {e}")
        results["Combined Tools"] = False
    
    try:
        results["Simple Code Generation"] = test_simple_code_generation()
    except Exception as e:
        print(f"✗ Test failed with error: {e}")
        results["Simple Code Generation"] = False
    
    try:
        results["Hiking Website"] = test_hiking_website()
    except Exception as e:
        print(f"✗ Test failed with error: {e}")
        results["Hiking Website"] = False
    
    try:
        results["Multi-turn Conversation"] = test_multi_turn_conversation()
    except Exception as e:
        print(f"✗ Test failed with error: {e}")
        results["Multi-turn Conversation"] = False
    
    # Summary
    print_section("Test Summary")
    passed = sum(results.values())
    total = len(results)
    
    for test_name, result in results.items():
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{status}: {test_name}")
    
    print(f"\nTotal: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 All tests passed!")
        return 0
    else:
        print(f"\n⚠️  {total - passed} test(s) failed")
        return 1


if __name__ == "__main__":
    sys.exit(main())
