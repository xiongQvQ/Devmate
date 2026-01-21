"""Script to ingest documents into the vector database."""

import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.rag.document_loader import DocumentLoader
from src.rag.vector_store import VectorStore


def main():
    """Ingest documents into vector database."""
    print("=" * 60)
    print("DevMate Document Ingestion")
    print("=" * 60)
    
    try:
        # Step 1: Load and chunk documents
        print("\n1. Loading documents...")
        loader = DocumentLoader()
        chunks = loader.load_and_chunk()
        print(f"   ✓ Loaded {len(chunks)} document chunks")
        
        # Show document sources
        sources = set(Path(chunk.metadata["source"]).name for chunk in chunks)
        print(f"   ✓ Sources: {', '.join(sources)}")
        
        # Step 2: Create vector store
        print("\n2. Creating vector store...")
        vector_store = VectorStore()
        vector_store.create_from_documents(chunks)
        print(f"   ✓ Vector store created and persisted")
        
        # Step 3: Test retrieval
        print("\n3. Testing retrieval...")
        test_query = "project guidelines"
        results = vector_store.similarity_search(test_query, k=2)
        print(f"   ✓ Test query: '{test_query}'")
        print(f"   ✓ Found {len(results)} results")
        
        if results:
            print(f"\n   Top result:")
            source = Path(results[0].metadata["source"]).name
            print(f"   - Source: {source}")
            print(f"   - Content: {results[0].page_content[:150]}...")
        
        print("\n" + "=" * 60)
        print("✓ Document ingestion completed successfully!")
        print("=" * 60)
        print("\nYou can now use the knowledge base in your agent.")
        print("Try: uv run python -m src.rag.retriever")
        
        return 0
    
    except Exception as e:
        print(f"\n✗ Error during ingestion: {e}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    sys.exit(main())
