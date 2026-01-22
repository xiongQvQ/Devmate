# DevMate - AI-Powered Programming Assistant

DevMate is an intelligent programming assistant that combines web search capabilities with local documentation retrieval to help developers build and modify codebases efficiently.

## Features

- 🌐 **Web Search**: Real-time information retrieval via Tavily API through MCP (Model Context Protocol)
- 📚 **Knowledge Base**: Local documentation search using RAG (Retrieval-Augmented Generation) with ChromaDB
- 🤖 **AI Agent**: LangChain-powered agent with intelligent tool selection
- 💬 **Interactive CLI**: User-friendly command-line interface
- 📊 **Observability**: Complete tracing with LangSmith
- 🔧 **Code Generation**: Produces production-ready code following internal standards

## Technology Stack

- **Python**: 3.13
- **Package Manager**: uv (mandatory)
- **LLM**: ModelScope Qwen2.5-72B-Instruct (via LiteLLM)
- **Agent Framework**: LangChain 1.x
- **Web Search**: Tavily API via MCP
- **Vector Database**: ChromaDB
- **Embeddings**: HuggingFace sentence-transformers (local)
- **Observability**: LangSmith

## Prerequisites

- Python 3.13+
- [uv](https://github.com/astral-sh/uv) package manager
- API Keys:
  - ModelScope API key (or OpenAI/DeepSeek)
  - Tavily API key
  - LangSmith API key (optional, for observability)

## Quick Start

### 1. Installation

```bash
# Clone the repository
git clone <repository-url>
cd DevMate

# Install dependencies with uv
uv sync
```

### 2. Configuration

```bash
# Copy example environment file
cp .env.example .env

# Edit .env with your API keys
# Required:
# - API_KEY (ModelScope/OpenAI/DeepSeek)
# - TAVILY_API_KEY
# Optional:
# - LANGCHAIN_API_KEY (for LangSmith tracing)
```

### 3. Ingest Documentation

```bash
# Build vector database from docs/
uv run python scripts/ingest_docs.py
```

### 4. Run DevMate

```bash
# Start interactive agent
uv run python main.py
```

## Docker Deployment

### Quick Start with Docker

```bash
# 1. Build image
docker-compose build

# 2. Ingest documents (first time only)
docker-compose run --rm devmate uv run python scripts/ingest_docs.py

# 3. Run DevMate
docker-compose up

# 4. Stop
docker-compose down
```

### Docker Commands

```bash
# Run tests in container
docker-compose run --rm devmate uv run python tests/test_e2e.py

# Access shell
docker-compose run --rm devmate /bin/bash

# View logs
docker-compose logs -f
```

See [docs/docker_deployment.md](docs/docker_deployment.md) for detailed Docker deployment guide.

## Usage

### Interactive Commands

```
/help    - Show help message
/reset   - Clear conversation history
/quit    - Exit DevMate
```

### Example Queries

**Knowledge Base Search**:
```
You: What are our internal coding standards?
```

**Web Search**:
```
You: What are the latest FastAPI security best practices?
```

**Code Generation**:
```
You: Create a FastAPI user authentication service following our internal guidelines
```

**Multi-turn Conversation**:
```
You: What are our coding standards?
You: Can you give me an example of proper error handling?
You: Now create a FastAPI endpoint with that error handling
```

## Project Structure

```
DevMate/
├── src/
│   ├── agent/          # Agent implementation
│   │   ├── agent.py    # Main agent logic
│   │   ├── prompts.py  # System prompts
│   │   └── chat.py     # CLI interface
│   ├── mcp_server/     # MCP server for web search
│   │   ├── server.py   # MCP server
│   │   └── tavily_client.py
│   ├── mcp_client/     # MCP client
│   │   └── client.py
│   ├── rag/            # RAG components
│   │   ├── document_loader.py
│   │   ├── vector_store.py
│   │   └── retriever.py
│   ├── config.py       # Configuration management
│   ├── llm.py          # LLM initialization
│   └── tools.py        # LangChain tools
├── docs/               # Sample documentation
│   ├── internal_fastapi_guidelines.md
│   ├── project_templates.md
│   ├── coding_standards.md
│   ├── testing_guide.md
│   └── observability_setup.md
├── tests/              # Test suite
│   ├── test_mcp_server.py
│   ├── test_mcp_client.py
│   └── test_e2e.py
├── scripts/
│   └── ingest_docs.py  # Document ingestion
├── main.py             # Entry point
├── pyproject.toml      # Project configuration
└── README.md
```

## Testing

### Run All Tests

```bash
# End-to-end test suite
uv run python tests/test_e2e.py

# MCP tests
uv run python tests/test_mcp_server.py
uv run python tests/test_mcp_client.py
```

### Test Results

All tests passing (6/6):
- ✅ Knowledge Base Search
- ✅ Web Search
- ✅ Combined Tools
- ✅ Code Generation
- ✅ Hiking Website (checklist test)
- ✅ Multi-turn Conversation

## Development Phases

### Phase 1: Environment & Foundation ✅
- Project setup with uv and Python 3.13
- Configuration management with Pydantic Settings
- LLM abstraction with LiteLLM

### Phase 2: MCP Web Search ✅
- MCP server with Tavily integration
- MCP client for stdio communication
- LangChain tool wrapper

### Phase 3: RAG Document Retrieval ✅
- Document loading and chunking
- ChromaDB vector store
- HuggingFace embeddings (local)
- Knowledge base search tool

### Phase 4: Agent Core ✅
- System prompt design
- LangChain agent implementation
- Tool integration (search_web + search_knowledge_base)
- LangSmith observability
- Interactive CLI

### Phase 5: End-to-End Testing ✅
- Comprehensive test suite
- All scenarios validated
- Documentation complete

## Observability

### LangSmith Setup

1. Create account at https://smith.langchain.com/
2. Get API key from Settings → API Keys
3. Configure in `.env`:
   ```
   LANGCHAIN_TRACING_V2=true
   LANGCHAIN_API_KEY=your-key-here
   LANGCHAIN_PROJECT=devmate
   ```
4. View traces in dashboard

See [docs/observability_setup.md](docs/observability_setup.md) for details.

## Configuration

All configuration is managed through environment variables in `.env`:

```bash
# Model Provider (modelscope, openai, deepseek)
MODEL_PROVIDER=modelscope
AI_BASE_URL=https://api-inference.modelscope.cn/v1
API_KEY=your-api-key

# Model Names
MODEL_NAME=qwen/Qwen2.5-72B-Instruct
EMBEDDING_MODEL_NAME=text-embedding-ada-002

# Search API
TAVILY_API_KEY=your-tavily-key

# Observability (optional)
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=your-langsmith-key
LANGCHAIN_PROJECT=devmate

# Model Parameters
TEMPERATURE=0.7
MAX_TOKENS=4000
```

## Known Limitations

1. **Tool Detection**: Keyword-based (not semantic)
   - May miss some tool usage opportunities
   - Future: Implement semantic tool selection

2. **Embeddings**: Using local HuggingFace model
   - Slower than API-based embeddings
   - Trade-off for no API dependency

3. **LangChain Deprecations**: Some warnings present
   - Not critical, but should be addressed in future updates

## Contributing

1. Follow internal coding standards (see `docs/coding_standards.md`)
2. Use `uv` for dependency management
3. Run tests before committing
4. Update documentation as needed

## License

[Your License Here]

## Support

For issues or questions, please contact [your-contact-info].

---

**Built with ❤️ using Python 3.13, LangChain, and uv**
 - AI-Powered Programming Assistant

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
