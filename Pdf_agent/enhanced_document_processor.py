"""
Enhanced Document Processor for Phase 2.1
Handles tables, images, and OCR processing
"""
import os
import logging
import io
from typing import List, Dict, Any, Optional, Tuple
from pathlib import Path
import tempfile

# PDF Processing
import fitz  # PyMuPDF
from pdf2image import convert_from_path
# Note: tabula removed - using PyMuPDF for Java-free table extraction

# Image Processing
from PIL import Image
import pytesseract

# Data Processing
import pandas as pd

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class EnhancedDocumentProcessor:
    """Processes documents with advanced features: tables, images, OCR"""
    
    def __init__(self, config: Dict[str, Any]):
        """Initialize with configuration"""
        self.config = config
        self.processing_config = config.get('document_processing', {})
        
        # OCR Configuration
        self.ocr_enabled = self.processing_config.get('ocr_enabled', True)
        self.ocr_language = self.processing_config.get('ocr_language', 'eng')
        self.ocr_confidence = self.processing_config.get('ocr_confidence_threshold', 60)
        
        # Table Configuration
        self.extract_tables = self.processing_config.get('extract_tables', True)
        self.table_method = self.processing_config.get('table_extraction_method', 'pymupdf')  # Changed default
        
        # Image Configuration
        self.extract_images = self.processing_config.get('extract_images', True)
        self.process_image_files = self.processing_config.get('process_image_files', True)
        self.max_image_size = self.processing_config.get('max_image_size_mb', 10) * 1024 * 1024
        
        logger.info("Enhanced Document Processor initialized with advanced features")
    
    def process_pdf_advanced(self, pdf_path: str) -> Dict[str, Any]:
        """
        Process PDF with table and image extraction
        
        Returns:
            Dictionary with text, tables, and image data
        """
        result = {
            'text': '',
            'tables': [],
            'images': [],
            'metadata': {
                'file': pdf_path,
                'has_tables': False,
                'has_images': False,
                'page_count': 0
            }
        }
        
        try:
            # Extract regular text using PyMuPDF
            doc = fitz.open(pdf_path)
            result['metadata']['page_count'] = len(doc)
            
            text_parts = []
            for page_num, page in enumerate(doc):
                # Extract text
                page_text = page.get_text()
                if page_text.strip():
                    text_parts.append(f"[Page {page_num + 1}]\n{page_text}")
                
                # Extract images if enabled
                if self.extract_images:
                    images = self._extract_images_from_page(page, page_num + 1, pdf_path)
                    result['images'].extend(images)
            
            result['text'] = '\n\n'.join(text_parts)
            doc.close()
            
            # Extract tables if enabled
            if self.extract_tables:
                tables = self._extract_tables_from_pdf(pdf_path)
                result['tables'] = tables
                result['metadata']['has_tables'] = len(tables) > 0
            
            result['metadata']['has_images'] = len(result['images']) > 0
            
            logger.info(f"Processed PDF: {pdf_path} - Pages: {result['metadata']['page_count']}, "
                       f"Tables: {len(result['tables'])}, Images: {len(result['images'])}")
            
        except Exception as e:
            logger.error(f"Error processing PDF {pdf_path}: {e}")
            result['error'] = str(e)
        
        return result
    
    def _extract_tables_from_pdf(self, pdf_path: str) -> List[Dict[str, Any]]:
        """Extract tables from PDF using PyMuPDF (Java-free alternative)"""
        tables = []
        
        try:
            # Open PDF with PyMuPDF
            doc = fitz.open(pdf_path)
            
            for page_num, page in enumerate(doc):
                # Find tables on this page using PyMuPDF's built-in table detection
                tabs = page.find_tables()
                
                for table_idx, table in enumerate(tabs):
                    # Extract table data
                    table_data = table.extract()
                    
                    if table_data:
                        # Convert to pandas DataFrame for easier processing
                        # First row as headers if available
                        if len(table_data) > 1:
                            df = pd.DataFrame(table_data[1:], columns=table_data[0])
                        else:
                            df = pd.DataFrame(table_data)
                        
                        # Clean the dataframe
                        df = df.fillna('')
                        
                        # Convert table to markdown format
                        markdown_table = self._dataframe_to_markdown(df)
                        
                        tables.append({
                            'table_index': len(tables),
                            'page': page_num + 1,
                            'content': markdown_table,
                            'rows': len(df),
                            'columns': len(df.columns)
                        })
                        
                        logger.debug(f"Extracted table from page {page_num + 1}: {len(df)} rows, {len(df.columns)} columns")
            
            doc.close()
            
            if tables:
                logger.info(f"Successfully extracted {len(tables)} tables from {pdf_path} using PyMuPDF (Java-free)")
            
        except Exception as e:
            logger.warning(f"Error extracting tables from {pdf_path}: {e}")
            # Fallback: try simple text-based table extraction
            try:
                tables = self._extract_tables_text_based(pdf_path)
            except Exception as fallback_error:
                logger.warning(f"Fallback table extraction also failed: {fallback_error}")
        
        return tables
    
    def _extract_tables_text_based(self, pdf_path: str) -> List[Dict[str, Any]]:
        """Fallback: Simple text-based table extraction for structured text"""
        tables = []
        
        try:
            doc = fitz.open(pdf_path)
            
            for page_num, page in enumerate(doc):
                text = page.get_text()
                
                # Look for table-like patterns (e.g., consistent spacing, pipes, etc.)
                lines = text.split('\n')
                potential_table_lines = []
                
                for line in lines:
                    # Simple heuristic: lines with multiple spaces or tabs might be table rows
                    if '  ' in line or '\t' in line or '|' in line:
                        potential_table_lines.append(line)
                
                if len(potential_table_lines) > 2:  # At least header + separator + one row
                    # Create a simple table representation
                    table_content = '\n'.join(potential_table_lines)
                    tables.append({
                        'table_index': len(tables),
                        'page': page_num + 1,
                        'content': f"Extracted structured text (possible table):\n{table_content}",
                        'rows': len(potential_table_lines),
                        'columns': 'unknown'
                    })
            
            doc.close()
            
        except Exception as e:
            logger.error(f"Text-based table extraction failed: {e}")
        
        return tables
    
    def _dataframe_to_markdown(self, df: pd.DataFrame) -> str:
        """Convert pandas DataFrame to markdown table format"""
        # Clean the dataframe
        df = df.fillna('')
        
        # Create markdown table
        lines = []
        
        # Header
        header = '| ' + ' | '.join(str(col) for col in df.columns) + ' |'
        lines.append(header)
        
        # Separator
        separator = '| ' + ' | '.join(['---'] * len(df.columns)) + ' |'
        lines.append(separator)
        
        # Rows
        for _, row in df.iterrows():
            row_str = '| ' + ' | '.join(str(val) for val in row) + ' |'
            lines.append(row_str)
        
        return '\n'.join(lines)
    
    def _extract_images_from_page(self, page, page_num: int, pdf_path: str) -> List[Dict[str, Any]]:
        """Extract images from a PDF page"""
        images = []
        
        try:
            image_list = page.get_images()
            
            for img_index, img in enumerate(image_list):
                # Get image data
                xref = img[0]
                base_image = page.parent.extract_image(xref)
                image_bytes = base_image["image"]
                
                # Create PIL Image
                image = Image.open(io.BytesIO(image_bytes))
                
                # Apply OCR if enabled
                ocr_text = ""
                if self.ocr_enabled:
                    ocr_text = self._apply_ocr(image)
                
                images.append({
                    'page': page_num,
                    'index': img_index,
                    'ocr_text': ocr_text,
                    'width': image.width,
                    'height': image.height,
                    'format': image.format
                })
                
        except Exception as e:
            logger.warning(f"Error extracting images from page {page_num}: {e}")
        
        return images
    
    def process_image_file(self, image_path: str) -> Dict[str, Any]:
        """
        Process standalone image file with OCR
        
        Returns:
            Dictionary with OCR text and metadata
        """
        result = {
            'text': '',
            'metadata': {
                'file': image_path,
                'width': 0,
                'height': 0,
                'format': '',
                'ocr_applied': False
            }
        }
        
        try:
            # Open image
            image = Image.open(image_path)
            
            # Store metadata
            result['metadata']['width'] = image.width
            result['metadata']['height'] = image.height
            result['metadata']['format'] = image.format
            
            # Check image size
            file_size = os.path.getsize(image_path)
            if file_size > self.max_image_size:
                # Resize if too large
                image = self._resize_image(image)
                logger.info(f"Resized large image: {image_path}")
            
            # Apply OCR
            if self.ocr_enabled:
                ocr_text = self._apply_ocr(image)
                result['text'] = ocr_text
                result['metadata']['ocr_applied'] = True
                
                logger.info(f"Processed image: {image_path} - Extracted {len(ocr_text)} characters")
            
        except Exception as e:
            logger.error(f"Error processing image {image_path}: {e}")
            result['error'] = str(e)
        
        return result
    
    def _apply_ocr(self, image: Image.Image) -> str:
        """Apply OCR to an image"""
        try:
            # Convert to RGB if necessary
            if image.mode != 'RGB':
                image = image.convert('RGB')
            
            # Apply OCR with confidence data
            ocr_data = pytesseract.image_to_data(
                image, 
                lang=self.ocr_language,
                output_type=pytesseract.Output.DICT
            )
            
            # Filter by confidence
            words = []
            for i in range(len(ocr_data['text'])):
                if int(ocr_data['conf'][i]) > self.ocr_confidence:
                    text = ocr_data['text'][i].strip()
                    if text:
                        words.append(text)
            
            return ' '.join(words)
            
        except Exception as e:
            logger.warning(f"OCR failed: {e}")
            return ""
    
    def _resize_image(self, image: Image.Image, max_width: int = 1920) -> Image.Image:
        """Resize image if too large"""
        if image.width > max_width:
            ratio = max_width / image.width
            new_height = int(image.height * ratio)
            image = image.resize((max_width, new_height), Image.Resampling.LANCZOS)
        return image
    
    def process_document(self, file_path: str) -> Dict[str, Any]:
        """
        Main entry point for processing any document
        
        Automatically detects file type and applies appropriate processing
        """
        file_path = Path(file_path)
        extension = file_path.suffix.lower()
        
        # Process based on file type
        if extension == '.pdf':
            return self.process_pdf_advanced(str(file_path))
        elif extension in ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff']:
            return self.process_image_file(str(file_path))
        elif extension == '.txt':
            # Simple text file processing
            return {
                'text': file_path.read_text(encoding='utf-8'),
                'metadata': {'file': str(file_path)}
            }
        else:
            logger.warning(f"Unsupported file type: {extension}")
            return {
                'text': '',
                'metadata': {'file': str(file_path), 'error': f'Unsupported file type: {extension}'}
            } 