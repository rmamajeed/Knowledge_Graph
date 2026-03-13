# Phase 2.2: Document Expansion & Smart Search - Implementation Plan

## 📋 Executive Summary

Phase 2.2 expands document support to common office formats and enhances search with filters and Named Entity Recognition (NER). This phase builds on our existing foundation while preparing for knowledge graphs in Phase 2.3.

---

## 🎯 Phase Goals

1. **Document Format Support**: Word, HTML, CSV, Excel, PowerPoint, Markdown
2. **Advanced Search Filters**: Metadata, date ranges, document types, custom fields
3. **Named Entity Recognition**: Extract and index people, places, organizations, dates

---

## 🏗️ Current Architecture Analysis

### What We Have:
```python
# Current Architecture
├── Pdf_agent/
│   ├── rag_tools.py              # Core RAG functionality
│   ├── enhanced_document_processor.py  # PDF/Image processing
│   ├── agent.py                  # Agent orchestration
│   └── tools.py                  # Tool definitions
├── config.yaml                   # Configuration
├── indexed_documents.json        # Document tracker
├── chroma_db/                    # Vector store
└── bm25_index.pkl               # Keyword search index
```

### Key Components:
- **DocumentTracker**: Tracks indexed documents, prevents duplicates
- **EnhancedDocumentProcessor**: Handles PDFs with tables/images/OCR
- **PDFRAGTool**: Main RAG interface with hybrid search
- **ChromaDB**: Vector storage with metadata support
- **BM25**: Keyword search capability

---

## 🔄 Implementation Options Analysis

### Option 1: Monolithic Expansion
```python
# Add everything to enhanced_document_processor.py
class EnhancedDocumentProcessor:
    def process_word(self, file_path): ...
    def process_html(self, file_path): ...
    def process_csv(self, file_path): ...
    # Problems: Large file, hard to test, tight coupling
```

### Option 2: Plugin Architecture
```python
# Create plugin system
class DocumentLoader(ABC):
    @abstractmethod
    def load(self, file_path): ...

class WordLoader(DocumentLoader): ...
class HTMLLoader(DocumentLoader): ...
# Problems: Over-engineered for current needs
```

### Option 3: Modular Layer System ✅ **RECOMMENDED**
```python
# Create document_loaders/ module
document_loaders/
├── __init__.py
├── base_loader.py      # Abstract base class
├── word_loader.py      # Word documents
├── html_loader.py      # HTML files
├── csv_loader.py       # CSV files
├── excel_loader.py     # Excel files
├── powerpoint_loader.py # PowerPoint
└── markdown_loader.py  # Markdown files

# Benefits: Clean separation, easy testing, extensible
```

### Option 4: External Service Integration
```python
# Use external services like Apache Tika
# Problems: External dependencies, deployment complexity
```

## ✅ **Selected Approach: Modular Layer System**

### Why This Approach:
1. **Clean Architecture**: Each loader is independent
2. **Easy Testing**: Test each format separately
3. **Extensible**: Easy to add new formats
4. **Maintainable**: Clear separation of concerns
5. **Integration**: Fits naturally with existing enhanced_document_processor
6. **Future-Ready**: Sets foundation for Phase 2.3 and beyond

---

## 📦 Dependencies & Installation

```bash
# Core dependencies for document formats
pip install python-docx>=0.8.11      # Word documents
pip install openpyxl>=3.0.10         # Excel files
pip install python-pptx>=0.6.21      # PowerPoint
pip install beautifulsoup4>=4.11.1   # HTML parsing
pip install lxml>=4.9.1              # XML/HTML processing
pip install markdown>=3.4.1          # Markdown processing
pip install pandas>=1.5.3            # Already have for CSV

# NER dependencies
pip install spacy>=3.4.0             # NER framework
pip install transformers>=4.30.0     # For advanced NER models (optional)

# Download spaCy model
python -m spacy download en_core_web_sm  # Small model (good start)
# OR
python -m spacy download en_core_web_md  # Medium model (better accuracy)
```

---

## 🛠️ Step-by-Step Implementation

### Phase 2.2.1: Document Loaders Module

#### Step 1: Create Base Loader Structure
```python
# Pdf_agent/document_loaders/base_loader.py
from abc import ABC, abstractmethod
from typing import Dict, List, Any, Optional
from langchain.schema import Document
import logging

logger = logging.getLogger(__name__)

class BaseDocumentLoader(ABC):
    """Abstract base class for all document loaders"""
    
    def __init__(self, config: Dict[str, Any]):
        self.config = config
        self.metadata_extractors = []
        
    @abstractmethod
    def load(self, file_path: str) -> List[Document]:
        """Load document and return as LangChain Documents"""
        pass
    
    @abstractmethod
    def extract_metadata(self, file_path: str) -> Dict[str, Any]:
        """Extract document-specific metadata"""
        pass
    
    def validate_file(self, file_path: str) -> bool:
        """Validate file before processing"""
        import os
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")
        
        # Check file size
        max_size = self.config.get('max_file_size', 50) * 1024 * 1024
        if os.path.getsize(file_path) > max_size:
            raise ValueError(f"File too large: {file_path}")
        
        return True
    
    def clean_text(self, text: str) -> str:
        """Clean and normalize text"""
        # Remove extra whitespace
        text = ' '.join(text.split())
        # Remove null characters
        text = text.replace('\x00', '')
        return text
```

