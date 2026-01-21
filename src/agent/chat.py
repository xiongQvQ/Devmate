"""Interactive chat interface for DevMate agent."""

import sys
from typing import Optional
from .agent import create_agent


class ChatInterface:
    """Interactive chat interface for DevMate."""
    
    def __init__(self, session_id: str = "default"):
        """
        Initialize chat interface.
        
        Args:
            session_id: Session ID for conversation history
        """
        self.agent = create_agent(session_id=session_id)
        self.running = True
    
    def display_welcome(self):
        """Display welcome message."""
        print("\n" + "=" * 70)
        print("  DevMate - AI-Powered Programming Assistant")
        print("=" * 70)
        print("\nI can help you:")
        print("  • Build new projects and services")
        print("  • Search the web for latest best practices")
        print("  • Access internal coding standards and templates")
        print("  • Generate production-ready code")
        print("\nCommands:")
        print("  /help    - Show this help message")
        print("  /reset   - Clear conversation history")
        print("  /quit    - Exit DevMate")
        print("\n" + "=" * 70 + "\n")
    
    def display_help(self):
        """Display help message."""
        print("\n" + "=" * 70)
        print("DevMate Help")
        print("=" * 70)
        print("\nAvailable commands:")
        print("  /help    - Show this help message")
        print("  /reset   - Clear conversation history")
        print("  /quit    - Exit DevMate")
        print("\nExample queries:")
        print("  • 'Build a FastAPI service for user authentication'")
        print("  • 'What are our internal coding standards?'")
        print("  • 'Create a Python CLI tool template'")
        print("  • 'What are the latest FastAPI security best practices?'")
        print("=" * 70 + "\n")
    
    def handle_command(self, command: str) -> bool:
        """
        Handle special commands.
        
        Args:
            command: Command string
        
        Returns:
            True if should continue, False if should exit
        """
        command = command.strip().lower()
        
        if command == "/quit" or command == "/exit":
            print("\nGoodbye! Happy coding! 👋\n")
            return False
        
        elif command == "/help":
            self.display_help()
        
        elif command == "/reset":
            self.agent.reset_history()
            print("✓ Conversation history cleared\n")
        
        else:
            print(f"Unknown command: {command}")
            print("Type /help for available commands\n")
        
        return True
    
    def run(self):
        """Run the interactive chat loop."""
        self.display_welcome()
        
        while self.running:
            try:
                # Get user input
                user_input = input("You: ").strip()
                
                if not user_input:
                    continue
                
                # Handle commands
                if user_input.startswith("/"):
                    self.running = self.handle_command(user_input)
                    continue
                
                # Send to agent
                print("\nDevMate: ", end="", flush=True)
                response = self.agent.chat(user_input)
                print(response + "\n")
            
            except KeyboardInterrupt:
                print("\n\nInterrupted. Type /quit to exit or continue chatting.\n")
            
            except EOFError:
                print("\n\nGoodbye! Happy coding! 👋\n")
                break
            
            except Exception as e:
                print(f"\n✗ Error: {e}\n")


def start_chat(session_id: str = "default"):
    """
    Start interactive chat session.
    
    Args:
        session_id: Session ID for conversation history
    """
    chat = ChatInterface(session_id=session_id)
    chat.run()


if __name__ == "__main__":
    """Run chat interface."""
    start_chat()
