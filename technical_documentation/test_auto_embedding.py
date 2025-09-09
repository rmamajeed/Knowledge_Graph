#!/usr/bin/env python3
"""
Test script to demonstrate auto-embedding behavior
Shows how the system handles first run vs subsequent runs
"""

import os
import sys
import shutil
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from Pdf_agent.rag_tools import PDFRAGTool

def demonstrate_auto_embedding():
    print("\n" + "="*60)
    print("AUTO-EMBEDDING BEHAVIOR DEMONSTRATION")
    print("="*60)
    
    # Show current configuration
    import yaml
    with open('config.yaml', 'r') as f:
        config = yaml.safe_load(f)
    
    auto_index = config['document_config'].get('auto_index_on_startup', False)
    print(f"\n📋 Configuration:")
    print(f"   auto_index_on_startup: {auto_index}")
    print(f"   documents_path: {config['document_config']['documents_path']}")
    
    # Check if vector store exists
    persist_dir = "./chroma_db"
    exists = os.path.exists(persist_dir)
    
    print(f"\n📁 Vector Store Status:")
    print(f"   Directory exists: {exists}")
    
    if exists:
        # Check if it has documents
        try:
            from langchain_community.vectorstores import Chroma
            from langchain_google_genai import GoogleGenerativeAIEmbeddings
            
            embeddings = GoogleGenerativeAIEmbeddings(
                model="models/embedding-001",
                google_api_key=os.getenv("GOOGLE_API_KEY")
            )
            
            vectorstore = Chroma(
                persist_directory=persist_dir,
                embedding_function=embeddings,
                collection_name="pdf_documents"
            )
            
            doc_count = vectorstore._collection.count()
            print(f"   Documents in store: {doc_count} chunks")
            
            if doc_count > 0:
                print("\n⚠️ Auto-Indexing Decision: SKIP")
                print("   Reason: Vector store already contains documents")
                print("   Action: Will use existing index")
            else:
                print("\n✅ Auto-Indexing Decision: PROCEED")
                print("   Reason: Vector store is empty")
                print("   Action: Will index all documents in ./Documents")
        except Exception as e:
            print(f"   Error checking store: {e}")
            print("\n✅ Auto-Indexing Decision: PROCEED")
            print("   Reason: Cannot verify store contents")
    else:
        print("\n✅ Auto-Indexing Decision: PROCEED")
        print("   Reason: No vector store exists")
        print("   Action: Will create new store and index documents")
    
    print("\n" + "-"*60)
    print("🚀 Initializing RAG System...")
    print("-"*60)
    
    # Initialize RAG tool (this triggers auto-indexing if needed)
    rag_tool = PDFRAGTool()
    
    print("\n" + "-"*60)
    print("📊 Final Status:")
    print("-"*60)
    
    # Get statistics
    stats = rag_tool.get_statistics()
    lines = stats.split('\n')[:12]  # Show first 12 lines
    for line in lines:
        print(line)
    
    print("\n" + "="*60)
    print("💡 KEY INSIGHTS:")
    print("="*60)
    print("1. Auto-indexing only happens if vector store is empty")
    print("2. Existing documents are NOT re-indexed")
    print("3. New documents need manual indexing after startup")
    print("4. Data persists across system restarts")
    print("="*60)

def simulate_scenarios():
    """Simulate different auto-embedding scenarios"""
    print("\n" + "="*60)
    print("AUTO-EMBEDDING SCENARIOS")
    print("="*60)
    
    print("\n📚 Scenario 1: First Run (Empty Database)")
    print("-" * 40)
    print("What happens:")
    print("  1. System checks ./chroma_db - doesn't exist")
    print("  2. Auto-indexing triggers")
    print("  3. All documents in ./Documents are processed")
    print("  4. Creates embeddings and BM25 index")
    print("  5. Saves to ./chroma_db")
    
    print("\n📚 Scenario 2: Restart (Database Exists)")
    print("-" * 40)
    print("What happens:")
    print("  1. System checks ./chroma_db - exists")
    print("  2. Checks document count - has 43 chunks")
    print("  3. SKIPS auto-indexing")
    print("  4. Loads existing vector store")
    print("  5. Loads existing BM25 index")
    
    print("\n📚 Scenario 3: New Document Added")
    print("-" * 40)
    print("What happens:")
    print("  1. You add new.pdf to ./Documents")
    print("  2. System restarts")
    print("  3. Auto-indexing is SKIPPED (database not empty)")
    print("  4. new.pdf is NOT automatically indexed")
    print("  5. Must manually run: load_and_index_documents()")
    
    print("\n📚 Scenario 4: Force Re-indexing")
    print("-" * 40)
    print("What to do:")
    print("  1. Use clear_index() tool")
    print("  2. Use load_and_index_documents() tool")
    print("  OR")
    print("  1. Delete ./chroma_db folder")
    print("  2. Restart system")

if __name__ == "__main__":
    demonstrate_auto_embedding()
    print("\n")
    simulate_scenarios() 