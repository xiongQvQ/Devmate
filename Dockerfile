# Dockerfile for DevMate
FROM python:3.13-slim

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    git \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Install uv
RUN curl -LsSf https://astral.sh/uv/install.sh | sh
ENV PATH="/root/.cargo/bin:$PATH"

# Copy project files
COPY pyproject.toml ./
COPY src/ ./src/
COPY main.py ./
COPY scripts/ ./scripts/
COPY docs/ ./docs/

# Install dependencies
RUN uv sync --no-dev

# Create directory for vector database
RUN mkdir -p /app/chroma_db

# Set environment variables
ENV PYTHONUNBUFFERED=1

# Default command
CMD ["uv", "run", "python", "main.py"]
