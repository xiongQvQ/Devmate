"""DevMate - AI-Powered Programming Assistant

Main entry point for the DevMate application.
"""

import sys
from src.agent.chat import start_chat


def main():
    """Main entry point."""
    try:
        start_chat()
    except KeyboardInterrupt:
        print("\n\nGoodbye! Happy coding! 👋\n")
        sys.exit(0)
    except Exception as e:
        print(f"\n✗ Fatal error: {e}\n")
        sys.exit(1)


if __name__ == "__main__":
    main()
