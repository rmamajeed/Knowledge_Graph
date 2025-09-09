#!/usr/bin/env python3
"""
Test script to check the actual status of Phase 2.1 features
"""

import os
import sys

print("=" * 60)
print("Phase 2.1 Feature Status Check")
print("=" * 60)

# 1. Check Python dependencies
print("\n1. PYTHON DEPENDENCIES:")
print("-" * 40)

dependencies = {
    "tabula-py": "Table extraction from PDFs",
    "pandas": "Table data processing",
    "pytesseract": "OCR for text extraction",
    "pdf2image": "PDF to image conversion",
    "Pillow": "Image processing",
    "PyMuPDF": "PDF image extraction",
    "rank-bm25": "Keyword search (BM25)"
}

for package, description in dependencies.items():
    try:
        module_name = package.replace("-", "_").replace("PyMuPDF", "fitz").replace("rank_bm25", "rank_bm25").replace("Pillow", "PIL").replace("tabula_py", "tabula")
        __import__(module_name)
        print(f"✅ {package:<15} - {description}")
    except ImportError as e:
        print(f"❌ {package:<15} - {description} (NOT INSTALLED)")

# 2. Check system dependencies
print("\n2. SYSTEM DEPENDENCIES:")
print("-" * 40)

import subprocess

def check_command(cmd, name, description):
    try:
        result = subprocess.run(["which", cmd], capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✅ {name:<15} - {description}")
            return True
        else:
            print(f"❌ {name:<15} - {description} (NOT FOUND)")
            return False
    except:
        print(f"❌ {name:<15} - {description} (ERROR)")
        return False

tesseract_ok = check_command("tesseract", "tesseract-ocr", "OCR engine")
poppler_ok = check_command("pdftoppm", "poppler-utils", "PDF to image conversion")

# 3. Check BM25 index
print("\n3. HYBRID SEARCH STATUS:")
print("-" * 40)

bm25_index_path = "./chroma_db/bm25_index.pkl"
if os.path.exists(bm25_index_path):
    size_kb = os.path.getsize(bm25_index_path) / 1024
    print(f"✅ BM25 index exists ({size_kb:.1f} KB)")
else:
    print("❌ BM25 index not found")

chroma_db_path = "./chroma_db/chroma.sqlite3"
if os.path.exists(chroma_db_path):
    size_kb = os.path.getsize(chroma_db_path) / 1024
    print(f"✅ ChromaDB exists ({size_kb:.1f} KB)")
else:
    print("❌ ChromaDB not found")

# 4. Test actual functionality
print("\n4. FEATURE FUNCTIONALITY:")
print("-" * 40)

# Check hybrid search
try:
    from rank_bm25 import BM25Okapi
    test_docs = ["test doc 1", "test doc 2"]
    tokenized = [doc.split() for doc in test_docs]
    bm25 = BM25Okapi(tokenized)
    scores = bm25.get_scores("test".split())
    print("✅ Hybrid Search (BM25) - WORKING")
except Exception as e:
    print(f"❌ Hybrid Search (BM25) - NOT WORKING: {e}")

# Check table extraction (without actual PDF)
try:
    import tabula
    print("✅ Table Extraction - Library loaded (needs PDF to test)")
except Exception as e:
    print(f"❌ Table Extraction - NOT AVAILABLE: {e}")

# Check OCR capability
try:
    import pytesseract
    if tesseract_ok:
        # Try a simple test
        from PIL import Image
        import numpy as np
        # Create a simple test image
        img = Image.fromarray(np.ones((10, 10, 3), dtype=np.uint8) * 255)
        text = pytesseract.image_to_string(img)
        print("✅ OCR - WORKING (tesseract installed)")
    else:
        print("⚠️  OCR - Library loaded but tesseract not installed")
except Exception as e:
    print(f"❌ OCR - NOT WORKING: {e}")

# Check image processing
try:
    from PIL import Image
    import pdf2image
    if poppler_ok:
        print("✅ Image Processing - WORKING (all dependencies ok)")
    else:
        print("⚠️  Image Processing - Partial (poppler-utils missing)")
except Exception as e:
    print(f"❌ Image Processing - NOT WORKING: {e}")

# 5. Configuration check
print("\n5. CONFIGURATION STATUS:")
print("-" * 40)

import yaml

with open("config.yaml", "r") as f:
    config = yaml.safe_load(f)

doc_processing = config.get('document_processing', {})
print(f"Extract Tables: {doc_processing.get('extract_tables', False)}")
print(f"Extract Images: {doc_processing.get('extract_images', False)}")
print(f"OCR Enabled: {doc_processing.get('ocr_enabled', False)}")

search_config = config.get('search_config', {})
print(f"Search Mode: {search_config.get('search_mode', 'semantic')}")
if search_config.get('search_mode') == 'hybrid':
    weights = search_config.get('hybrid_weights', {})
    print(f"  - Semantic weight: {weights.get('semantic', 0.7)}")
    print(f"  - Keyword weight: {weights.get('keyword', 0.3)}")

# Summary
print("\n" + "=" * 60)
print("SUMMARY:")
print("=" * 60)

features = {
    "Hybrid Search": os.path.exists(bm25_index_path),
    "Table Extraction": 'tabula' in sys.modules,
    "OCR Support": tesseract_ok and 'pytesseract' in sys.modules,
    "Image Processing": poppler_ok and 'pdf2image' in sys.modules,
}

working = sum(features.values())
total = len(features)

print(f"\nWorking Features: {working}/{total}")
for feature, status in features.items():
    status_str = "✅ READY" if status else "⚠️  PARTIAL/NOT READY"
    print(f"  {feature:<20} - {status_str}")

if working < total:
    print("\n⚠️  Note: Some features require system dependencies:")
    if not tesseract_ok:
        print("  - Install tesseract-ocr for OCR support")
    if not poppler_ok:
        print("  - Install poppler-utils for PDF image extraction")

print("\n" + "=" * 60) 