#### Step 2: Implement Word Loader
```python
# Pdf_agent/document_loaders/word_loader.py
from docx import Document as DocxDocument
from .base_loader import BaseDocumentLoader
from langchain.schema import Document
import logging
from typing import List, Dict, Any
from datetime import datetime

logger = logging.getLogger(__name__)

class WordDocumentLoader(BaseDocumentLoader):
    """Loader for Microsoft Word documents (.docx, .doc)"""
    
    def load(self, file_path: str) -> List[Document]:
        """Load Word document and extract text with metadata"""
        self.validate_file(file_path)
        
        try:
            # Load document
            doc = DocxDocument(file_path)
            
            # Extract text from paragraphs
            full_text = []
            for paragraph in doc.paragraphs:
                if paragraph.text.strip():
                    full_text.append(paragraph.text)
            
            # Extract text from tables
            table_data = []
            if self.config.get('extract_tables', True):
                for table in doc.tables:
                    table_text = self._extract_table_text(table)
                    if table_text:
                        table_data.append(f"[Table]\n{table_text}")
            
            # Combine all text
            combined_text = '\n\n'.join(full_text)
            if table_data:
                combined_text += '\n\n' + '\n\n'.join(table_data)
            
            # Extract metadata
            metadata = self.extract_metadata(file_path)
            metadata['source'] = file_path
            metadata['type'] = 'word_document'
            
            # Create Document object
            return [Document(
                page_content=self.clean_text(combined_text),
                metadata=metadata
            )]
            
        except Exception as e:
            logger.error(f"Error loading Word document {file_path}: {e}")
            raise
    
    def _extract_table_text(self, table) -> str:
        """Extract text from Word table"""
        rows = []
        for row in table.rows:
            row_text = [cell.text.strip() for cell in row.cells]
            rows.append(' | '.join(row_text))
        return '\n'.join(rows)
    
    def extract_metadata(self, file_path: str) -> Dict[str, Any]:
        """Extract Word document metadata"""
        try:
            doc = DocxDocument(file_path)
            core_props = doc.core_properties
            
            metadata = {
                'title': core_props.title or '',
                'author': core_props.author or '',
                'subject': core_props.subject or '',
                'keywords': core_props.keywords or '',
                'created': core_props.created.isoformat() if core_props.created else '',
                'modified': core_props.modified.isoformat() if core_props.modified else '',
                'category': core_props.category or '',
                'comments': core_props.comments or '',
            }
            
            # Clean empty values
            return {k: v for k, v in metadata.items() if v}
            
        except Exception as e:
            logger.warning(f"Could not extract metadata from {file_path}: {e}")
            return {}
```

#### Step 3: Implement HTML Loader
```python
# Pdf_agent/document_loaders/html_loader.py
from bs4 import BeautifulSoup
from .base_loader import BaseDocumentLoader
from langchain.schema import Document
import logging
from typing import List, Dict, Any
import re

logger = logging.getLogger(__name__)

class HTMLDocumentLoader(BaseDocumentLoader):
    """Loader for HTML documents"""
    
    def load(self, file_path: str) -> List[Document]:
        """Load HTML and extract text content"""
        self.validate_file(file_path)
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                html_content = f.read()
            
            # Parse HTML
            soup = BeautifulSoup(html_content, 'lxml')
            
            # Remove script and style elements
            for script in soup(["script", "style"]):
                script.decompose()
            
            # Extract text
            text = soup.get_text()
            
            # Extract specific elements if configured
            if self.config.get('extract_structured_content', True):
                structured_content = self._extract_structured_content(soup)
                if structured_content:
                    text = structured_content + '\n\n' + text
            
            # Extract metadata
            metadata = self.extract_metadata(file_path)
            metadata['source'] = file_path
            metadata['type'] = 'html_document'
            
            # Add HTML-specific metadata
            if soup.title:
                metadata['html_title'] = soup.title.string
            
            return [Document(
                page_content=self.clean_text(text),
                metadata=metadata
            )]
            
        except Exception as e:
            logger.error(f"Error loading HTML document {file_path}: {e}")
            raise
    
    def _extract_structured_content(self, soup) -> str:
        """Extract structured content like headers, lists"""
        structured = []
        
        # Extract headers
        for i in range(1, 7):
            headers = soup.find_all(f'h{i}')
            for header in headers:
                structured.append(f"{'#' * i} {header.get_text().strip()}")
        
        # Extract lists
        for ul in soup.find_all('ul'):
            for li in ul.find_all('li'):
                structured.append(f"• {li.get_text().strip()}")
        
        return '\n'.join(structured)
    
    def extract_metadata(self, file_path: str) -> Dict[str, Any]:
        """Extract HTML metadata from meta tags"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                soup = BeautifulSoup(f.read(), 'lxml')
            
            metadata = {}
            
            # Extract meta tags
            for meta in soup.find_all('meta'):
                if meta.get('name'):
                    metadata[f"meta_{meta['name']}"] = meta.get('content', '')
                elif meta.get('property'):
                    metadata[f"og_{meta['property'].replace('og:', '')}"] = meta.get('content', '')
            
            return metadata
            
        except Exception as e:
            logger.warning(f"Could not extract metadata from {file_path}: {e}")
            return {}
```

