# DevMate End-to-End Testing Guide

## Overview

This guide provides instructions for performing comprehensive end-to-end testing of the DevMate agent.

## Prerequisites

1. **Environment Setup**:
   - Ensure `.env` file is configured with all required API keys
   - `LANGCHAIN_TRACING_V2=true` for observability testing
   - `TAVILY_API_KEY` for web search
   - `API_KEY` for ModelScope LLM

2. **Vector Database**:
   - Run `uv run python scripts/ingest_docs.py` if not already done
   - Verify `chroma_db/` directory exists

## Running Tests

### Automated Test Suite

Run the automated test script:

```bash
uv run python tests/test_e2e.py
```

This will execute:
- Knowledge base search test
- Web search test
- Combined tools test
- Code generation test
- Hiking website test (from checklist)
- Multi-turn conversation test

### Manual Testing

For more detailed testing, run the agent interactively:

```bash
uv run python main.py
```

#### Test Scenarios

**1. Knowledge Base Search**
```
You: What are our internal coding standards?
```
Expected: Response includes Python style guidelines from `coding_standards.md`

**2. Web Search**
```
You: What are the latest FastAPI security best practices?
```
Expected: Response includes current FastAPI security recommendations

**3. Combined Tools**
```
You: Build a FastAPI user authentication service following our internal guidelines
```
Expected: Uses both web search and knowledge base, generates code

**4. Code Generation**
```
You: Create a FastAPI hello world application
```
Expected: Generates `main.py` with proper FastAPI structure

**5. Hiking Website (Checklist Test)**
```
You: 我想构建一个展示附近徒步路线的网站项目
```
Expected:
- Agent searches web for hiking website examples
- Agent searches knowledge base for project templates
- Generates project structure with files

**6. Multi-turn Conversation**
```
Turn 1: What are our coding standards?
Turn 2: Can you give me an example of proper error handling?
Turn 3: Now create a FastAPI endpoint with that error handling
```
Expected: Agent maintains context and builds on previous responses

## Observability Verification

### LangSmith Dashboard

1. Go to https://smith.langchain.com/
2. Select project "devmate"
3. Verify traces appear for each test

**What to check**:
- ✓ Trace shows complete conversation
- ✓ Tool calls are logged (search_web, search_knowledge_base)
- ✓ Tool parameters are visible
- ✓ Tool results are captured
- ✓ LLM calls show prompts and responses
- ✓ Errors (if any) are traced

### Console Output

Watch for these indicators:
```
✓ LangSmith tracing enabled (project: devmate)
🔧 Executing tools...
  - search_knowledge_base(query='...')
  - search_web(query='...')
```

## Success Criteria

### Functional Tests
- [ ] Knowledge base search returns relevant content
- [ ] Web search returns current information
- [ ] Combined tools work together
- [ ] Code generation produces valid code
- [ ] Multi-turn conversations maintain context

### Observability Tests (CRITICAL)
- [ ] LangSmith tracing is enabled
- [ ] Traces appear in dashboard
- [ ] Tool calls are logged
- [ ] Complete conversation flow is visible

### Code Quality
- [ ] Generated code is syntactically correct
- [ ] Code follows internal standards
- [ ] Includes proper imports and structure
- [ ] Has appropriate error handling

## Troubleshooting

### No Traces in LangSmith
- Check `LANGCHAIN_TRACING_V2=true` in `.env`
- Verify `LANGCHAIN_API_KEY` is correct
- Check internet connection

### Tools Not Executing
- Verify keywords in query trigger tool detection
- Check tool implementation for errors
- Review console output for error messages

### Poor Code Quality
- Agent may need more specific prompts
- Try including "following our internal guidelines"
- Provide more context in the query

## Test Results Documentation

After testing, document results in `walkthrough.md`:
- Which tests passed/failed
- Screenshots of LangSmith traces
- Examples of generated code
- Any issues encountered
