"""LLM utilities using LiteLLM for multi-provider support."""

from typing import Optional
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from .config import settings


def get_llm(
    model_name: Optional[str] = None,
    temperature: Optional[float] = None,
    max_tokens: Optional[int] = None,
) -> ChatOpenAI:
    """
    Get LLM instance using LiteLLM for multi-provider support.
    
    LiteLLM allows using the ChatOpenAI interface with any provider
    by setting the base_url and api_key appropriately.
    
    Args:
        model_name: Model name override (uses settings.model_name if not provided)
        temperature: Temperature override (uses settings.temperature if not provided)
        max_tokens: Max tokens override (uses settings.max_tokens if not provided)
    
    Returns:
        ChatOpenAI instance configured for the specified provider
    """
    return ChatOpenAI(
        model=model_name or settings.model_name,
        api_key=settings.api_key,
        base_url=settings.ai_base_url,
        temperature=temperature or settings.temperature,
        max_tokens=max_tokens or settings.max_tokens,
    )


def get_embeddings(
    model_name: Optional[str] = None,
) -> any:
    """
    Get embeddings instance with fallback to local models.
    
    Tries to use API-based embeddings first, falls back to local
    HuggingFace embeddings if API fails or model is not supported.
    
    Args:
        model_name: Embedding model name override (uses settings.embedding_model_name if not provided)
    
    Returns:
        Embeddings instance (OpenAIEmbeddings or HuggingFaceEmbeddings)
    """
    model = model_name or settings.embedding_model_name
    
    # Try API-based embeddings first (for OpenAI-compatible APIs)
    if settings.model_provider in ["openai", "deepseek"]:
        try:
            return OpenAIEmbeddings(
                model=model,
                api_key=settings.api_key,
                base_url=settings.ai_base_url,
            )
        except Exception as e:
            print(f"Warning: API embeddings failed ({e}), falling back to local model")
    
    # Fallback to local HuggingFace embeddings
    print(f"Using local HuggingFace embeddings model")
    from langchain_community.embeddings import HuggingFaceEmbeddings
    
    # Use a good multilingual model as default
    local_model = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
    
    return HuggingFaceEmbeddings(
        model_name=local_model,
        model_kwargs={'device': 'cpu'},
        encode_kwargs={'normalize_embeddings': True}
    )


if __name__ == "__main__":
    """Test LLM initialization."""
    print("Testing LLM initialization...")
    print(f"Provider: {settings.model_provider}")
    print(f"Base URL: {settings.ai_base_url}")
    print(f"Model: {settings.model_name}")
    print(f"Embedding Model: {settings.embedding_model_name}")
    
    try:
        llm = get_llm()
        print(f"✓ LLM initialized: {llm}")
        
        embeddings = get_embeddings()
        print(f"✓ Embeddings initialized: {embeddings}")
    except Exception as e:
        print(f"✗ Error: {e}")
        print("Make sure to set up your .env file with valid credentials")