#### Step 4: Implement CSV/Excel Loader
```python
# Pdf_agent/document_loaders/excel_loader.py
import pandas as pd
from .base_loader import BaseDocumentLoader
from langchain.schema import Document
import logging
from typing import List, Dict, Any

logger = logging.getLogger(__name__)

class ExcelCSVLoader(BaseDocumentLoader):
    """Loader for Excel and CSV files"""
    
    def load(self, file_path: str) -> List[Document]:
        """Load Excel/CSV and convert to text"""
        self.validate_file(file_path)
        
        try:
            # Determine file type and load
            if file_path.endswith('.csv'):
                df = pd.read_csv(file_path)
                file_type = 'csv'
            else:  # Excel
                df = pd.read_excel(file_path, sheet_name=None)
                file_type = 'excel'
            
            documents = []
            
            if file_type == 'excel' and isinstance(df, dict):
                # Multiple sheets
                for sheet_name, sheet_df in df.items():
                    doc = self._dataframe_to_document(
                        sheet_df, 
                        file_path, 
                        sheet_name=sheet_name
                    )
                    documents.append(doc)
            else:
                # Single sheet or CSV
                if file_type == 'excel':
                    df = pd.read_excel(file_path)
                doc = self._dataframe_to_document(df, file_path)
                documents.append(doc)
            
            return documents
            
        except Exception as e:
            logger.error(f"Error loading Excel/CSV {file_path}: {e}")
            raise
    
    def _dataframe_to_document(self, df: pd.DataFrame, file_path: str, 
                               sheet_name: str = None) -> Document:
        """Convert DataFrame to Document"""
        # Convert to markdown table for better readability
        text_content = []
        
        # Add sheet name if provided
        if sheet_name:
            text_content.append(f"## Sheet: {sheet_name}")
        
        # Add summary statistics
        text_content.append(f"Rows: {len(df)}, Columns: {len(df.columns)}")
        text_content.append(f"Columns: {', '.join(df.columns)}")
        
        # Convert to markdown table
        if self.config.get('table_as_markdown', True):
            markdown_table = df.to_markdown(index=False)
            text_content.append(markdown_table)
        else:
            # Convert to text representation
            text_content.append(df.to_string())
        
        # Add data analysis if configured
        if self.config.get('include_statistics', True):
            stats = self._generate_statistics(df)
            if stats:
                text_content.append("\n## Data Summary")
                text_content.append(stats)
        
        metadata = self.extract_metadata(file_path)
        metadata['source'] = file_path
        metadata['type'] = 'spreadsheet'
        if sheet_name:
            metadata['sheet_name'] = sheet_name
        metadata['rows'] = len(df)
        metadata['columns'] = len(df.columns)
        
        return Document(
            page_content='\n\n'.join(text_content),
            metadata=metadata
        )
    
    def _generate_statistics(self, df: pd.DataFrame) -> str:
        """Generate basic statistics for numeric columns"""
        try:
            numeric_cols = df.select_dtypes(include=['number']).columns
            if len(numeric_cols) > 0:
                stats = df[numeric_cols].describe().to_string()
                return f"Numeric Column Statistics:\n{stats}"
        except:
            pass
        return ""
    
    def extract_metadata(self, file_path: str) -> Dict[str, Any]:
        """Extract file metadata"""
        import os
        from datetime import datetime
        
        stat = os.stat(file_path)
        return {
            'file_size': stat.st_size,
            'modified': datetime.fromtimestamp(stat.st_mtime).isoformat(),
            'created': datetime.fromtimestamp(stat.st_ctime).isoformat(),
        }
```

#### Step 5: Implement PowerPoint Loader
```python
# Pdf_agent/document_loaders/powerpoint_loader.py
from pptx import Presentation
from .base_loader import BaseDocumentLoader
from langchain.schema import Document
import logging
from typing import List, Dict, Any

logger = logging.getLogger(__name__)

class PowerPointLoader(BaseDocumentLoader):
    """Loader for PowerPoint presentations"""
    
    def load(self, file_path: str) -> List[Document]:
        """Load PowerPoint and extract text from slides"""
        self.validate_file(file_path)
        
        try:
            prs = Presentation(file_path)
            
            slides_content = []
            
            for slide_num, slide in enumerate(prs.slides, 1):
                slide_text = [f"## Slide {slide_num}"]
                
                # Extract title
                if slide.shapes.title:
                    slide_text.append(f"### {slide.shapes.title.text}")
                
                # Extract text from all shapes
                for shape in slide.shapes:
                    if hasattr(shape, "text") and shape.text:
                        slide_text.append(shape.text)
                    
                    # Extract text from tables
                    if shape.has_table:
                        table_text = self._extract_table_from_shape(shape)
                        if table_text:
                            slide_text.append(f"[Table]\n{table_text}")
                
                # Extract notes
                if slide.has_notes_slide:
                    notes = slide.notes_slide.notes_text_frame.text
                    if notes:
                        slide_text.append(f"[Speaker Notes]\n{notes}")
                
                slides_content.append('\n'.join(slide_text))
            
            # Combine all slides
            full_text = '\n\n---\n\n'.join(slides_content)
            
            metadata = self.extract_metadata(file_path)
            metadata['source'] = file_path
            metadata['type'] = 'presentation'
            metadata['num_slides'] = len(prs.slides)
            
            return [Document(
                page_content=self.clean_text(full_text),
                metadata=metadata
            )]
            
        except Exception as e:
            logger.error(f"Error loading PowerPoint {file_path}: {e}")
            raise
    
    def _extract_table_from_shape(self, shape) -> str:
        """Extract text from table in shape"""
        rows = []
        for row in shape.table.rows:
            row_text = [cell.text for cell in row.cells]
            rows.append(' | '.join(row_text))
        return '\n'.join(rows)
    
    def extract_metadata(self, file_path: str) -> Dict[str, Any]:
        """Extract PowerPoint metadata"""
        try:
            prs = Presentation(file_path)
            core_props = prs.core_properties
            
            return {
                'title': core_props.title or '',
                'author': core_props.author or '',
                'subject': core_props.subject or '',
                'keywords': core_props.keywords or '',
                'comments': core_props.comments or '',
                'category': core_props.category or '',
            }
        except Exception as e:
            logger.warning(f"Could not extract metadata: {e}")
            return {}
```

