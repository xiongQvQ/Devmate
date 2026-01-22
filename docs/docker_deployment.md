# Docker Deployment Guide

## Overview

This guide explains how to deploy DevMate using Docker and docker-compose.

## Prerequisites

- Docker Engine 20.10+
- Docker Compose 2.0+
- API keys configured in `.env` file

## Quick Start

### 1. Configure Environment

Ensure your `.env` file is properly configured:

```bash
# Copy example if needed
cp .env.example .env

# Edit with your API keys
nano .env
```

Required variables:
- `API_KEY` - ModelScope/OpenAI/DeepSeek API key
- `TAVILY_API_KEY` - Tavily search API key
- `LANGCHAIN_API_KEY` - LangSmith API key (optional)

### 2. Build Docker Image

```bash
docker-compose build
```

This will:
- Use Python 3.13-slim base image
- Install uv package manager
- Install all dependencies
- Copy application code

### 3. Ingest Documents (First Time)

Before running the agent, ingest documents into the vector database:

```bash
# Run ingestion script in container
docker-compose run --rm devmate uv run python scripts/ingest_docs.py
```

This creates the `chroma_db/` directory with vector embeddings.

### 4. Run DevMate

```bash
# Start in interactive mode
docker-compose up

# Or run in detached mode
docker-compose up -d

# Attach to running container
docker attach devmate
```

### 5. Stop DevMate

```bash
# Stop container
docker-compose down

# Stop and remove volumes (WARNING: deletes vector database)
docker-compose down -v
```

## Volume Management

### Vector Database Persistence

The vector database is stored in `./chroma_db/` and mounted as a volume:

```yaml
volumes:
  - ./chroma_db:/app/chroma_db
```

**Important**: 
- The `chroma_db/` directory persists across container restarts
- To reset the database, delete `./chroma_db/` and re-run ingestion
- Backup `chroma_db/` regularly if you add custom documents

### Environment Variables

The `.env` file is mounted read-only:

```yaml
volumes:
  - ./.env:/app/.env:ro
```

To update configuration:
1. Edit `.env` file on host
2. Restart container: `docker-compose restart`

## Advanced Usage

### Custom Commands

Run specific commands in the container:

```bash
# Run tests
docker-compose run --rm devmate uv run python tests/test_e2e.py

# Access shell
docker-compose run --rm devmate /bin/bash

# View logs
docker-compose logs -f devmate
```

### Building for Production

For production deployment:

```bash
# Build optimized image
docker build -t devmate:prod --target production .

# Run with resource limits
docker-compose up --scale devmate=1 --memory=2g --cpus=2
```

### Multi-stage Build (Optional)

For smaller images, create a multi-stage Dockerfile:

```dockerfile
# Stage 1: Builder
FROM python:3.13-slim as builder
# ... install dependencies

# Stage 2: Runtime
FROM python:3.13-slim
COPY --from=builder /app /app
# ... minimal runtime
```

## Network Configuration

### MCP Communication

The container uses `network_mode: host` for MCP stdio communication:

```yaml
network_mode: host
```

This allows the MCP client to communicate with the MCP server process.

### Alternative: Bridge Network

If you prefer bridge networking:

```yaml
# Remove network_mode: host
# Add:
ports:
  - "8000:8000"  # If running web server
```

## Troubleshooting

### Issue: Vector database not persisting

**Solution**: Ensure `chroma_db/` directory exists and has proper permissions:

```bash
mkdir -p chroma_db
chmod 755 chroma_db
```

### Issue: Permission denied errors

**Solution**: Run container with user permissions:

```yaml
user: "${UID}:${GID}"
```

Then:
```bash
export UID=$(id -u)
export GID=$(id -g)
docker-compose up
```

### Issue: API keys not loaded

**Solution**: Verify `.env` file:
1. Check file exists: `ls -la .env`
2. Check format: `cat .env | grep API_KEY`
3. Restart container: `docker-compose restart`

### Issue: Out of memory

**Solution**: Increase Docker memory limit:

```bash
# In docker-compose.yml
services:
  devmate:
    mem_limit: 4g
    memswap_limit: 4g
```

### Issue: Slow embedding generation

**Solution**: The local HuggingFace embeddings download on first run. Subsequent runs are faster. To pre-download:

```bash
docker-compose run --rm devmate uv run python -c "from src.llm import get_embeddings; get_embeddings()"
```

## Monitoring

### View Logs

```bash
# Follow logs
docker-compose logs -f

# Last 100 lines
docker-compose logs --tail=100

# Specific service
docker-compose logs devmate
```

### Resource Usage

```bash
# Container stats
docker stats devmate

# Disk usage
docker system df
```

## Backup and Restore

### Backup Vector Database

```bash
# Create backup
tar -czf chroma_db_backup_$(date +%Y%m%d).tar.gz chroma_db/

# Restore backup
tar -xzf chroma_db_backup_YYYYMMDD.tar.gz
```

### Export Container

```bash
# Save image
docker save devmate:latest | gzip > devmate_image.tar.gz

# Load image
docker load < devmate_image.tar.gz
```

## Security Best Practices

1. **Never commit `.env` file** - Use `.env.example` as template
2. **Use secrets management** - For production, use Docker secrets:
   ```yaml
   secrets:
     api_key:
       file: ./secrets/api_key.txt
   ```
3. **Run as non-root** - Add user in Dockerfile:
   ```dockerfile
   RUN useradd -m -u 1000 devmate
   USER devmate
   ```
4. **Scan images** - Regularly scan for vulnerabilities:
   ```bash
   docker scan devmate:latest
   ```

## Production Deployment

For production environments:

1. Use specific version tags (not `latest`)
2. Implement health checks
3. Set up log aggregation
4. Configure automatic restarts
5. Use orchestration (Kubernetes, Docker Swarm)

Example production `docker-compose.yml`:

```yaml
version: '3.8'
services:
  devmate:
    image: devmate:1.0.0
    restart: always
    healthcheck:
      test: ["CMD", "python", "-c", "import sys; sys.exit(0)"]
      interval: 30s
      timeout: 10s
      retries: 3
    logging:
      driver: "json-file"
      options:
        max-size: "10m"
        max-file: "3"
```

## Next Steps

- Set up CI/CD pipeline for automated builds
- Configure monitoring and alerting
- Implement horizontal scaling
- Add web UI interface
