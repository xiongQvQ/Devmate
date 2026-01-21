# Coding Standards

## Python Code Style

### General Principles

1. **Follow PEP 8** - Python's official style guide
2. **Write readable code** - Code is read more than written
3. **Keep it simple** - Avoid unnecessary complexity
4. **Document your code** - Clear docstrings and comments

### Formatting

- **Line length**: Maximum 100 characters
- **Indentation**: 4 spaces (no tabs)
- **Imports**: Group by standard library, third-party, local
- **Blank lines**: 2 between top-level definitions, 1 between methods

### Naming Conventions

```python
# Classes: PascalCase
class UserService:
    pass

# Functions and variables: snake_case
def get_user_by_id(user_id: int):
    user_name = "John"
    
# Constants: UPPER_SNAKE_CASE
MAX_RETRIES = 3
API_VERSION = "v1"

# Private members: leading underscore
def _internal_helper():
    pass
```

### Type Hints

**Always use type hints:**

```python
from typing import Optional, List, Dict

def process_users(
    users: List[Dict[str, str]],
    limit: Optional[int] = None
) -> List[str]:
    """Process a list of users."""
    return [user["name"] for user in users[:limit]]
```

### Docstrings

Use Google-style docstrings:

```python
def calculate_total(items: List[float], tax_rate: float = 0.1) -> float:
    """
    Calculate total price including tax.
    
    Args:
        items: List of item prices
        tax_rate: Tax rate as decimal (default: 0.1)
    
    Returns:
        Total price with tax applied
    
    Raises:
        ValueError: If tax_rate is negative
    """
    if tax_rate < 0:
        raise ValueError("Tax rate cannot be negative")
    
    subtotal = sum(items)
    return subtotal * (1 + tax_rate)
```

## Error Handling

### Use Specific Exceptions

```python
# Bad
try:
    result = risky_operation()
except:
    pass

# Good
try:
    result = risky_operation()
except ValueError as e:
    logger.error(f"Invalid value: {e}")
    raise
except ConnectionError as e:
    logger.error(f"Connection failed: {e}")
    return None
```

### Custom Exceptions

```python
class UserNotFoundError(Exception):
    """Raised when user cannot be found."""
    pass

class InvalidCredentialsError(Exception):
    """Raised when credentials are invalid."""
    pass
```

## Testing Standards

### Test Coverage

- **Minimum coverage**: 80%
- **Critical paths**: 100% coverage
- **Test all edge cases**

### Test Structure

```python
def test_function_name():
    # Arrange
    user = User(name="Test")
    
    # Act
    result = user.get_display_name()
    
    # Assert
    assert result == "Test"
```

### Test Naming

```python
def test_create_user_with_valid_data():
    pass

def test_create_user_with_duplicate_email_raises_error():
    pass

def test_get_user_returns_none_when_not_found():
    pass
```

### Fixtures

```python
import pytest

@pytest.fixture
def sample_user():
    return User(
        id=1,
        username="testuser",
        email="test@example.com"
    )

def test_user_email(sample_user):
    assert sample_user.email == "test@example.com"
```

## Code Organization

### File Structure

- One class per file (generally)
- Related functions can be grouped
- Keep files under 500 lines
- Use packages for large modules

### Function Length

- Keep functions under 50 lines
- Extract complex logic into helper functions
- Each function should do one thing

### Avoid Code Duplication

```python
# Bad
def get_active_users():
    return User.query.filter(User.is_active == True).all()

def get_admin_users():
    return User.query.filter(User.is_admin == True).all()

# Good
def get_users_by_attribute(attribute: str, value: bool):
    return User.query.filter(getattr(User, attribute) == value).all()

def get_active_users():
    return get_users_by_attribute("is_active", True)

def get_admin_users():
    return get_users_by_attribute("is_admin", True)
```

## Security Best Practices

1. **Never commit secrets** - Use environment variables
2. **Validate all input** - Use Pydantic models
3. **Sanitize output** - Prevent injection attacks
4. **Use parameterized queries** - Prevent SQL injection
5. **Hash passwords** - Never store plain text
6. **Use HTTPS** - Always in production

## Performance

### Avoid N+1 Queries

```python
# Bad
users = User.query.all()
for user in users:
    posts = user.posts  # N+1 query

# Good
users = User.query.options(joinedload(User.posts)).all()
```

### Use Caching

```python
from functools import lru_cache

@lru_cache(maxsize=128)
def expensive_computation(n: int) -> int:
    return sum(range(n))
```

### Async for I/O

```python
# Use async for I/O-bound operations
async def fetch_data(url: str) -> dict:
    async with httpx.AsyncClient() as client:
        response = await client.get(url)
        return response.json()
```

## Git Commit Messages

### Format

```
type(scope): subject

body

footer
```

### Types

- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation
- `style`: Formatting
- `refactor`: Code restructuring
- `test`: Adding tests
- `chore`: Maintenance

### Example

```
feat(auth): add JWT authentication

Implement JWT-based authentication system with refresh tokens.
Includes middleware for protected routes.

Closes #123
```

## Code Review Checklist

- [ ] Code follows style guide
- [ ] All tests pass
- [ ] New code has tests
- [ ] Documentation is updated
- [ ] No hardcoded values
- [ ] Error handling is appropriate
- [ ] Performance is acceptable
- [ ] Security considerations addressed