#### Step 6: Implement Markdown Loader
```python
# Pdf_agent/document_loaders/markdown_loader.py
import markdown
from .base_loader import BaseDocumentLoader
from langchain.schema import Document
import logging
from typing import List, Dict, Any
import re

logger = logging.getLogger(__name__)

class MarkdownLoader(BaseDocumentLoader):
    """Loader for Markdown documents"""
    
    def load(self, file_path: str) -> List[Document]:
        """Load Markdown and convert to text"""
        self.validate_file(file_path)
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                md_content = f.read()
            
            # Extract metadata from frontmatter if present
            frontmatter, content = self._extract_frontmatter(md_content)
            
            # Convert markdown to HTML then extract text
            html = markdown.markdown(content, extensions=['tables', 'fenced_code'])
            
            # Use BeautifulSoup to extract clean text
            from bs4 import BeautifulSoup
            soup = BeautifulSoup(html, 'html.parser')
            text = soup.get_text()
            
            # Also preserve the markdown structure for better context
            structured_text = self._preserve_markdown_structure(content)
            
            # Combine both representations
            full_text = f"{structured_text}\n\n---\n\n{text}"
            
            metadata = self.extract_metadata(file_path)
            metadata['source'] = file_path
            metadata['type'] = 'markdown'
            
            # Add frontmatter to metadata
            if frontmatter:
                metadata.update(frontmatter)
            
            return [Document(
                page_content=self.clean_text(full_text),
                metadata=metadata
            )]
            
        except Exception as e:
            logger.error(f"Error loading Markdown {file_path}: {e}")
            raise
    
    def _extract_frontmatter(self, content: str) -> tuple:
        """Extract YAML frontmatter from markdown"""
        pattern = r'^---\s*\n(.*?)\n---\s*\n'
        match = re.match(pattern, content, re.DOTALL)
        
        if match:
            import yaml
            try:
                frontmatter = yaml.safe_load(match.group(1))
                content = content[match.end():]
                return frontmatter, content
            except:
                pass
        
        return {}, content
    
    def _preserve_markdown_structure(self, content: str) -> str:
        """Preserve important markdown structures"""
        # Keep headers, lists, code blocks structure
        lines = content.split('\n')
        preserved = []
        
        for line in lines:
            # Keep headers
            if line.startswith('#'):
                preserved.append(line)
            # Keep list items
            elif line.strip().startswith(('- ', '* ', '+ ', '1.', '2.')):
                preserved.append(line)
            # Keep blockquotes
            elif line.startswith('>'):
                preserved.append(line)
            # Keep horizontal rules
            elif line.strip() in ['---', '***', '___']:
                preserved.append(line)
            else:
                preserved.append(line)
        
        return '\n'.join(preserved)
    
    def extract_metadata(self, file_path: str) -> Dict[str, Any]:
        """Extract metadata from markdown file"""
        import os
        from datetime import datetime
        
        stat = os.stat(file_path)
        return {
            'file_size': stat.st_size,
            'modified': datetime.fromtimestamp(stat.st_mtime).isoformat(),
        }
```

#### Step 7: Create Loader Factory
```python
# Pdf_agent/document_loaders/__init__.py
from typing import Dict, Any, Optional
from .base_loader import BaseDocumentLoader
from .word_loader import WordDocumentLoader
from .html_loader import HTMLDocumentLoader
from .excel_loader import ExcelCSVLoader
from .powerpoint_loader import PowerPointLoader
from .markdown_loader import MarkdownLoader
import logging

logger = logging.getLogger(__name__)

class DocumentLoaderFactory:
    """Factory class to create appropriate document loaders"""
    
    # Mapping of file extensions to loader classes
    LOADER_MAPPING = {
        '.docx': WordDocumentLoader,
        '.doc': WordDocumentLoader,
        '.html': HTMLDocumentLoader,
        '.htm': HTMLDocumentLoader,
        '.csv': ExcelCSVLoader,
        '.xlsx': ExcelCSVLoader,
        '.xls': ExcelCSVLoader,
        '.pptx': PowerPointLoader,
        '.ppt': PowerPointLoader,
        '.md': MarkdownLoader,
        '.markdown': MarkdownLoader,
    }
    
    @classmethod
    def create_loader(cls, file_path: str, config: Dict[str, Any]) -> Optional[BaseDocumentLoader]:
        """Create appropriate loader based on file extension"""
        import os
        
        ext = os.path.splitext(file_path)[1].lower()
        
        loader_class = cls.LOADER_MAPPING.get(ext)
        if loader_class:
            return loader_class(config)
        
        logger.warning(f"No loader found for extension: {ext}")
        return None
    
    @classmethod
    def get_supported_extensions(cls) -> list:
        """Get list of supported file extensions"""
        return list(cls.LOADER_MAPPING.keys())

# Export main components
__all__ = [
    'BaseDocumentLoader',
    'WordDocumentLoader', 
    'HTMLDocumentLoader',
    'ExcelCSVLoader',
    'PowerPointLoader',
    'MarkdownLoader',
    'DocumentLoaderFactory'
]
```

