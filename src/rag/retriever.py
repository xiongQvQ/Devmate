"""Retriever for RAG system."""

from pathlib import Path
from typing import List, Dict, Any
from langchain_core.documents import Document

from .vector_store import VectorStore


class KnowledgeBaseRetriever:
    """Retriever for searching the knowledge base."""
    
    def __init__(self):
        """Initialize retriever with vector store."""
        self.vector_store = VectorStore()
        try:
            self.vector_store.load()
        except ValueError as e:
            print(f"Warning: {e}")
            print("Vector store not initialized. Run 'uv run python scripts/ingest_docs.py' first.")
    
    def search(self, query: str, k: int = 5) -> str:
        """
        Search knowledge base and return formatted results.
        
        Args:
            query: Search query
            k: Number of results to return
        
        Returns:
            Formatted search results as string
        """
        try:
            results = self.vector_store.similarity_search_with_score(query, k=k)
            
            if not results:
                return f"No relevant information found for: {query}"
            
            # Format results
            output = f"Knowledge Base Results for: {query}\n\n"
            
            for i, (doc, score) in enumerate(results, 1):
                source = Path(doc.metadata["source"]).name
                output += f"{i}. Source: {source} (Relevance: {1-score:.2f})\n"
                output += f"   {doc.page_content}\n\n"
            
            return output
        
        except Exception as e:
            return f"Error searching knowledge base: {str(e)}"
    
    def get_relevant_docs(self, query: str, k: int = 5) -> List[Document]:
        """
        Get relevant documents without formatting.
        
        Args:
            query: Search query
            k: Number of results to return
        
        Returns:
            List of relevant documents
        """
        return self.vector_store.similarity_search(query, k=k)


def search_knowledge_base(query: str, k: int = 5) -> str:
    """
    Search the knowledge base for relevant information.
    
    This is the main function to be used by the agent.
    
    Args:
        query: Search query
        k: Number of results to return
    
    Returns:
        Formatted search results
    """
    retriever = KnowledgeBaseRetriever()
    return retriever.search(query, k=k)


if __name__ == "__main__":
    """Test retriever."""
    print("Testing Knowledge Base Retriever...")
    
    try:
        retriever = KnowledgeBaseRetriever()
        print("✓ Retriever initialized")
        
        # Test queries
        queries = [
            "FastAPI project structure",
            "Python coding standards",
            "project templates",
        ]
        
        for query in queries:
            print(f"\n{'='*60}")
            print(f"Query: {query}")
            print('='*60)
            
            results = retriever.search(query, k=2)
            print(results)
        
    except Exception as e:
        print(f"✗ Error: {e}")
        import traceback
        traceback.print_exc()
