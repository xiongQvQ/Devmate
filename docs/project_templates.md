# Project Templates

## Python Web API Template

### Basic FastAPI Project

```
my-api/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── config.py
│   ├── models/
│   │   ├── __init__.py
│   │   └── user.py
│   ├── routes/
│   │   ├── __init__.py
│   │   └── users.py
│   ├── services/
│   │   ├── __init__.py
│   │   └── user_service.py
│   └── database.py
├── tests/
│   ├── __init__.py
│   └── test_users.py
├── .env.example
├── .gitignore
├── pyproject.toml
├── Dockerfile
├── docker-compose.yml
└── README.md
```

### Minimal main.py

```python
from fastapi import FastAPI
from app.config import settings
from app.routes import users

app = FastAPI(title=settings.app_name)

app.include_router(users.router, prefix="/api/v1")

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
```

## Python CLI Tool Template

```
my-cli/
├── src/
│   ├── __init__.py
│   ├── cli.py
│   ├── commands/
│   │   ├── __init__.py
│   │   ├── init.py
│   │   └── run.py
│   └── utils/
├── tests/
├── pyproject.toml
└── README.md
```

### Using Typer for CLI

```python
import typer

app = typer.Typer()

@app.command()
def init(name: str):
    """Initialize a new project."""
    typer.echo(f"Initializing {name}...")

if __name__ == "__main__":
    app()
```

## Data Science Project Template

```
ml-project/
├── data/
│   ├── raw/
│   ├── processed/
│   └── external/
├── notebooks/
│   └── exploration.ipynb
├── src/
│   ├── data/
│   │   └── make_dataset.py
│   ├── features/
│   │   └── build_features.py
│   ├── models/
│   │   ├── train_model.py
│   │   └── predict_model.py
│   └── visualization/
├── models/
├── reports/
├── requirements.txt
└── README.md
```

## Docker Configuration

### Dockerfile for FastAPI

```dockerfile
FROM python:3.13-slim

WORKDIR /app

# Install uv
RUN pip install uv

# Copy dependency files
COPY pyproject.toml ./

# Install dependencies
RUN uv sync --no-dev

# Copy application
COPY app/ ./app/

# Run application
CMD ["uv", "run", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### docker-compose.yml

```yaml
version: '3.8'

services:
  api:
    build: .
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=postgresql://user:pass@db:5432/mydb
    depends_on:
      - db
  
  db:
    image: postgres:15
    environment:
      - POSTGRES_USER=user
      - POSTGRES_PASSWORD=pass
      - POSTGRES_DB=mydb
    volumes:
      - postgres_data:/var/lib/postgresql/data

volumes:
  postgres_data:
```

## Testing Templates

### pytest conftest.py

```python
import pytest
from fastapi.testclient import TestClient
from app.main import app

@pytest.fixture
def client():
    return TestClient(app)

@pytest.fixture
def test_db():
    # Setup test database
    yield db
    # Teardown
```

### Basic test file

```python
def test_create_user(client):
    response = client.post(
        "/api/v1/users",
        json={"username": "test", "email": "test@example.com"}
    )
    assert response.status_code == 201
    assert response.json()["username"] == "test"
```

## Environment Files

### .env.example

```bash
# Application
APP_NAME=My API
DEBUG=false

# Database
DATABASE_URL=postgresql://user:pass@localhost:5432/mydb

# API Keys
API_KEY=your-api-key-here
SECRET_KEY=your-secret-key-here

# External Services
REDIS_URL=redis://localhost:6379
```

## README Template

```markdown
# Project Name

Brief description of what this project does.

## Features

- Feature 1
- Feature 2

## Installation

\`\`\`bash
uv sync
\`\`\`

## Usage

\`\`\`bash
uv run python main.py
\`\`\`

## Testing

\`\`\`bash
uv run pytest
\`\`\`

## License

MIT
```