---

### Phase 2.2.2: Advanced Search Filters

#### Step 8: Create Filter Engine
```python
# Pdf_agent/search_filters.py
from typing import Dict, List, Any, Optional
from datetime import datetime, timedelta
import re
from enum import Enum

class FilterOperator(Enum):
    """Filter operators for advanced search"""
    EQUALS = "equals"
    NOT_EQUALS = "not_equals"
    CONTAINS = "contains"
    NOT_CONTAINS = "not_contains"
    GREATER_THAN = "greater_than"
    LESS_THAN = "less_than"
    BETWEEN = "between"
    IN = "in"
    NOT_IN = "not_in"
    REGEX = "regex"

class SearchFilter:
    """Individual search filter"""
    
    def __init__(self, field: str, operator: FilterOperator, value: Any):
        self.field = field
        self.operator = operator
        self.value = value
    
    def apply(self, metadata: Dict[str, Any]) -> bool:
        """Apply filter to document metadata"""
        if self.field not in metadata:
            return False
        
        field_value = metadata[self.field]
        
        if self.operator == FilterOperator.EQUALS:
            return field_value == self.value
        elif self.operator == FilterOperator.NOT_EQUALS:
            return field_value != self.value
        elif self.operator == FilterOperator.CONTAINS:
            return str(self.value).lower() in str(field_value).lower()
        elif self.operator == FilterOperator.NOT_CONTAINS:
            return str(self.value).lower() not in str(field_value).lower()
        elif self.operator == FilterOperator.GREATER_THAN:
            return field_value > self.value
        elif self.operator == FilterOperator.LESS_THAN:
            return field_value < self.value
        elif self.operator == FilterOperator.BETWEEN:
            return self.value[0] <= field_value <= self.value[1]
        elif self.operator == FilterOperator.IN:
            return field_value in self.value
        elif self.operator == FilterOperator.NOT_IN:
            return field_value not in self.value
        elif self.operator == FilterOperator.REGEX:
            return bool(re.match(self.value, str(field_value)))
        
        return False

class FilterEngine:
    """Engine for applying advanced search filters"""
    
    def __init__(self):
        self.filters: List[SearchFilter] = []
        self.date_filters = {}
        self.entity_filters = {}
    
    def add_filter(self, field: str, operator: FilterOperator, value: Any):
        """Add a filter to the engine"""
        self.filters.append(SearchFilter(field, operator, value))
    
    def add_date_filter(self, field: str, start_date: datetime, end_date: datetime):
        """Add date range filter"""
        self.date_filters[field] = (start_date, end_date)
    
    def add_document_type_filter(self, doc_types: List[str]):
        """Filter by document types"""
        self.add_filter('type', FilterOperator.IN, doc_types)
    
    def add_author_filter(self, authors: List[str]):
        """Filter by authors"""
        self.add_filter('author', FilterOperator.IN, authors)
    
    def add_entity_filter(self, entity_type: str, entities: List[str]):
        """Filter by extracted entities"""
        self.entity_filters[entity_type] = entities
    
    def apply_filters(self, documents: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Apply all filters to document list"""
        filtered = documents
        
        # Apply standard filters
        for filter in self.filters:
            filtered = [doc for doc in filtered if filter.apply(doc.get('metadata', {}))]
        
        # Apply date filters
        for field, (start, end) in self.date_filters.items():
            filtered = self._apply_date_filter(filtered, field, start, end)
        
        # Apply entity filters
        for entity_type, entities in self.entity_filters.items():
            filtered = self._apply_entity_filter(filtered, entity_type, entities)
        
        return filtered
    
    def _apply_date_filter(self, documents: List[Dict], field: str, 
                          start: datetime, end: datetime) -> List[Dict]:
        """Apply date range filter"""
        filtered = []
        for doc in documents:
            try:
                date_str = doc.get('metadata', {}).get(field)
                if date_str:
                    doc_date = datetime.fromisoformat(date_str)
                    if start <= doc_date <= end:
                        filtered.append(doc)
            except:
                continue
        return filtered
    
    def _apply_entity_filter(self, documents: List[Dict], 
                            entity_type: str, entities: List[str]) -> List[Dict]:
        """Filter by entity presence"""
        filtered = []
        for doc in documents:
            doc_entities = doc.get('metadata', {}).get(f'entities_{entity_type}', [])
            if any(entity in doc_entities for entity in entities):
                filtered.append(doc)
        return filtered
    
    def build_chromadb_filter(self) -> Dict[str, Any]:
        """Build filter dict for ChromaDB where clause"""
        where_clause = {}
        
        for filter in self.filters:
            if filter.operator == FilterOperator.EQUALS:
                where_clause[filter.field] = filter.value
            elif filter.operator == FilterOperator.IN:
                where_clause[filter.field] = {"$in": filter.value}
            elif filter.operator == FilterOperator.NOT_IN:
                where_clause[filter.field] = {"$nin": filter.value}
            elif filter.operator == FilterOperator.GREATER_THAN:
                where_clause[filter.field] = {"$gt": filter.value}
            elif filter.operator == FilterOperator.LESS_THAN:
                where_clause[filter.field] = {"$lt": filter.value}
        
        return where_clause
```

---

### Phase 2.2.3: Named Entity Recognition

