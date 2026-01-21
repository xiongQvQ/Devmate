# Internal FastAPI Development Guidelines

## Overview

This document outlines our internal best practices and conventions for FastAPI development. All team members should follow these guidelines when building FastAPI applications.

## Project Structure

```
project/
├── app/
│   ├── __init__.py
│   ├── main.py          # FastAPI app instance
│   ├── config.py        # Configuration management
│   ├── models/          # Pydantic models
│   ├── routes/          # API route handlers
│   ├── services/        # Business logic
│   └── dependencies.py  # Dependency injection
├── tests/
├── pyproject.toml
└── README.md
```

## Configuration Management

**Always use Pydantic Settings for configuration:**

```python
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    app_name: str = "My API"
    database_url: str
    api_key: str
    
    class Config:
        env_file = ".env"

settings = Settings()
```

**Never hardcode sensitive values** - use environment variables.

## API Design

### Route Organization

- Group related endpoints in separate router files
- Use consistent naming: `users.py`, `products.py`, etc.
- Always include API versioning: `/api/v1/`

### Response Models

Always define explicit response models:

```python
from pydantic import BaseModel

class UserResponse(BaseModel):
    id: int
    username: str
    email: str
    
@app.get("/users/{user_id}", response_model=UserResponse)
async def get_user(user_id: int):
    ...
```

### Error Handling

Use HTTPException for errors:

```python
from fastapi import HTTPException, status

if not user:
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="User not found"
    )
```

## Database

### Async Database Operations

Always use async database drivers:
- PostgreSQL: `asyncpg`
- MySQL: `aiomysql`
- MongoDB: `motor`

### Connection Pooling

Use dependency injection for database sessions:

```python
async def get_db():
    async with async_session() as session:
        yield session

@app.get("/users")
async def list_users(db: AsyncSession = Depends(get_db)):
    ...
```

## Testing

### Test Structure

```
tests/
├── test_routes/
│   ├── test_users.py
│   └── test_products.py
├── test_services/
└── conftest.py
```

### Use TestClient

```python
from fastapi.testclient import TestClient

def test_read_user():
    response = client.get("/api/v1/users/1")
    assert response.status_code == 200
```

## Security

1. **Always validate input** using Pydantic models
2. **Use dependency injection** for authentication
3. **Enable CORS** only for specific origins
4. **Rate limiting** for public endpoints
5. **API keys** should be in headers, not query params

## Performance

- Use `async def` for I/O-bound operations
- Use `def` for CPU-bound operations
- Implement caching for expensive operations
- Use background tasks for non-critical operations

## Documentation

- Write clear docstrings for all endpoints
- Use FastAPI's automatic OpenAPI generation
- Include examples in response models
- Document all query parameters and headers

## Code Quality

- Follow PEP 8 style guide
- Use type hints everywhere
- Maximum line length: 100 characters
- Run `black` for formatting
- Run `mypy` for type checking
- Minimum test coverage: 80%
