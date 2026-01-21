"""Document loader for RAG system."""

import os
from pathlib import Path
from typing import List
from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document


class DocumentLoader:
    """Load and chunk documents from the docs directory."""
    
    def __init__(
        self,
        docs_path: str = "docs",
        chunk_size: int = 1000,
        chunk_overlap: int = 200,
    ):
        """
        Initialize document loader.
        
        Args:
            docs_path: Path to documents directory
            chunk_size: Size of text chunks
            chunk_overlap: Overlap between chunks
        """
        self.docs_path = Path(docs_path)
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        
        # Text splitter for chunking
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            length_function=len,
            separators=["\n\n", "\n", " ", ""],
        )
    
    def load_documents(self) -> List[Document]:
        """
        Load all documents from the docs directory.
        
        Returns:
            List of Document objects
        """
        if not self.docs_path.exists():
            raise ValueError(f"Documents path does not exist: {self.docs_path}")
        
        # Load markdown and text files
        loader = DirectoryLoader(
            str(self.docs_path),
            glob="**/*.md",
            loader_cls=TextLoader,
            loader_kwargs={"encoding": "utf-8"},
        )
        
        documents = loader.load()
        
        if not documents:
            raise ValueError(f"No documents found in {self.docs_path}")
        
        return documents
    
    def chunk_documents(self, documents: List[Document]) -> List[Document]:
        """
        Split documents into chunks.
        
        Args:
            documents: List of documents to chunk
        
        Returns:
            List of chunked documents
        """
        chunks = self.text_splitter.split_documents(documents)
        
        # Add chunk metadata
        for i, chunk in enumerate(chunks):
            chunk.metadata["chunk_id"] = i
        
        return chunks
    
    def load_and_chunk(self) -> List[Document]:
        """
        Load documents and split into chunks.
        
        Returns:
            List of chunked documents
        """
        documents = self.load_documents()
        chunks = self.chunk_documents(documents)
        return chunks


if __name__ == "__main__":
    """Test document loader."""
    print("Testing Document Loader...")
    
    try:
        loader = DocumentLoader()
        print(f"✓ Document loader initialized")
        print(f"  Docs path: {loader.docs_path}")
        print(f"  Chunk size: {loader.chunk_size}")
        print(f"  Chunk overlap: {loader.chunk_overlap}")
        
        # Load documents
        documents = loader.load_documents()
        print(f"\n✓ Loaded {len(documents)} documents:")
        for doc in documents:
            source = doc.metadata.get("source", "unknown")
            print(f"  - {Path(source).name}: {len(doc.page_content)} characters")
        
        # Chunk documents
        chunks = loader.chunk_documents(documents)
        print(f"\n✓ Created {len(chunks)} chunks")
        
        # Show sample chunk
        if chunks:
            sample = chunks[0]
            print(f"\nSample chunk:")
            print(f"  Source: {Path(sample.metadata['source']).name}")
            print(f"  Chunk ID: {sample.metadata['chunk_id']}")
            print(f"  Content preview: {sample.page_content[:200]}...")
        
    except Exception as e:
        print(f"✗ Error: {e}")
        import traceback
        traceback.print_exc()