#### Step 9: Implement NER Processor
```python
# Pdf_agent/ner_processor.py
import spacy
from typing import Dict, List, Any, Optional
import logging
from collections import defaultdict

logger = logging.getLogger(__name__)

class NERProcessor:
    """Named Entity Recognition processor"""
    
    def __init__(self, model_name: str = "en_core_web_sm"):
        """Initialize with spaCy model"""
        try:
            self.nlp = spacy.load(model_name)
        except OSError:
            logger.error(f"Model {model_name} not found. Installing...")
            import subprocess
            subprocess.run(["python", "-m", "spacy", "download", model_name])
            self.nlp = spacy.load(model_name)
        
        # Entity type mapping
        self.entity_mapping = {
            'PERSON': 'persons',
            'ORG': 'organizations', 
            'GPE': 'locations',  # Geopolitical entities
            'LOC': 'locations',
            'DATE': 'dates',
            'TIME': 'times',
            'MONEY': 'monetary_values',
            'PERCENT': 'percentages',
            'PRODUCT': 'products',
            'EVENT': 'events',
        }
    
    def extract_entities(self, text: str, min_confidence: float = 0.7) -> Dict[str, List[str]]:
        """Extract named entities from text"""
        doc = self.nlp(text)
        
        entities = defaultdict(list)
        
        for ent in doc.ents:
            entity_type = self.entity_mapping.get(ent.label_, ent.label_.lower())
            
            # Clean and normalize entity
            entity_text = self._normalize_entity(ent.text)
            
            # Avoid duplicates
            if entity_text and entity_text not in entities[entity_type]:
                entities[entity_type].append(entity_text)
        
        # Convert to regular dict
        return dict(entities)
    
    def _normalize_entity(self, entity_text: str) -> str:
        """Normalize entity text"""
        # Remove extra whitespace
        entity_text = ' '.join(entity_text.split())
        
        # Remove common prefixes/suffixes
        entity_text = entity_text.strip('.,;:!?"\'')
        
        # Capitalize properly for names
        if entity_text and not entity_text.isupper():
            entity_text = entity_text.title()
        
        return entity_text
    
    def extract_relationships(self, text: str) -> List[Dict[str, Any]]:
        """Extract relationships between entities"""
        doc = self.nlp(text)
        
        relationships = []
        
        # Extract subject-verb-object relationships
        for sent in doc.sents:
            for token in sent:
                if token.dep_ == "ROOT":  # Main verb
                    subject = None
                    object = None
                    
                    for child in token.children:
                        if child.dep_ in ["nsubj", "nsubjpass"]:
                            subject = child.text
                        elif child.dep_ in ["dobj", "pobj"]:
                            object = child.text
                    
                    if subject and object:
                        relationships.append({
                            'subject': subject,
                            'relation': token.lemma_,
                            'object': object,
                            'sentence': sent.text
                        })
        
        return relationships
    
    def extract_key_phrases(self, text: str, max_phrases: int = 10) -> List[str]:
        """Extract key phrases from text"""
        doc = self.nlp(text)
        
        # Extract noun phrases
        noun_phrases = []
        for chunk in doc.noun_chunks:
            phrase = chunk.text.lower()
            # Filter out common/short phrases
            if len(phrase.split()) >= 2 and len(phrase) > 5:
                noun_phrases.append(phrase)
        
        # Return most common phrases
        from collections import Counter
        phrase_counts = Counter(noun_phrases)
        return [phrase for phrase, _ in phrase_counts.most_common(max_phrases)]
    
    def process_document(self, text: str) -> Dict[str, Any]:
        """Full NER processing for a document"""
        return {
            'entities': self.extract_entities(text),
            'key_phrases': self.extract_key_phrases(text),
            'relationships': self.extract_relationships(text)[:10]  # Limit relationships
        }
```

---

### Phase 2.2.4: Integration with RAG System

#### Step 10: Update Enhanced Document Processor
```python
# Updates to Pdf_agent/enhanced_document_processor.py

# Add to imports
from .document_loaders import DocumentLoaderFactory
from .ner_processor import NERProcessor

class EnhancedDocumentProcessor:
    """Extended for Phase 2.2"""
    
    def __init__(self, config: Dict[str, Any]):
        # ... existing init code ...
        
        # Initialize new components
        self.loader_factory = DocumentLoaderFactory()
        self.ner_processor = None
        
        # Initialize NER if enabled
        if config.get('ner_enabled', True):
            ner_model = config.get('ner_model', 'en_core_web_sm')
            self.ner_processor = NERProcessor(ner_model)
    
    def process_document(self, file_path: str) -> Dict[str, Any]:
        """Extended to handle new document types"""
        
        # Check if it's a new format
        loader = self.loader_factory.create_loader(file_path, self.config)
        if loader:
            # Use new loader
            documents = loader.load(file_path)
            if documents:
                doc = documents[0]  # Get first document
                
                result = {
                    'text': doc.page_content,
                    'metadata': doc.metadata,
                    'tables': [],  # New formats might not have tables
                    'images': []
                }
                
                # Apply NER if enabled
                if self.ner_processor and self.config.get('ner_enabled', True):
                    ner_results = self.ner_processor.process_document(doc.page_content)
                    result['entities'] = ner_results['entities']
                    result['key_phrases'] = ner_results['key_phrases']
                    
                    # Add entities to metadata for filtering
                    for entity_type, entities in ner_results['entities'].items():
                        result['metadata'][f'entities_{entity_type}'] = entities
                
                return result
        
        # Fall back to existing processing for PDFs and images
        return self._process_existing_formats(file_path)
```

