#!/usr/bin/env python3
"""
Test Java-free table extraction using PyMuPDF
No Java installation required!
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from Pdf_agent.enhanced_document_processor import EnhancedDocumentProcessor
import yaml

def test_pymupdf_table_extraction():
    print("\n" + "="*60)
    print("Testing Java-Free Table Extraction with PyMuPDF")
    print("="*60)
    
    # Load config
    with open('config.yaml', 'r') as f:
        config = yaml.safe_load(f)
    
    # Initialize processor
    processor = EnhancedDocumentProcessor(config)
    
    # Test with the PDF that has tables
    pdf_path = "Documents/test_table_document.pdf"
    
    if os.path.exists(pdf_path):
        print(f"\n📄 Processing: {pdf_path}")
        print("-" * 40)
        
        # Extract tables
        tables = processor._extract_tables_from_pdf(pdf_path)
        
        if tables:
            print(f"✅ Successfully extracted {len(tables)} tables WITHOUT Java!")
            
            for table in tables:
                print(f"\n📊 Table {table['table_index'] + 1} (Page {table.get('page', 'N/A')}):")
                print(f"   - Rows: {table['rows']}")
                print(f"   - Columns: {table['columns']}")
                print("\n   Preview:")
                print("-" * 40)
                # Show first few lines of the table
                lines = table['content'].split('\n')[:5]
                for line in lines:
                    print(f"   {line}")
                if len(table['content'].split('\n')) > 5:
                    print("   ...")
        else:
            print("⚠️ No tables found in the document")
    else:
        print(f"❌ Test PDF not found: {pdf_path}")
    
    # Also test with Ford earnings PDF
    ford_pdf = "Documents/Ford-Q4-2024-Earnings-Press-Release-1.pdf"
    
    if os.path.exists(ford_pdf):
        print(f"\n\n📄 Processing: {ford_pdf}")
        print("-" * 40)
        
        tables = processor._extract_tables_from_pdf(ford_pdf)
        
        if tables:
            print(f"✅ Found {len(tables)} tables in Ford earnings report")
            print("   (Financial data, metrics, etc.)")
        else:
            print("📝 No formal tables found - document may use text-based formatting")
    
    print("\n" + "="*60)
    print("✨ Benefits of PyMuPDF Table Extraction:")
    print("  ✅ No Java installation required")
    print("  ✅ Pure Python solution")
    print("  ✅ Built-in table detection")
    print("  ✅ Fallback text-based extraction")
    print("  ✅ Already installed (PyMuPDF)")
    print("="*60)

if __name__ == "__main__":
    test_pymupdf_table_extraction() 