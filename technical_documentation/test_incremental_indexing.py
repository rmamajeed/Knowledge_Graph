#!/usr/bin/env python3
"""
Test script to verify incremental indexing functionality
"""

import os
import sys
import time
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from Pdf_agent.rag_tools import PDFRAGTool

def test_incremental_indexing():
    print("\n" + "="*60)
    print("TESTING INCREMENTAL INDEXING")
    print("="*60)
    
    print("\n📋 Configuration Check:")
    import yaml
    with open('config.yaml', 'r') as f:
        config = yaml.safe_load(f)
    
    print(f"  auto_index_on_startup: {config['document_config'].get('auto_index_on_startup')}")
    print(f"  incremental_indexing: {config['document_config'].get('incremental_indexing')}")
    print(f"  reindex_modified: {config['document_config'].get('reindex_modified')}")
    print(f"  track_deletions: {config['document_config'].get('track_deletions')}")
    
    print("\n🚀 Initializing RAG system...")
    print("-"*60)
    
    start_time = time.time()
    rag_tool = PDFRAGTool()
    init_time = time.time() - start_time
    
    print(f"\n⏱️ Initialization took: {init_time:.2f} seconds")
    
    print("\n📊 Indexing Status:")
    status = rag_tool.get_indexing_status()
    for key, value in status.items():
        print(f"  {key}: {value}")
    
    # Check if tracker file was created
    tracker_path = "./indexed_documents.json"
    if os.path.exists(tracker_path):
        print(f"\n✅ Document tracker created at: {tracker_path}")
        
        # Show tracker contents
        import json
        with open(tracker_path, 'r') as f:
            tracker_data = json.load(f)
        
        print(f"\n📚 Indexed Documents ({len(tracker_data.get('documents', {}))}):")
        for doc_name, info in tracker_data.get('documents', {}).items():
            print(f"  - {doc_name}")
            print(f"    Chunks: {info.get('chunks_created', 0)}")
            print(f"    Size: {info.get('size', 0)} bytes")
            print(f"    Indexed: {info.get('indexed_at', 'Unknown')}")
    
    print("\n" + "="*60)
    print("💡 INCREMENTAL INDEXING TEST RESULTS:")
    print("="*60)
    
    if init_time < 5:  # Fast initialization
        print("✅ Fast startup achieved (< 5 seconds)")
    else:
        print("⚠️ Slow startup (> 5 seconds)")
    
    if status.get('new_documents', 0) == 0:
        print("✅ No unnecessary re-indexing")
    else:
        print(f"📝 {status['new_documents']} new documents detected")
    
    print("\n🎯 Next Steps:")
    print("1. Add a new document to ./Documents folder")
    print("2. Run this script again")
    print("3. Only the new document should be indexed!")
    print("="*60)

def test_adding_new_document():
    """Test adding a new document and see if it's detected"""
    print("\n" + "="*60)
    print("TESTING NEW DOCUMENT DETECTION")
    print("="*60)
    
    # Create a test document
    test_doc_path = "./Documents/test_incremental.txt"
    
    if not os.path.exists(test_doc_path):
        print(f"\n📝 Creating test document: {test_doc_path}")
        with open(test_doc_path, 'w') as f:
            f.write("This is a test document for incremental indexing.\n")
            f.write("It should be detected as a new document.\n")
            f.write("Only this document should be indexed, not the existing ones.")
        
        print("✅ Test document created")
        print("\n🔄 Re-initializing RAG system...")
        
        start_time = time.time()
        rag_tool = PDFRAGTool()
        init_time = time.time() - start_time
        
        print(f"⏱️ Initialization with new document took: {init_time:.2f} seconds")
        
        status = rag_tool.get_indexing_status()
        print(f"\n📊 New Status:")
        print(f"  Total indexed: {status['total_indexed']}")
        print(f"  New documents: {status['new_documents']}")
        
        print("\n✅ Test complete! Check if only test_incremental.txt was indexed.")
    else:
        print(f"\n⚠️ Test document already exists: {test_doc_path}")
        print("Delete it and run again to test new document detection.")

if __name__ == "__main__":
    test_incremental_indexing()
    
    # Uncomment to test adding a new document
    # test_adding_new_document() 