#### Step 11: Update RAG Tools
```python
# Updates to Pdf_agent/rag_tools.py

# Add to imports
from .search_filters import FilterEngine, FilterOperator

class PDFRAGTool:
    """Extended for Phase 2.2"""
    
    def __init__(self, config_path: str = "config.yaml"):
        # ... existing init code ...
        
        # Initialize filter engine
        self.filter_engine = FilterEngine()
    
    def search_documents(self, query: str, k: int = 5, 
                        filters: Dict[str, Any] = None) -> List[Dict[str, Any]]:
        """Extended with filter support"""
        
        # Build ChromaDB filters if provided
        where_clause = None
        if filters:
            self.filter_engine = FilterEngine()
            
            # Add filters based on input
            if 'document_types' in filters:
                self.filter_engine.add_document_type_filter(filters['document_types'])
            
            if 'authors' in filters:
                self.filter_engine.add_author_filter(filters['authors'])
            
            if 'date_range' in filters:
                from datetime import datetime
                start = datetime.fromisoformat(filters['date_range']['start'])
                end = datetime.fromisoformat(filters['date_range']['end'])
                self.filter_engine.add_date_filter('modified', start, end)
            
            if 'entities' in filters:
                for entity_type, entities in filters['entities'].items():
                    self.filter_engine.add_entity_filter(entity_type, entities)
            
            # Build ChromaDB where clause
            where_clause = self.filter_engine.build_chromadb_filter()
        
        # Perform search based on mode
        if self.config['search_config']['search_mode'] == "hybrid":
            return self._hybrid_search(query, k, where_clause)
        elif self.config['search_config']['search_mode'] == "keyword":
            return self._keyword_search(query, k, where_clause)
        else:
            return self._semantic_search(query, k, where_clause)
    
    def _semantic_search(self, query: str, k: int = 5, 
                        where_clause: Dict = None) -> List[Dict[str, Any]]:
        """Semantic search with filters"""
        if not self.vectorstore:
            logger.warning("Vector store not initialized")
            return []
        
        try:
            # Search with filters
            if where_clause:
                results = self.vectorstore.similarity_search_with_score(
                    query, 
                    k=k,
                    filter=where_clause  # ChromaDB uses 'filter' parameter
                )
            else:
                results = self.vectorstore.similarity_search_with_score(query, k=k)
            
            # Format results
            formatted_results = []
            for doc, score in results:
                formatted_results.append({
                    'content': doc.page_content,
                    'metadata': doc.metadata,
                    'score': float(score),
                    'type': 'semantic'
                })
            
            return formatted_results
            
        except Exception as e:
            logger.error(f"Error in semantic search: {e}")
            return []
```

#### Step 12: Update Config File
```yaml
# Updates to config.yaml

# Document Configuration
document_config:
  allowed_formats: [
    ".pdf", ".txt",
    ".docx", ".doc",      # Word documents
    ".html", ".htm",      # HTML files
    ".csv",               # CSV files
    ".xlsx", ".xls",      # Excel files
    ".pptx", ".ppt",      # PowerPoint
    ".md", ".markdown"    # Markdown
  ]
  max_file_size: 50  # MB
  documents_path: "./Documents"
  auto_index_on_startup: true
  incremental_indexing: true
  reindex_modified: false
  track_deletions: false
  index_tracker_path: "./indexed_documents.json"

# Phase 2.2: Advanced Features
phase_22_features:
  # NER Configuration
  ner_enabled: true
  ner_model: "en_core_web_sm"  # or "en_core_web_md" for better accuracy
  extract_relationships: true
  extract_key_phrases: true
  max_key_phrases: 20
  
  # Advanced Search Filters
  enable_filters: true
  filter_fields: [
    "type", "author", "created", "modified", 
    "title", "subject", "category"
  ]
  
  # Document Loader Settings
  table_as_markdown: true
  include_statistics: true  # For CSV/Excel
  extract_structured_content: true  # For HTML
  preserve_markdown_structure: true
```

---

## 🧪 Testing Strategy

### Unit Tests
```python
# tests/test_document_loaders.py
import unittest
from Pdf_agent.document_loaders import DocumentLoaderFactory

class TestDocumentLoaders(unittest.TestCase):
    def test_word_loader(self):
        loader = DocumentLoaderFactory.create_loader("test.docx", {})
        self.assertIsNotNone(loader)
        # Add specific tests
    
    def test_html_loader(self):
        loader = DocumentLoaderFactory.create_loader("test.html", {})
        self.assertIsNotNone(loader)
        # Add specific tests

# tests/test_ner.py
import unittest
from Pdf_agent.ner_processor import NERProcessor

class TestNER(unittest.TestCase):
    def test_entity_extraction(self):
        ner = NERProcessor()
        text = "Apple Inc. was founded by Steve Jobs in Cupertino."
        entities = ner.extract_entities(text)
        self.assertIn('organizations', entities)
        self.assertIn('Apple Inc.', entities['organizations'])

# tests/test_filters.py
import unittest
from Pdf_agent.search_filters import FilterEngine, FilterOperator

class TestFilters(unittest.TestCase):
    def test_filter_application(self):
        engine = FilterEngine()
        engine.add_filter('type', FilterOperator.EQUALS, 'pdf')
        # Add test documents and verify filtering
```

