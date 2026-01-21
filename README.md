# DevMate - AI-Powered Programming Assistant

DevMate is an AI-driven programming assistant that helps developers generate and modify codebases using Agent systems, Model Context Protocol (MCP) for tool calling, and Retrieval-Augmented Generation (RAG) for integrating local documentation.

## Features

- 🤖 **Agent-based workflow**: Autonomous decision-making for searching, reading docs, and writing code
- 🔍 **MCP-based web search**: Real-time knowledge retrieval using Tavily search
- 📚 **RAG document retrieval**: Integration with local documentation via vector database
- 🐳 **Docker support**: Fully containerized deployment
- 📊 **Observability**: LangSmith/LangFuse integration for tracing agent execution

## Prerequisites

- Python 3.13+
- [uv](https://github.com/astral-sh/uv) - Fast Python package installer and resolver
- Docker (for containerized deployment)

## Quick Start

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd DevMate
```

### 2. Set Up Environment

```bash
# Install dependencies using uv
uv sync

# Copy environment template
cp .env.example .env

# Edit .env with your API keys and configuration
# Required variables:
# - AI_BASE_URL: Your AI model API endpoint
# - API_KEY: Your AI model API key
# - MODEL_NAME: LLM model name (e.g., gpt-4, deepseek-chat)
# - EMBEDDING_MODEL_NAME: Embedding model for RAG
# - TAVILY_API_KEY: Tavily search API key
# - LANGCHAIN_TRACING_V2: Enable LangSmith tracing (true/false)
# - LANGCHAIN_API_KEY: LangSmith API key (if tracing enabled)
```

### 3. Verify Configuration

```bash
# Test configuration loading
uv run python -c "from src.config import settings; print(settings)"

# Test LLM initialization (requires valid API key in .env)
uv run python -m src.llm
```

### 4. Run DevMate

```bash
# Coming soon - Phase 4 will implement the main agent loop
uv run python main.py
```

## Project Structure

```
DevMate/
├── src/
│   ├── __init__.py
│   ├── config.py          # Configuration management
│   ├── agent/             # Agent implementation (Phase 4)
│   ├── mcp/               # MCP server/client (Phase 2)
│   └── rag/               # RAG implementation (Phase 3)
├── docs/                  # Local documentation for RAG
├── pyproject.toml         # Project dependencies (managed by uv)
├── .env.example           # Environment variables template
├── Dockerfile             # Docker configuration (Phase 6)
└── docker-compose.yml     # Docker orchestration (Phase 6)
```

## Development Phases

- [x] **Phase 1**: Environment & Foundation
- [ ] **Phase 2**: MCP Implementation (Web Search)
- [ ] **Phase 3**: RAG Implementation (Document Retrieval)
- [ ] **Phase 4**: Agent Core
- [ ] **Phase 5**: End-to-End Testing
- [ ] **Phase 6**: Docker Integration
- [ ] **Phase 7**: Code Review & Polish
- [ ] **Phase 8**: Delivery

## Configuration

All configuration is managed through environment variables (see `.env.example`). **No model names or API keys are hardcoded** - everything must be configured via `.env` file.

### Key Configuration Points

- **AI_BASE_URL**: Base URL for your LLM API
- **MODEL_NAME**: Main LLM model (must be configurable)
- **EMBEDDING_MODEL_NAME**: Embedding model for RAG (must be configurable)
- **TAVILY_API_KEY**: Required for web search functionality
- **LANGCHAIN_TRACING_V2**: Enable observability (required for production)

## Technology Stack

- **Python**: 3.13
- **Package Manager**: uv (mandatory)
- **LLM Framework**: LangChain 1.x
- **Multi-Provider Support**: LiteLLM (supports ModelScope, OpenAI, DeepSeek, etc.)
- **Default Provider**: ModelScope (Qwen2.5 models)
- **Vector Database**: ChromaDB
- **Search**: Tavily API via MCP
- **Observability**: LangSmith
- **Containerization**: Docker

## License

MIT

## Contributing

This is an interview project. Contributions are not currently accepted.
