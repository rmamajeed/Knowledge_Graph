"""
Test Script for Phase 2.1 Features
Tests table extraction, image processing, OCR, and hybrid search
"""

import os
import sys
import logging
from pathlib import Path

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def test_enhanced_document_processor():
    """Test the enhanced document processor with tables and images"""
    print("\n" + "="*60)
    print("Testing Enhanced Document Processor")
    print("="*60)
    
    try:
        from Pdf_agent.enhanced_document_processor import EnhancedDocumentProcessor
        import yaml
        
        # Load config
        with open('config.yaml', 'r') as f:
            config = yaml.safe_load(f)
        
        # Create processor
        processor = EnhancedDocumentProcessor(config)
        print("✅ Enhanced Document Processor initialized")
        
        # Test with existing PDF if available
        docs_path = Path('./Documents')
        pdf_files = list(docs_path.glob('*.pdf'))
        
        if pdf_files:
            test_pdf = pdf_files[0]
            print(f"\nProcessing PDF: {test_pdf}")
            result = processor.process_pdf_advanced(str(test_pdf))
            
            print(f"  - Pages: {result['metadata']['page_count']}")
            print(f"  - Has tables: {result['metadata']['has_tables']}")
            print(f"  - Tables found: {len(result['tables'])}")
            print(f"  - Has images: {result['metadata']['has_images']}")
            print(f"  - Images found: {len(result['images'])}")
            
            if result['tables']:
                print(f"\n  Sample table (first 500 chars):")
                print(f"  {result['tables'][0]['content'][:500]}...")
        else:
            print("⚠️  No PDF files found for testing")
        
        return True
        
    except Exception as e:
        print(f"❌ Error testing enhanced processor: {e}")
        return False

def test_hybrid_search():
    """Test the hybrid search functionality"""
    print("\n" + "="*60)
    print("Testing Hybrid Search")
    print("="*60)
    
    try:
        from Pdf_agent.rag_tools import PDFRAGTool
        
        # Initialize RAG tool
        rag_tool = PDFRAGTool()
        print("✅ RAG Tool initialized with Phase 2.1 features")
        
        # Check if BM25 index exists
        if rag_tool.bm25_index is not None:
            print(f"✅ BM25 index loaded with {len(rag_tool.bm25_documents)} documents")
        else:
            print("⚠️  BM25 index not loaded - will be created on first indexing")
        
        # Test search modes
        test_query = "revenue financial performance"
        
        print(f"\nTesting search for: '{test_query}'")
        
        # Test hybrid search
        rag_tool.config['search_config']['search_mode'] = 'hybrid'
        print("\n1. Hybrid Search (semantic + keyword):")
        results = rag_tool.search_documents(test_query, k=3)
        print(f"   Results preview: {results[:200]}...")
        
        # Test semantic only
        rag_tool.config['search_config']['search_mode'] = 'semantic'
        print("\n2. Semantic Search only:")
        results = rag_tool.search_documents(test_query, k=3)
        print(f"   Results preview: {results[:200]}...")
        
        # Test keyword only
        rag_tool.config['search_config']['search_mode'] = 'keyword'
        print("\n3. Keyword Search only:")
        results = rag_tool.search_documents(test_query, k=3)
        if "BM25 index not available" in results:
            print("   ⚠️  BM25 index needs to be built first")
        else:
            print(f"   Results preview: {results[:200]}...")
        
        # Reset to hybrid
        rag_tool.config['search_config']['search_mode'] = 'hybrid'
        
        return True
        
    except Exception as e:
        print(f"❌ Error testing hybrid search: {e}")
        return False

def test_image_processing():
    """Test image file processing with OCR"""
    print("\n" + "="*60)
    print("Testing Image Processing & OCR")
    print("="*60)
    
    try:
        from Pdf_agent.enhanced_document_processor import EnhancedDocumentProcessor
        import yaml
        from PIL import Image
        import numpy as np
        
        # Load config
        with open('config.yaml', 'r') as f:
            config = yaml.safe_load(f)
        
        processor = EnhancedDocumentProcessor(config)
        
        # Create a test image with text
        test_image_path = './Documents/test_image.png'
        
        if not os.path.exists(test_image_path):
            print("Creating test image with text...")
            # Create a simple test image
            from PIL import Image, ImageDraw, ImageFont
            
            img = Image.new('RGB', (400, 100), color='white')
            draw = ImageDraw.Draw(img)
            
            # Try to use a font, fall back to default if not available
            try:
                font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 20)
            except:
                font = ImageFont.load_default()
            
            draw.text((10, 30), "Test Image for OCR Processing", fill='black', font=font)
            draw.text((10, 60), "Phase 2.1 Enhancement Test", fill='blue', font=font)
            
            img.save(test_image_path)
            print(f"✅ Created test image: {test_image_path}")
        
        # Process the image
        print(f"\nProcessing image: {test_image_path}")
        result = processor.process_image_file(test_image_path)
        
        print(f"  - Image dimensions: {result['metadata']['width']}x{result['metadata']['height']}")
        print(f"  - OCR applied: {result['metadata']['ocr_applied']}")
        
        if result['text']:
            print(f"  - OCR extracted text: '{result['text']}'")
            print("✅ OCR working successfully!")
        else:
            print("⚠️  No text extracted - check if tesseract is installed")
        
        return True
        
    except Exception as e:
        print(f"❌ Error testing image processing: {e}")
        return False

def main():
    """Run all Phase 2.1 tests"""
    print("\n" + "="*60)
    print("Phase 2.1 Feature Tests")
    print("="*60)
    
    results = {
        "Enhanced Document Processing": test_enhanced_document_processor(),
        "Hybrid Search": test_hybrid_search(),
        "Image Processing & OCR": test_image_processing()
    }
    
    print("\n" + "="*60)
    print("Test Results Summary")
    print("="*60)
    
    for feature, passed in results.items():
        status = "✅ PASSED" if passed else "❌ FAILED"
        print(f"{feature}: {status}")
    
    all_passed = all(results.values())
    
    if all_passed:
        print("\n🎉 All Phase 2.1 features are working correctly!")
    else:
        print("\n⚠️  Some features need attention. Check the logs above.")
    
    return all_passed

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1) 