### Integration Test Script
```python
# test_phase22_integration.py
"""
Full integration test for Phase 2.2 features
"""
import os
from Pdf_agent.rag_tools import PDFRAGTool
from datetime import datetime, timedelta

def test_new_formats():
    """Test loading new document formats"""
    rag = PDFRAGTool()
    
    # Test Word document
    result = rag.add_single_document("test_docs/sample.docx")
    assert result['success'], "Failed to load Word document"
    
    # Test HTML
    result = rag.add_single_document("test_docs/sample.html")
    assert result['success'], "Failed to load HTML"
    
    # Test Excel
    result = rag.add_single_document("test_docs/data.xlsx")
    assert result['success'], "Failed to load Excel"
    
    print("✅ All document formats loaded successfully")

def test_advanced_search():
    """Test search with filters"""
    rag = PDFRAGTool()
    
    # Search with document type filter
    results = rag.search_documents(
        "revenue",
        filters={
            'document_types': ['spreadsheet', 'word_document'],
            'date_range': {
                'start': (datetime.now() - timedelta(days=30)).isoformat(),
                'end': datetime.now().isoformat()
            }
        }
    )
    
    print(f"✅ Found {len(results)} filtered results")

def test_ner_extraction():
    """Test NER extraction"""
    from Pdf_agent.ner_processor import NERProcessor
    
    ner = NERProcessor()
    text = "Microsoft Corporation announced quarterly earnings of $50 billion."
    entities = ner.extract_entities(text)
    
    assert 'organizations' in entities
    assert 'monetary_values' in entities
    print(f"✅ Extracted entities: {entities}")

if __name__ == "__main__":
    test_new_formats()
    test_advanced_search()
    test_ner_extraction()
    print("\n✅ All Phase 2.2 tests passed!")
```

---

## 📐 Architecture Decisions

### Why Modular Loaders?
- **Separation of Concerns**: Each format has its own loader
- **Easy Testing**: Test each format independently
- **Maintainability**: Fix issues without affecting other formats
- **Extensibility**: Add new formats easily

### Why spaCy for NER?
- **Performance**: Fast and efficient
- **Accuracy**: Good pre-trained models
- **Flexibility**: Can train custom models
- **Integration**: Works well with Python ecosystem

### Why Filter Engine?
- **Flexibility**: Support complex queries
- **Performance**: Push filters to database level
- **User Experience**: Intuitive filtering
- **Future-Proof**: Ready for UI integration

---

## 🚀 Deployment Checklist

### Installation
```bash
# 1. Activate virtual environment
source venv/bin/activate

# 2. Install Phase 2.2 dependencies
pip install -r requirements_phase22.txt

# 3. Download spaCy model
python -m spacy download en_core_web_sm

# 4. Run tests
python test_phase22_integration.py
```

### Configuration Updates
1. ✅ Update config.yaml with new formats
2. ✅ Add NER configuration
3. ✅ Configure filter settings
4. ✅ Update allowed_formats list

### Code Integration
1. ✅ Add document_loaders module
2. ✅ Integrate NER processor
3. ✅ Add filter engine
4. ✅ Update enhanced_document_processor
5. ✅ Extend rag_tools with filters

---

## 🎯 Success Metrics

### Functional Requirements
- ✅ Load Word documents (.docx, .doc)
- ✅ Load HTML files with structure preservation
- ✅ Load CSV/Excel with statistics
- ✅ Load PowerPoint with slide structure
- ✅ Load Markdown with formatting
- ✅ Extract named entities
- ✅ Support advanced search filters

### Performance Targets
- Document loading: < 2 seconds per document
- NER processing: < 1 second per page
- Filter application: < 100ms
- Search with filters: < 500ms

### Quality Metrics
- NER accuracy: > 85% for common entities
- Filter precision: 100% (exact matches)
- Document extraction: > 95% text preservation

---

## 🔄 Migration Path

### From Phase 2.1 to 2.2
1. **No Breaking Changes**: Existing PDFs still work
2. **Incremental Adoption**: Add new formats gradually
3. **Backward Compatible**: Old searches still work
4. **Progressive Enhancement**: Filters are optional

### Data Migration
```python
# migration_script.py
def migrate_to_phase22():
    """Migrate existing index to Phase 2.2"""
    rag = PDFRAGTool()
    
    # Re-process existing documents with NER
    for doc_path in rag.doc_tracker.indexed_docs['documents']:
        # Extract entities
        # Update metadata
        # Re-index if needed
        pass
```

---

## 🐛 Common Issues & Solutions

### Issue: spaCy Model Not Found
```bash
# Solution
python -m spacy download en_core_web_sm
```

### Issue: Word Document Fails to Load
```python
# Check for old .doc format
if file_path.endswith('.doc'):
    # Use python-docx2txt for legacy formats
    import docx2txt
    text = docx2txt.process(file_path)
```

### Issue: Large Excel Files Slow
```python
# Solution: Process in chunks
df_chunks = pd.read_excel(file_path, chunksize=1000)
for chunk in df_chunks:
    process_chunk(chunk)
```

---

## 📚 Additional Resources

### Documentation
- [spaCy Documentation](https://spacy.io/usage)
- [python-docx Guide](https://python-docx.readthedocs.io/)
- [pandas Excel I/O](https://pandas.pydata.org/docs/reference/api/pandas.read_excel.html)

### Best Practices
- Always validate file format before processing
- Extract metadata for better filtering
- Use appropriate chunk sizes for large documents
- Cache NER results for performance

---

## ✅ Phase 2.2 Complete!

This implementation provides:
1. **Comprehensive document format support**
2. **Advanced search with flexible filters**
3. **Named Entity Recognition for intelligent search**
4. **Foundation for Phase 2.3 knowledge graphs**

Next: Proceed to Phase 2.3 for Knowledge Graphs and Cross-reference Search! 