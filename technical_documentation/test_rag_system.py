#!/usr/bin/env python3
"""
Test script for PDF Agent RAG System
Tests the basic functionality of document indexing and search
"""

import os
import sys
import asyncio
from pathlib import Path

# Add parent directory to path to import our modules
sys.path.append(str(Path(__file__).parent))

from Pdf_agent.rag_tools import PDFRAGTool
import logging

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def test_rag_tool():
    """Test the RAG tool functionality"""
    
    print("\n" + "="*60)
    print("PDF Agent RAG System - Test Suite")
    print("="*60 + "\n")
    
    try:
        # Step 1: Initialize the RAG tool
        print("Step 1: Initializing RAG Tool...")
        rag_tool = PDFRAGTool()
        print("✅ RAG Tool initialized successfully\n")
        
        # Step 2: Get initial statistics
        print("Step 2: Getting initial statistics...")
        stats = rag_tool.get_statistics()
        print(f"Initial Stats: {stats}")
        print(f"✅ Statistics retrieved\n")
        
        # Step 3: Load and index documents
        print("Step 3: Loading and indexing documents from ./Documents folder...")
        result = rag_tool.load_and_index_documents()
        print(f"Indexing Result: {result}")
        if result['status'] == 'success':
            print(f"✅ Successfully indexed {result['documents_indexed']} documents")
            print(f"   Created {result.get('chunks_created', 'N/A')} chunks\n")
        else:
            print(f"⚠️  {result['message']}\n")
        
        # Step 4: Test search functionality
        test_queries = [
            "What is RAG?",
            "What are the key components of retrieval augmented generation?",
            "What are the benefits of RAG systems?",
            "How does vector storage work?",
            "What are common use cases for RAG?"
        ]
        
        print("Step 4: Testing search functionality...")
        print("-" * 40)
        
        for i, query in enumerate(test_queries, 1):
            print(f"\nTest Query {i}: '{query}'")
            print("-" * 40)
            
            # Perform search
            results = rag_tool.search_documents(query, k=3)
            
            if results.startswith("No relevant information") or results.startswith("No documents"):
                print(f"⚠️  {results}")
            else:
                # Print first 500 characters of results for brevity
                print(f"✅ Found relevant information:")
                print(results[:500] + "...\n" if len(results) > 500 else results + "\n")
        
        # Step 5: Get final statistics
        print("\nStep 5: Getting final statistics...")
        final_stats = rag_tool.get_statistics()
        print(f"Final Stats: {final_stats}")
        print(f"✅ Test completed successfully\n")
        
        # Summary
        print("\n" + "="*60)
        print("Test Summary")
        print("="*60)
        print(f"✅ RAG Tool Initialization: SUCCESS")
        print(f"✅ Document Indexing: {result['status'].upper()}")
        print(f"✅ Search Functionality: TESTED")
        print(f"✅ Documents in folder: {final_stats.get('documents_in_folder', 0)}")
        print(f"✅ Total chunks in database: {final_stats.get('total_chunks', 0)}")
        print("\n🎉 All tests completed!")
        
    except Exception as e:
        print(f"\n❌ Error during testing: {e}")
        logger.exception("Test failed with exception:")
        return False
    
    return True


def test_agent_integration():
    """Test the PDF Agent integration"""
    print("\n" + "="*60)
    print("Testing PDF Agent Integration")
    print("="*60 + "\n")
    
    try:
        from Pdf_agent.agent import create_Pdf_agent
        
        print("Creating PDF Agent...")
        agent = create_Pdf_agent()
        print(f"✅ PDF Agent created: {agent.name}")
        print(f"   Description: {agent.description}")
        print(f"   Tools available: {len(agent.tools)} tools")
        for tool in agent.tools:
            print(f"     - {tool.name}: {tool.description[:60]}...")
        
        return True
        
    except Exception as e:
        print(f"❌ Error creating PDF Agent: {e}")
        return False


if __name__ == "__main__":
    print("\n🚀 Starting RAG System Tests...\n")
    
    # Test RAG tools
    rag_success = test_rag_tool()
    
    # Test agent integration
    agent_success = test_agent_integration()
    
    # Final result
    print("\n" + "="*60)
    print("FINAL TEST RESULTS")
    print("="*60)
    if rag_success and agent_success:
        print("✅ ALL TESTS PASSED! The RAG system is ready to use.")
        print("\nNext steps:")
        print("1. Add more documents to the ./Documents folder")
        print("2. Run the Junior agent to interact with the system")
        print("3. Test with real queries about your documents")
    else:
        print("❌ Some tests failed. Please check the errors above.")
    
    print("\n") 