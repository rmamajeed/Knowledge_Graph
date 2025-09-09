# Phase 2.1 Implementation Plan

## Objective
Enhance the RAG system with three critical features:
1. **PDF Table & Image Processing** - Extract and index structured data
2. **Standalone Image Support** - Process JPEG, PNG, and other image formats
3. **Hybrid Search** - Combine semantic and keyword-based search

## Current State Analysis
- ✅ Basic PDF text extraction (PyPDFLoader)
- ✅ Semantic search with ChromaDB
- ✅ Query expansion
- ❌ No table extraction
- ❌ No image/OCR support
- ❌ No keyword-based search

## Implementation Strategy

### 1. PDF Table & Image Extraction
**Libraries:**
- `tabula-py` or `camelot-py` for table extraction
- `PyMuPDF` (fitz) for image extraction from PDFs
- `pandas` for table data processing

**Approach:**
- Extract tables as structured data
- Convert tables to markdown format for better indexing
- Extract images with page/position metadata

### 2. Image File Support
**Libraries:**
- `Pillow` (PIL) for image processing
- `pytesseract` for OCR
- `pdf2image` for PDF page rendering

**Supported Formats:**
- JPEG, JPG
- PNG
- GIF
- BMP
- TIFF

**Processing Pipeline:**
1. Load image file
2. Apply OCR to extract text
3. Generate image description (metadata)
4. Index both OCR text and metadata

### 3. Hybrid Search Implementation
**Components:**
- **BM25** (via `rank_bm25`) for keyword search
- **Existing semantic search** (ChromaDB)
- **Fusion algorithm** to combine results

**Search Modes:**
- Semantic only (existing)
- Keyword only (new)
- Hybrid (default) - weighted combination

## Technical Architecture

```
Documents Folder
    ├── PDFs with tables/images
    ├── Image files (JPEG, PNG, etc.)
    └── Text files

    ↓ Document Processing Pipeline

Enhanced RAG Tool
    ├── Document Loaders
    │   ├── PDF Loader (enhanced)
    │   ├── Image Loader (new)
    │   └── Text Loader (existing)
    │
    ├── Content Extractors
    │   ├── Text Extractor
    │   ├── Table Extractor (new)
    │   ├── Image Extractor (new)
    │   └── OCR Engine (new)
    │
    ├── Indexing
    │   ├── ChromaDB (semantic)
    │   └── BM25 Index (keyword) (new)
    │
    └── Search
        ├── Semantic Search
        ├── Keyword Search (new)
        └── Hybrid Fusion (new)
```

## Dependencies to Add
```txt
# Table extraction
tabula-py>=2.8.0
pandas>=2.0.0

# Image processing & OCR
pytesseract>=0.3.10
pdf2image>=1.16.3
Pillow>=10.0.0

# Hybrid search
rank-bm25>=0.2.2

# System dependencies (need manual install):
# - tesseract-ocr
# - poppler-utils (for pdf2image)
# - ghostscript (for camelot)
```

## Configuration Updates
```yaml
# config.yaml additions
document_processing:
  extract_tables: true
  extract_images: true
  ocr_enabled: true
  ocr_language: "eng"
  
search_config:
  search_mode: "hybrid"  # "semantic", "keyword", "hybrid"
  hybrid_weights:
    semantic: 0.7
    keyword: 0.3
  
supported_formats:
  documents: [".pdf", ".txt"]
  images: [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff"]
```

## Implementation Steps

### Step 1: Install Dependencies (10 mins)
- Add Python packages to requirements.txt
- Install system dependencies (tesseract, poppler)

### Step 2: Create Enhanced Document Processor (30 mins)
- `enhanced_document_processor.py`
- Integrate table extraction
- Implement image extraction
- Add OCR pipeline

### Step 3: Implement Hybrid Search (20 mins)
- Create BM25 indexer
- Modify search_documents to support modes
- Implement result fusion algorithm

### Step 4: Update RAG Tools (15 mins)
- Integrate new processors
- Update load_and_index_documents
- Modify search logic

### Step 5: Testing (15 mins)
- Test with PDF containing tables
- Test with images
- Verify hybrid search accuracy

## Success Criteria
✅ Successfully extract and index tables from PDFs
✅ Process image files with OCR
✅ Extract images from PDFs
✅ Hybrid search returns better results than semantic alone
✅ No performance degradation
✅ All existing features continue working

## Risk Mitigation
- **Fallback Strategy**: If table extraction fails, fall back to text extraction
- **OCR Errors**: Log but don't fail on OCR errors
- **Large Images**: Implement size limits and compression
- **Performance**: Add caching for processed documents

## Estimated Timeline
- Total: 1.5 hours
- Provides foundation for future Phase 2 features 