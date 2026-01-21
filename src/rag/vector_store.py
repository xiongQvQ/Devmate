"""Vector store for RAG system using ChromaDB."""

import os
from pathlib import Path
from typing import List, Optional
from langchain_core.documents import Document
from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings

from ..config import settings
from ..llm import get_embeddings


class VectorStore:
    """ChromaDB vector store for document embeddings."""
    
    def __init__(
        self,
        collection_name: str = "devmate_docs",
        persist_directory: str = "chroma_db",
    ):
        """
        Initialize vector store.
        
        Args:
            collection_name: Name of the ChromaDB collection
            persist_directory: Directory to persist the database
        """
        self.collection_name = collection_name
        self.persist_directory = Path(persist_directory)
        self.embeddings = get_embeddings()
        self.vectorstore: Optional[Chroma] = None
    
    def create_from_documents(self, documents: List[Document]) -> Chroma:
        """
        Create vector store from documents.
        
        Args:
            documents: List of documents to index
        
        Returns:
            ChromaDB vector store
        """
        print(f"Creating vector store with {len(documents)} documents...")
        
        self.vectorstore = Chroma.from_documents(
            documents=documents,
            embedding=self.embeddings,
            collection_name=self.collection_name,
            persist_directory=str(self.persist_directory),
        )
        
        print(f"✓ Vector store created and persisted to {self.persist_directory}")
        return self.vectorstore
    
    def load(self) -> Chroma:
        """
        Load existing vector store from disk.
        
        Returns:
            ChromaDB vector store
        """
        if not self.persist_directory.exists():
            raise ValueError(
                f"Vector store not found at {self.persist_directory}. "
                "Run ingest_docs.py first to create the vector store."
            )
        
        self.vectorstore = Chroma(
            collection_name=self.collection_name,
            embedding_function=self.embeddings,
            persist_directory=str(self.persist_directory),
        )
        
        return self.vectorstore
    
    def similarity_search(
        self,
        query: str,
        k: int = 5,
    ) -> List[Document]:
        """
        Search for similar documents.
        
        Args:
            query: Search query
            k: Number of results to return
        
        Returns:
            List of similar documents
        """
        if not self.vectorstore:
            self.load()
        
        results = self.vectorstore.similarity_search(query, k=k)
        return results
    
    def similarity_search_with_score(
        self,
        query: str,
        k: int = 5,
    ) -> List[tuple[Document, float]]:
        """
        Search for similar documents with relevance scores.
        
        Args:
            query: Search query
            k: Number of results to return
        
        Returns:
            List of (document, score) tuples
        """
        if not self.vectorstore:
            self.load()
        
        results = self.vectorstore.similarity_search_with_score(query, k=k)
        return results


if __name__ == "__main__":
    """Test vector store."""
    print("Testing Vector Store...")
    
    try:
        from .document_loader import DocumentLoader
        
        # Load and chunk documents
        loader = DocumentLoader()
        chunks = loader.load_and_chunk()
        print(f"✓ Loaded {len(chunks)} document chunks")
        
        # Create vector store
        vector_store = VectorStore()
        vector_store.create_from_documents(chunks)
        print(f"✓ Vector store created")
        
        # Test search
        query = "FastAPI best practices"
        print(f"\nSearching for: '{query}'")
        
        results = vector_store.similarity_search(query, k=3)
        print(f"✓ Found {len(results)} results:")
        
        for i, doc in enumerate(results, 1):
            source = Path(doc.metadata["source"]).name
            print(f"\n{i}. Source: {source}")
            print(f"   Content: {doc.page_content[:150]}...")
        
    except Exception as e:
        print(f"✗ Error: {e}")
        import traceback
        traceback.print_exc()
