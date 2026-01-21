"""Configuration management for DevMate using Pydantic Settings."""

from typing import Optional
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore"
    )
    
    # AI Model Configuration
    model_provider: str = Field(
        default="modelscope",
        description="Model provider (modelscope, openai, deepseek, etc.)"
    )
    ai_base_url: str = Field(
        ...,
        description="Base URL for the AI model API"
    )
    api_key: str = Field(
        ...,
        description="API key for authentication"
    )
    model_name: str = Field(
        ...,
        description="Main LLM model name (must be configurable, no hardcoded defaults)"
    )
    embedding_model_name: str = Field(
        ...,
        description="Embedding model name for RAG"
    )
    
    # Optional model parameters
    temperature: float = Field(
        default=0.7,
        description="Temperature for LLM responses"
    )
    max_tokens: int = Field(
        default=4000,
        description="Maximum tokens for LLM responses"
    )
    
    # Tavily Search Configuration
    tavily_api_key: str = Field(
        ...,
        description="Tavily API key for web search"
    )
    
    # LangSmith Observability Configuration
    langchain_tracing_v2: bool = Field(
        default=False,
        description="Enable LangSmith tracing"
    )
    langchain_api_key: Optional[str] = Field(
        default=None,
        description="LangSmith API key"
    )
    langchain_project: str = Field(
        default="devmate",
        description="LangSmith project name"
    )
    
    def __repr__(self) -> str:
        """Safe representation that doesn't expose API keys."""
        return (
            f"Settings("
            f"model_provider='{self.model_provider}', "
            f"ai_base_url='{self.ai_base_url}', "
            f"model_name='{self.model_name}', "
            f"embedding_model_name='{self.embedding_model_name}', "
            f"langchain_tracing_v2={self.langchain_tracing_v2}"
            f")"
        )


# Global settings instance
# This will raise validation errors if required env vars are missing
settings = Settings()


if __name__ == "__main__":
    """Test configuration loading."""
    print("Configuration loaded successfully!")
    print(settings)
