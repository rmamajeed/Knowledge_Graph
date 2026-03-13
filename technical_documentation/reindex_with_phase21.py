#!/usr/bin/env python3
"""
Re-index documents with Phase 2.1 features
This will build the BM25 index and enable hybrid search
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from Pdf_agent.rag_tools import PDFRAGTool
import logging

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

def main():
    print("\n" + "="*60)
    print("Re-indexing Documents with Phase 2.1 Features")
    print("="*60)
    
    try:
        # Initialize RAG tool
        rag_tool = PDFRAGTool()
        
        print("\n📚 Starting re-indexing process...")
        print("This will:")
        print("  1. Clear existing index")
        print("  2. Process documents with table extraction")
        print("  3. Apply OCR to images (if tesseract installed)")
        print("  4. Build BM25 index for hybrid search")
        print("  5. Create enhanced vector embeddings")
        
        # Re-index with clearing existing
        result = rag_tool.load_and_index_documents(clear_existing=True)
        
        print("\n" + "="*60)
        print("Indexing Results")
        print("="*60)
        
        print(f"Status: {result['status']}")
        print(f"Message: {result['message']}")
        print(f"Documents indexed: {result.get('documents_indexed', 0)}")
        print(f"Total chunks created: {result.get('total_chunks', 0)}")
        
        if 'features_used' in result:
            print("\nFeatures enabled:")
            for feature, enabled in result['features_used'].items():
                status = "✅" if enabled else "❌"
                print(f"  {status} {feature}")
        
        # Verify BM25 index
        if rag_tool.bm25_index is not None:
            print(f"\n✅ BM25 index created with {len(rag_tool.bm25_documents)} documents")
        else:
            print("\n⚠️  BM25 index not created")
        
        # Test hybrid search
        print("\n" + "="*60)
        print("Testing Hybrid Search")
        print("="*60)
        
        test_query = "financial performance revenue"
        print(f"\nSearching for: '{test_query}'")
        
        # Test hybrid mode
        rag_tool.config['search_config']['search_mode'] = 'hybrid'
        results = rag_tool.search_documents(test_query, k=2)
        
        if "No relevant documents found" in results:
            print("❌ No results found - check if documents are properly indexed")
        else:
            print("✅ Hybrid search is working!")
            print(f"Preview: {results[:200]}...")
        
        print("\n🎉 Re-indexing complete! Your RAG system now has:")
        print("  • Table extraction capability")
        print("  • Image processing support")
        print("  • Hybrid search (semantic + keyword)")
        print("  • BM25 index for better keyword matching")
        
        return True
        
    except Exception as e:
        print(f"\n❌ Error during re-indexing: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1) 