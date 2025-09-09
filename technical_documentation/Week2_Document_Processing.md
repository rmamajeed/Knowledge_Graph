# Week 2: Document Processing Implementation

## Overview
Add support for OCR, multiple file formats (DOCX, HTML, CSV, Images), and table extraction.

## Day 4-5: OCR Support

### Installation
```bash
# System dependencies
sudo apt-get install tesseract-ocr tesseract-ocr-eng poppler-utils

# Python packages
pip install pytesseract pdf2image pillow
```

### OCR Processor Implementation
```python
# File: Pdf_agent/ocr_processor.py

import pytesseract
from pdf2image import convert_from_path
from PIL import Image
import os

class OCRProcessor:
    def __init__(self):
        self.tesseract_config = '--oem 3 --psm 6'
        
    def process_scanned_pdf(self, pdf_path: str) -> str:
        """OCR entire PDF"""
        images = convert_from_path(pdf_path, dpi=300)
        
        full_text = []
        for i, image in enumerate(images):
            # Enhance image for better OCR
            image = self.preprocess_image(image)
            
            # Extract text
            text = pytesseract.image_to_string(
                image, 
                config=self.tesseract_config,
                lang='eng'
            )
            full_text.append(f"Page {i+1}:\n{text}")
        
        return "\n\n".join(full_text)
    
    def preprocess_image(self, image):
        """Enhance image for better OCR"""
        from PIL import ImageEnhance
        
        # Convert to grayscale
        image = image.convert('L')
        
        # Increase contrast
        enhancer = ImageEnhance.Contrast(image)
        image = enhancer.enhance(2.0)
        
        return image
    
    def extract_text_from_image(self, image_path: str) -> str:
        """OCR standalone image"""
        image = Image.open(image_path)
        image = self.preprocess_image(image)
        
        return pytesseract.image_to_string(image, config=self.tesseract_config)
```

---

## Day 6: Multi-Format Support

### Installation
```bash
pip install python-docx beautifulsoup4 pandas openpyxl
```

### Format Handlers Implementation
```python
# File: Pdf_agent/format_handlers.py

import pandas as pd
from docx import Document
from bs4 import BeautifulSoup

class FormatHandlers:
    
    @staticmethod
    def process_docx(file_path: str) -> str:
        """Extract text from Word documents"""
        doc = Document(file_path)
        
        full_text = []
        # Extract paragraphs
        for paragraph in doc.paragraphs:
            if paragraph.text.strip():
                full_text.append(paragraph.text)
        
        # Extract tables
        for table in doc.tables:
            table_text = FormatHandlers.extract_table_from_docx(table)
            full_text.append(table_text)
        
        return "\n\n".join(full_text)
    
    @staticmethod
    def extract_table_from_docx(table) -> str:
        """Convert Word table to text"""
        data = []
        for row in table.rows:
            row_data = [cell.text.strip() for cell in row.cells]
            data.append(" | ".join(row_data))
        
        return "\nTable:\n" + "\n".join(data)
    
    @staticmethod
    def process_html(file_path: str) -> str:
        """Extract text from HTML"""
        with open(file_path, 'r', encoding='utf-8') as file:
            soup = BeautifulSoup(file.read(), 'html.parser')
        
        # Remove script and style elements
        for script in soup(["script", "style"]):
            script.decompose()
        
        # Extract text
        text = soup.get_text()
        
        # Clean up
        lines = (line.strip() for line in text.splitlines())
        chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
        text = '\n'.join(chunk for chunk in chunks if chunk)
        
        return text
    
    @staticmethod
    def process_csv(file_path: str) -> str:
        """Convert CSV to searchable text"""
        df = pd.read_csv(file_path)
        
        text_parts = []
        
        # Add summary
        text_parts.append(f"CSV Data: {len(df)} rows, {len(df.columns)} columns")
        text_parts.append(f"Columns: {', '.join(df.columns)}")
        
        # Add data (limit to reasonable size)
        if len(df) <= 100:
            text_parts.append("\nData:\n" + df.to_string())
        else:
            text_parts.append("\nFirst 50 rows:\n" + df.head(50).to_string())
            text_parts.append("\nLast 50 rows:\n" + df.tail(50).to_string())
        
        # Add statistical summary
        numeric_cols = df.select_dtypes(include=['number']).columns
        if len(numeric_cols) > 0:
            text_parts.append("\nStatistical Summary:\n" + df[numeric_cols].describe().to_string())
        
        return "\n\n".join(text_parts)
```

---

## Day 7: Table Extraction

### Installation
```bash
pip install tabula-py
# Note: tabula-py requires Java runtime
```

