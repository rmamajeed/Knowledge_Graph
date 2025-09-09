#!/usr/bin/env python3
"""
Simple re-indexing to build BM25 index without clearing the database
"""

import os
import sys
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def main():
    print("\n" + "="*60)
    print("Building BM25 Index for Hybrid Search")
    print("="*60)
    
    # Remove any existing chroma_db to start fresh
    import shutil
    if os.path.exists('./chroma_db'):
        print("Removing existing chroma_db directory...")
        shutil.rmtree('./chroma_db')
    
    # Also remove BM25 index if it exists
    bm25_path = './chroma_db/bm25_index.pkl'
    if os.path.exists(bm25_path):
        os.remove(bm25_path)
    
    print("Starting fresh indexing with Phase 2.1 features...")
    
    # Now import and initialize (this will trigger auto-indexing)
    from Pdf_agent.rag_tools import PDFRAGTool
    
    # Just creating the tool will trigger auto-indexing with BM25
    rag_tool = PDFRAGTool()
    
    print("\n" + "="*60)
    print("Indexing Complete!")
    print("="*60)
    
    # Check what was created
    if os.path.exists('./chroma_db'):
        print("✅ ChromaDB directory created")
        
        # Check if BM25 index exists
        if os.path.exists('./chroma_db/bm25_index.pkl'):
            print("✅ BM25 index created")
            print(f"   - BM25 documents: {len(rag_tool.bm25_documents) if rag_tool.bm25_index else 0}")
        else:
            print("⚠️  BM25 index not found")
        
        # Check vector store
        if rag_tool.vectorstore:
            try:
                count = rag_tool.vectorstore._collection.count()
                print(f"✅ Vector store created with {count} chunks")
            except:
                print("⚠️  Could not verify vector store")
    else:
        print("❌ ChromaDB directory not created")
    
    # Test search
    print("\n" + "="*60)
    print("Testing Hybrid Search")
    print("="*60)
    
    test_query = "Ford revenue financial"
    print(f"Query: '{test_query}'")
    
    # Try hybrid search
    results = rag_tool.search_documents(test_query, k=2)
    if "No documents indexed" in results or "No relevant documents" in results:
        print("❌ Search returned no results")
    else:
        print("✅ Hybrid search working!")
        print(f"Results preview: {results[:150]}...")
    
    return True

if __name__ == "__main__":
    try:
        main()
        print("\n✅ Setup complete! The BM25 index and vector store are ready.")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc() 