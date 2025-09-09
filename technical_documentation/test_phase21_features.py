#!/usr/bin/env python3
"""
Test Phase 2.1 Features with newly created test documents
Tests:
1. Table extraction from PDFs
2. OCR text extraction from images
3. Hybrid search capabilities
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

def test_phase21_features():
    print("\n" + "="*60)
    print("Testing Phase 2.1 Features")
    print("="*60)
    
    try:
        # Initialize RAG tool
        rag_tool = PDFRAGTool()
        
        # First, clear and re-index to include new documents
        print("\n📚 Re-indexing documents with Phase 2.1 features...")
        print("This will process:")
        print("  • PDFs with table extraction")
        print("  • Images with OCR")
        print("  • Build BM25 index for hybrid search")
        
        result = rag_tool.clear_index()
        print(f"\n{result}")
        
        result = rag_tool.load_and_index_documents()
        if isinstance(result, dict):
            print(f"\nIndexing result: Indexed {result.get('total_chunks', 'N/A')} chunks from {result.get('total_documents', 'N/A')} documents")
        else:
            print(f"\nIndexing result: {result}")
        
        # Test 1: Search for table data from PDF
        print("\n" + "-"*60)
        print("TEST 1: Table Extraction from PDF")
        print("-"*60)
        
        queries = [
            "What regions are mentioned in the revenue table?",
            "North America revenue Q1 2025",
            "Product performance metrics",
            "Electric Vehicles units sold"
        ]
        
        for query in queries:
            print(f"\n🔍 Query: '{query}'")
            results = rag_tool.search_documents(query, k=3)
            print(results[:500] + "..." if len(results) > 500 else results)
        
        # Test 2: OCR Text Extraction from Images
        print("\n" + "-"*60)
        print("TEST 2: OCR Text Extraction from Images")
        print("-"*60)
        
        ocr_queries = [
            "TechCorp Annual Meeting",
            "50M budget R&D expansion",
            "Revenue 875.5 million",
            "Sales Report Screenshot"
        ]
        
        for query in ocr_queries:
            print(f"\n🔍 Query: '{query}'")
            results = rag_tool.search_documents(query, k=3)
            print(results[:500] + "..." if len(results) > 500 else results)
        
        # Test 3: Hybrid Search (Semantic + Keyword)
        print("\n" + "-"*60)
        print("TEST 3: Hybrid Search Capabilities")
        print("-"*60)
        
        # Test with specific terms that benefit from keyword search
        hybrid_queries = [
            "Q1 2024",  # Specific term
            "financial performance",  # Semantic concept
            "$520.3",  # Exact number
            "growth strategy"  # General concept
        ]
        
        for query in hybrid_queries:
            print(f"\n🔍 Query: '{query}'")
            results = rag_tool.search_documents(query, k=3)
            print(results[:500] + "..." if len(results) > 500 else results)
        
        # Get statistics
        print("\n" + "-"*60)
        print("DOCUMENT STATISTICS")
        print("-"*60)
        stats = rag_tool.get_statistics()
        print(stats)
        
        print("\n" + "="*60)
        print("✅ Phase 2.1 Feature Testing Complete!")
        print("="*60)
        
    except Exception as e:
        print(f"\n❌ Error during testing: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_phase21_features() 