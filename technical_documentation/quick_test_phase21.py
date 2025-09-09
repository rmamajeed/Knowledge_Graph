#!/usr/bin/env python3
"""
Quick test script to verify Phase 2.1 features
Run this to ensure all systems are working correctly
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from Pdf_agent.rag_tools import PDFRAGTool
import json

def test_phase21_features():
    print("\n" + "="*60)
    print("PHASE 2.1 FEATURE TEST")
    print("="*60)
    
    # Initialize the RAG tool
    print("\n1️⃣ Initializing RAG System...")
    rag = PDFRAGTool()
    
    # Test 1: Check indexed documents
    print("\n2️⃣ Testing Document Statistics...")
    stats = rag.get_statistics()
    print(f"   {stats}")
    
    # Test 2: Hybrid Search (keyword-heavy)
    print("\n3️⃣ Testing Hybrid Search (Keyword)...")
    results = rag.search_documents("Q4 2024 earnings Ford revenue")
    print(f"   Found {len(results.split('---'))-1} results")
    
    # Test 3: Hybrid Search (semantic)
    print("\n4️⃣ Testing Hybrid Search (Semantic)...")
    results = rag.search_documents("future growth strategy profitability")
    print(f"   Found {len(results.split('---'))-1} results")
    
    # Test 4: Check for table content
    print("\n5️⃣ Testing Table Extraction...")
    results = rag.search_documents("table financial metrics quarterly")
    if "Table" in results or "table" in results:
        print("   ✅ Table content found in search results")
    else:
        print("   ⚠️ No table content found (check if test PDFs have tables)")
    
    # Test 5: Check for OCR content
    print("\n6️⃣ Testing OCR Content...")
    results = rag.search_documents("OCR test image text extracted")
    if "ocr_test" in results.lower() or "extracted" in results.lower():
        print("   ✅ OCR content found in search results")
    else:
        print("   ⚠️ No OCR content found (check if test images are indexed)")
    
    # Test 6: Check document tracker
    print("\n7️⃣ Testing Document Tracker...")
    if os.path.exists("indexed_documents.json"):
        with open("indexed_documents.json", 'r') as f:
            tracker = json.load(f)
        doc_count = len(tracker.get('documents', {}))
        print(f"   ✅ Tracking {doc_count} documents")
        print("   Recent documents:")
        for doc_name in list(tracker.get('documents', {}).keys())[-3:]:
            print(f"     - {doc_name}")
    else:
        print("   ⚠️ Document tracker not found")
    
    # Test 7: Check BM25 index
    print("\n8️⃣ Testing BM25 Index...")
    if os.path.exists("chroma_db/bm25_index.pkl"):
        print("   ✅ BM25 index exists for keyword search")
    else:
        print("   ⚠️ BM25 index not found")
    
    # Test 8: Test incremental indexing flag
    print("\n9️⃣ Testing Incremental Indexing Config...")
    import yaml
    with open('config.yaml', 'r') as f:
        config = yaml.safe_load(f)
    if config['document_config'].get('incremental_indexing'):
        print("   ✅ Incremental indexing ENABLED")
    else:
        print("   ⚠️ Incremental indexing DISABLED")
    
    # Summary
    print("\n" + "="*60)
    print("TEST SUMMARY")
    print("="*60)
    print("\n✅ Core Features Working:")
    print("  • RAG system initialized")
    print("  • Document search functional")
    print("  • Statistics available")
    print("  • Configuration loaded")
    
    print("\n🔍 Features to Verify Manually:")
    print("  • Add a new document and restart to test incremental indexing")
    print("  • Query specific table data from PDFs")
    print("  • Test OCR on new images")
    print("  • Clear and rebuild index")
    
    print("\n💡 Next Steps:")
    print("  1. Open http://127.0.0.1:8000 in your browser")
    print("  2. Use the test prompts from Test_Prompts_Phase2.1.md")
    print("  3. Monitor terminal for processing logs")
    print("="*60)

if __name__ == "__main__":
    test_phase21_features() 