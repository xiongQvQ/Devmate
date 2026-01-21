"""DevMate agent implementation using LangChain."""

import os
import re
from typing import Optional, List, Dict, Any
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_community.chat_message_histories import ChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory

from ..llm import get_llm
from ..tools import get_tools
from ..config import settings
from .prompts import get_system_prompt


# Store for conversation histories
store = {}


def get_session_history(session_id: str) -> ChatMessageHistory:
    """Get or create chat history for a session."""
    if session_id not in store:
        store[session_id] = ChatMessageHistory()
    return store[session_id]


class DevMateAgent:
    """DevMate AI programming assistant agent."""
    
    def __init__(self, session_id: str = "default"):
        """
        Initialize the DevMate agent.
        
        Args:
            session_id: Session ID for conversation history
        """
        self.session_id = session_id
        self.llm = get_llm()
        self.tools = {tool.name: tool for tool in get_tools()}
        
        # Enable LangSmith tracing if configured
        if settings.langchain_tracing_v2:
            os.environ["LANGCHAIN_TRACING_V2"] = "true"
            os.environ["LANGCHAIN_API_KEY"] = settings.langchain_api_key or ""
            os.environ["LANGCHAIN_PROJECT"] = settings.langchain_project
            print(f"✓ LangSmith tracing enabled (project: {settings.langchain_project})")
        
        # Create agent chain
        self.agent_chain = self._create_agent_chain()
    
    def _create_agent_chain(self):
        """Create the agent chain."""
        # Create prompt template with tool descriptions
        tool_descriptions = "\n".join([
            f"- {name}: {tool.description}"
            for name, tool in self.tools.items()
        ])
        
        system_prompt_with_tools = get_system_prompt() + f"\n\nAvailable tools:\n{tool_descriptions}"
        
        prompt = ChatPromptTemplate.from_messages([
            ("system", system_prompt_with_tools),
            MessagesPlaceholder(variable_name="chat_history", optional=True),
            ("human", "{input}"),
        ])
        
        # Create simple chain
        chain = prompt | self.llm
        
        # Wrap with message history
        chain_with_history = RunnableWithMessageHistory(
            chain,
            get_session_history,
            input_messages_key="input",
            history_messages_key="chat_history",
        )
        
        return chain_with_history
    
    def _parse_tool_calls(self, text: str) -> List[Dict[str, Any]]:
        """Parse tool calls from LLM response text."""
        tool_calls = []
        
        # Look for tool call patterns like: search_web("query")
        for tool_name in self.tools.keys():
            pattern = rf'{tool_name}\s*\(\s*["\']([^"\']+)["\']\s*\)'
            matches = re.finditer(pattern, text)
            for match in matches:
                tool_calls.append({
                    "tool": tool_name,
                    "query": match.group(1)
                })
        
        return tool_calls
    
    def chat(self, message: str) -> str:
        """
        Send a message to the agent and get a response.
        
        Args:
            message: User message
        
        Returns:
            Agent response
        """
        try:
            # Get initial response
            response = self.agent_chain.invoke(
                {"input": message},
                config={"configurable": {"session_id": self.session_id}}
            )
            
            response_text = response.content
            
            # Check if response mentions using tools
            tool_calls = self._parse_tool_calls(response_text)
            
            # If no explicit tool calls found, check if response suggests using tools
            if not tool_calls:
                lower_response = response_text.lower()
                if "search" in message.lower():
                    if "internal" in message.lower() or "our" in message.lower() or "coding standard" in message.lower():
                        tool_calls = [{"tool": "search_knowledge_base", "query": message}]
                    elif "latest" in message.lower() or "current" in message.lower() or "best practice" in message.lower():
                        tool_calls = [{"tool": "search_web", "query": message}]
            
            # Execute tool calls if any
            if tool_calls:
                print("\n🔧 Executing tools...")
                tool_results = []
                
                for call in tool_calls:
                    tool_name = call["tool"]
                    query = call["query"]
                    
                    print(f"  - {tool_name}(query='{query}')")
                    
                    tool = self.tools.get(tool_name)
                    if tool:
                        try:
                            if tool_name == "search_web":
                                result = tool._run(query=query, max_results=3)
                            else:
                                result = tool._run(query=query, k=3)
                            tool_results.append(f"\n**{tool_name} results:**\n{result}")
                        except Exception as e:
                            tool_results.append(f"\n**{tool_name} error:** {str(e)}")
                
                # Get final response with tool results
                if tool_results:
                    tool_context = "\n\n".join(tool_results)
                    final_prompt = f"Based on this information:\n{tool_context}\n\nPlease answer the user's question: {message}"
                    
                    final_response = self.agent_chain.invoke(
                        {"input": final_prompt},
                        config={"configurable": {"session_id": self.session_id}}
                    )
                    return final_response.content
            
            return response_text
        
        except Exception as e:
            return f"Error: {str(e)}"
    
    def reset_history(self):
        """Reset conversation history for this session."""
        if self.session_id in store:
            store[self.session_id].clear()
            print("✓ Conversation history cleared")


def create_agent(session_id: str = "default") -> DevMateAgent:
    """
    Create a new DevMate agent instance.
    
    Args:
        session_id: Session ID for conversation history
    
    Returns:
        DevMateAgent instance
    """
    return DevMateAgent(session_id=session_id)


if __name__ == "__main__":
    """Test agent initialization."""
    print("Testing DevMate Agent...")
    print("=" * 60)
    
    try:
        agent = create_agent()
        print("✓ Agent initialized successfully")
        print(f"  LLM: {agent.llm}")
        print(f"  Tools: {list(agent.tools.keys())}")
        print(f"  Session ID: {agent.session_id}")
        
        # Test simple query
        print("\n" + "=" * 60)
        print("Testing simple query...")
        print("=" * 60)
        
        response = agent.chat("Hello! What can you help me with?")
        print(f"\nAgent response:\n{response}")
        
    except Exception as e:
        print(f"✗ Error: {e}")
        import traceback
        traceback.print_exc()
