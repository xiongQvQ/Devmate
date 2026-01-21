# LangSmith Observability Setup

## Overview

LangSmith is a platform for debugging, testing, and monitoring LLM applications. DevMate uses LangSmith to trace agent execution, tool calls, and conversation flows.

## Setup Instructions

### 1. Create LangSmith Account

1. Visit [https://smith.langchain.com/](https://smith.langchain.com/)
2. Sign up for a free account
3. Verify your email address

### 2. Get API Key

1. Log in to LangSmith
2. Click on your profile icon (top right)
3. Select "Settings"
4. Navigate to "API Keys"
5. Click "Create API Key"
6. Copy the generated API key

### 3. Configure DevMate

Edit your `.env` file and add:

```bash
# LangSmith Observability
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=your-langsmith-api-key-here
LANGCHAIN_PROJECT=devmate
```

Replace `your-langsmith-api-key-here` with your actual API key.

### 4. Verify Setup

Run DevMate:

```bash
uv run python main.py
```

You should see:
```
✓ LangSmith tracing enabled (project: devmate)
```

### 5. View Traces

1. Go to [https://smith.langchain.com/](https://smith.langchain.com/)
2. Select your project ("devmate")
3. You'll see all traces from your DevMate sessions

## What You Can See in Traces

### Agent Execution Flow
- Complete conversation history
- Agent reasoning steps
- Tool selection decisions

### Tool Calls
- Which tools were called (search_web, search_knowledge_base)
- Tool input parameters
- Tool output results
- Execution time for each tool

### LLM Calls
- Prompts sent to the LLM
- LLM responses
- Token usage
- Latency metrics

### Errors and Debugging
- Stack traces for errors
- Failed tool calls
- Parsing errors
- Retry attempts

## Example Trace Structure

```
Run: DevMate Chat Session
├── Agent Executor
│   ├── LLM Call (Planning)
│   │   ├── Input: User query + system prompt
│   │   └── Output: Reasoning + tool selection
│   ├── Tool: search_knowledge_base
│   │   ├── Input: {"query": "FastAPI guidelines", "k": 5}
│   │   └── Output: Retrieved documents
│   ├── LLM Call (Response Generation)
│   │   ├── Input: Tool results + context
│   │   └── Output: Final response
│   └── Final Output: Response to user
```

## Troubleshooting

### Traces Not Appearing

1. **Check API key**: Ensure `LANGCHAIN_API_KEY` is set correctly
2. **Check tracing flag**: Ensure `LANGCHAIN_TRACING_V2=true`
3. **Check project name**: Ensure `LANGCHAIN_PROJECT` matches your dashboard
4. **Check internet connection**: LangSmith requires internet access

### Slow Performance

- Tracing adds minimal overhead (~50-100ms per request)
- If experiencing issues, temporarily disable: `LANGCHAIN_TRACING_V2=false`

### Privacy Concerns

- All traces are sent to LangSmith servers
- Traces include full conversation content and tool outputs
- For sensitive data, consider:
  - Using a self-hosted LangSmith instance
  - Disabling tracing in production
  - Implementing data filtering before sending

## Best Practices

1. **Use descriptive project names**: Helps organize traces
2. **Tag important runs**: Add metadata to critical sessions
3. **Review traces regularly**: Identify performance bottlenecks
4. **Monitor token usage**: Track costs and optimize prompts
5. **Debug with traces**: Use detailed execution logs to fix issues

## Alternative: LangFuse

If you prefer LangFuse over LangSmith:

1. Visit [https://langfuse.com/](https://langfuse.com/)
2. Create an account and get API keys
3. Update `.env`:
   ```bash
   LANGFUSE_PUBLIC_KEY=your-public-key
   LANGFUSE_SECRET_KEY=your-secret-key
   LANGFUSE_HOST=https://cloud.langfuse.com
   ```
4. Modify `src/agent/agent.py` to use LangFuse callback handler

## Resources

- [LangSmith Documentation](https://docs.smith.langchain.com/)
- [LangChain Tracing Guide](https://python.langchain.com/docs/langsmith/walkthrough)
- [Best Practices](https://docs.smith.langchain.com/cookbook)