### Table Extractor Implementation
```python
# File: Pdf_agent/table_extractor.py

import tabula
import pandas as pd
from typing import List, Dict

class TableExtractor:
    
    def extract_tables_from_pdf(self, pdf_path: str) -> List[Dict]:
        """Extract all tables from PDF"""
        try:
            # Extract tables
            tables = tabula.read_pdf(pdf_path, pages='all', multiple_tables=True)
            
            extracted_tables = []
            for i, table in enumerate(tables):
                if isinstance(table, pd.DataFrame) and not table.empty:
                    extracted_tables.append({
                        'table_number': i + 1,
                        'data': table,
                        'text': self.table_to_text(table),
                        'markdown': table.to_markdown(),
                        'rows': len(table),
                        'columns': len(table.columns)
                    })
            
            return extracted_tables
            
        except Exception as e:
            print(f"Error extracting tables: {e}")
            return []
    
    def table_to_text(self, df: pd.DataFrame) -> str:
        """Convert table to searchable text"""
        text_parts = []
        
        # Headers
        text_parts.append("Table columns: " + ", ".join(str(col) for col in df.columns))
        
        # Data rows
        for idx, row in df.iterrows():
            row_text = ", ".join(f"{col}: {val}" for col, val in row.items() if pd.notna(val))
            text_parts.append(row_text)
        
        return "\n".join(text_parts)
```

---

## Integration with RAG Tool

```python
# Update Pdf_agent/rag_tools.py

def process_document_enhanced(self, file_path: str) -> Dict[str, Any]:
    """Process any document type with enhanced features"""
    from pathlib import Path
    
    file_ext = Path(file_path).suffix.lower()
    
    # Handle different formats
    if file_ext == '.pdf':
        # Check if scanned
        text = self.extract_pdf_text(file_path)
        if len(text.strip()) < 100:
            # Use OCR
            from .ocr_processor import OCRProcessor
            ocr = OCRProcessor()
            text = ocr.process_scanned_pdf(file_path)
        
        # Extract tables
        from .table_extractor import TableExtractor
        extractor = TableExtractor()
        tables = extractor.extract_tables_from_pdf(file_path)
        
        if tables:
            text += "\n\n" + "\n\n".join([t['text'] for t in tables])
            
    elif file_ext == '.docx':
        from .format_handlers import FormatHandlers
        text = FormatHandlers.process_docx(file_path)
        
    elif file_ext in ['.html', '.htm']:
        from .format_handlers import FormatHandlers
        text = FormatHandlers.process_html(file_path)
        
    elif file_ext == '.csv':
        from .format_handlers import FormatHandlers
        text = FormatHandlers.process_csv(file_path)
        
    elif file_ext in ['.jpg', '.jpeg', '.png', '.gif', '.bmp']:
        from .ocr_processor import OCRProcessor
        ocr = OCRProcessor()
        text = ocr.extract_text_from_image(file_path)
    
    else:
        # Default text processing
        with open(file_path, 'r', encoding='utf-8') as f:
            text = f.read()
    
    # Add to vector store
    chunks = self.text_splitter.split_text(text)
    self.vectorstore.add_texts(
        texts=chunks,
        metadatas=[{
            'source': file_path,
            'type': file_ext[1:],
            'chunks': len(chunks)
        } for _ in chunks]
    )
    
    return {
        'status': 'success',
        'file': file_path,
        'type': file_ext,
        'chunks_created': len(chunks)
    }
```

---

## Testing

```python
# File: test_week2_features.py

def test_ocr():
    from Pdf_agent.ocr_processor import OCRProcessor
    
    ocr = OCRProcessor()
    
    # Test image OCR
    text = ocr.extract_text_from_image("test_image.png")
    print(f"OCR Result: {text[:200]}...")

def test_multi_format():
    from Pdf_agent.format_handlers import FormatHandlers
    
    # Test DOCX
    docx_text = FormatHandlers.process_docx("test.docx")
    print(f"DOCX: {len(docx_text)} characters extracted")
    
    # Test HTML
    html_text = FormatHandlers.process_html("test.html")
    print(f"HTML: {len(html_text)} characters extracted")
    
    # Test CSV
    csv_text = FormatHandlers.process_csv("test.csv")
    print(f"CSV: {len(csv_text)} characters extracted")

def test_table_extraction():
    from Pdf_agent.table_extractor import TableExtractor
    
    extractor = TableExtractor()
    tables = extractor.extract_tables_from_pdf("document_with_tables.pdf")
    
    print(f"Found {len(tables)} tables")
    for table in tables:
        print(f"Table {table['table_number']}: {table['rows']} rows x {table['columns']} columns")

if __name__ == "__main__":
    print("Testing Week 2 Features...")
    test_ocr()
    test_multi_format()
    test_table_extraction()
```

## Expected Results

- **OCR**: 95%+ accuracy on clear scanned documents
- **Multi-format**: Support for 8+ file formats
- **Tables**: Automatic extraction and conversion to searchable text
- **Processing speed**: <5 seconds per document 