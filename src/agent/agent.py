"""DevMate agent implementation using LangChain."""

import os
from typing import Optional, List, Dict, Any
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_community.chat_message_histories import ChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_core.runnables import RunnablePassthrough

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
        self.tools = get_tools()
        
        # Enable LangSmith tracing if configured
        if settings.langchain_tracing_v2:
            os.environ["LANGCHAIN_TRACING_V2"] = "true"
            os.environ["LANGCHAIN_API_KEY"] = settings.langchain_api_key or ""
            os.environ["LANGCHAIN_PROJECT"] = settings.langchain_project
            print(f"✓ LangSmith tracing enabled (project: {settings.langchain_project})")
        
        # Create agent chain
        self.agent_chain = self._create_agent_chain()
    
    def _create_agent_chain(self):
        """Create the agent chain with tools."""
        # Create prompt template
        prompt = ChatPromptTemplate.from_messages([
            ("system", get_system_prompt()),
            MessagesPlaceholder(variable_name="chat_history", optional=True),
            ("human", "{input}"),
        ])
        
        # Bind tools to LLM
        llm_with_tools = self.llm.bind_tools(self.tools)
        
        # Create simple chain
        chain = prompt | llm_with_tools
        
        # Wrap with message history
        chain_with_history = RunnableWithMessageHistory(
            chain,
            get_session_history,
            input_messages_key="input",
            history_messages_key="chat_history",
        )
        
        return chain_with_history
    
    def chat(self, message: str) -> str:
        """
        Send a message to the agent and get a response.
        
        Args:
            message: User message
        
        Returns:
            Agent response
        """
        try:
            response = self.agent_chain.invoke(
                {"input": message},
                config={"configurable": {"session_id": self.session_id}}
            )
            
            # Handle tool calls if present
            if hasattr(response, 'tool_calls') and response.tool_calls:
                print("\n🔧 Tool calls detected:")
                results = []
                for tool_call in response.tool_calls:
                    tool_name = tool_call['name']
                    tool_args = tool_call['args']
                    print(f"  - {tool_name}({tool_args})")
                    
                    # Execute tool
                    tool = next((t for t in self.tools if t.name == tool_name), None)
                    if tool:
                        result = tool._run(**tool_args)
                        results.append(f"\nTool: {tool_name}\nResult: {result}")
                
                # Get final response with tool results
                tool_results_text = "\n\n".join(results)
                final_response = self.agent_chain.invoke(
                    {"input": f"Based on these tool results:\n{tool_results_text}\n\nPlease provide your final answer to: {message}"},
                    config={"configurable": {"session_id": self.session_id}}
                )
                return final_response.content
            
            return response.content
        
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
        print(f"  Tools: {[tool.name for tool in agent.tools]}")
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
