"""
RAG Tools Module for PDF Agent
Handles document loading, processing, embedding generation, and search functionality
Phase 2.1: Enhanced with table extraction, image processing, OCR, and hybrid search
"""

import os
import logging
from typing import List, Dict, Any, Optional, Set
from pathlib import Path
import yaml
from dotenv import load_dotenv
import pickle
import json
import hashlib
import glob
from datetime import datetime

from langchain_community.document_loaders import PyPDFLoader, DirectoryLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_core.documents import Document

# Phase 2.1: Hybrid Search
from rank_bm25 import BM25Okapi
import numpy as np

# Phase 2.1: Enhanced Document Processing
from .enhanced_document_processor import EnhancedDocumentProcessor

# Load environment variables
load_dotenv()

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


class DocumentTracker:
    """
    Track which documents have been indexed to enable incremental indexing.
    This prevents re-indexing of already processed documents on startup.
    """
    
    def __init__(self, tracker_path: str = "./indexed_documents.json"):
        self.tracker_path = tracker_path
        self.indexed_docs = self._load_tracker()
    
    def _load_tracker(self) -> Dict:
        """Load existing tracker or create new one"""
        if os.path.exists(self.tracker_path):
            try:
                with open(self.tracker_path, 'r') as f:
                    return json.load(f)
            except json.JSONDecodeError:
                logger.warning(f"Corrupted tracker file at {self.tracker_path}, creating new one")
                return {"documents": {}, "last_scan": None}
        return {"documents": {}, "last_scan": None}
    
    def _save_tracker(self):
        """Save tracker to file"""
        try:
            with open(self.tracker_path, 'w') as f:
                json.dump(self.indexed_docs, f, indent=2)
        except Exception as e:
            logger.error(f"Failed to save tracker: {e}")
    
    def _compute_file_hash(self, filepath: str) -> str:
        """Compute SHA256 hash of file content (first 1MB for performance)"""
        sha256_hash = hashlib.sha256()
        try:
            with open(filepath, "rb") as f:
                # Read first 1MB for performance on large files
                data = f.read(1024 * 1024)
                sha256_hash.update(data)
            return sha256_hash.hexdigest()
        except Exception as e:
            logger.error(f"Failed to compute hash for {filepath}: {e}")
            return ""
    
    def _get_file_info(self, filepath: str) -> Dict:
        """Get file information"""
        try:
            stat = os.stat(filepath)
            return {
                "path": filepath,
                "size": stat.st_size,
                "modified": datetime.fromtimestamp(stat.st_mtime).isoformat(),
                "hash": self._compute_file_hash(filepath)
            }
        except Exception as e:
            logger.error(f"Failed to get file info for {filepath}: {e}")
            return {}
    
    def is_document_indexed(self, filepath: str) -> bool:
        """Check if document is already indexed"""
        filename = os.path.basename(filepath)
        return filename in self.indexed_docs.get("documents", {})
    
    def has_document_changed(self, filepath: str) -> bool:
        """Check if document content has changed since last indexing"""
        filename = os.path.basename(filepath)
        if filename not in self.indexed_docs.get("documents", {}):
            return False
        
        stored_info = self.indexed_docs["documents"][filename]
        current_hash = self._compute_file_hash(filepath)
        return stored_info.get("hash") != current_hash
    
    def mark_as_indexed(self, filepath: str, chunks_created: int = 0):
        """Mark document as indexed with metadata"""
        filename = os.path.basename(filepath)
        info = self._get_file_info(filepath)
        if info:
            info["indexed_at"] = datetime.now().isoformat()
            info["chunks_created"] = chunks_created
            
            self.indexed_docs["documents"][filename] = info
            self.indexed_docs["last_scan"] = datetime.now().isoformat()
            self._save_tracker()
    
    def remove_from_index(self, filepath: str):
        """Remove document from tracker"""
        filename = os.path.basename(filepath)
        if filename in self.indexed_docs.get("documents", {}):
            del self.indexed_docs["documents"][filename]
            self._save_tracker()
    
    def get_indexed_documents(self) -> Set[str]:
        """Get set of all indexed document names"""
        return set(self.indexed_docs.get("documents", {}).keys())
    
    def get_new_documents(self, folder_path: str, extensions: List[str] = None) -> List[str]:
        """Get list of documents that need indexing"""
        if extensions is None:
            extensions = [".pdf", ".txt", ".jpg", ".png", ".jpeg", ".gif", ".bmp", ".tiff"]
        
        new_docs = []
        for ext in extensions:
            pattern = os.path.join(folder_path, f"*{ext}")
            for filepath in glob.glob(pattern):
                if not self.is_document_indexed(filepath):
                    new_docs.append(filepath)
        
        return new_docs
    
    def get_modified_documents(self, folder_path: str, extensions: List[str] = None) -> List[str]:
        """Get list of documents that have been modified"""
        if extensions is None:
            extensions = [".pdf", ".txt", ".jpg", ".png", ".jpeg", ".gif", ".bmp", ".tiff"]
        
        modified_docs = []
        for ext in extensions:
            pattern = os.path.join(folder_path, f"*{ext}")
            for filepath in glob.glob(pattern):
                if self.is_document_indexed(filepath) and self.has_document_changed(filepath):
                    modified_docs.append(filepath)
        
        return modified_docs
    
    def get_deleted_documents(self) -> List[str]:
        """Get list of indexed documents that no longer exist"""
        deleted = []
        for filename, info in self.indexed_docs.get("documents", {}).items():
            if not os.path.exists(info["path"]):
                deleted.append(info["path"])
        return deleted
    
    def get_status(self, folder_path: str) -> Dict:
        """Get comprehensive status of indexing"""
        all_docs = []
        for ext in [".pdf", ".txt", ".jpg", ".png", ".jpeg", ".gif", ".bmp", ".tiff"]:
            pattern = os.path.join(folder_path, f"*{ext}")
            all_docs.extend(glob.glob(pattern))
        
        all_filenames = {os.path.basename(f) for f in all_docs}
        indexed_filenames = self.get_indexed_documents()
        
        return {
            "total_in_folder": len(all_filenames),
            "total_indexed": len(indexed_filenames),
            "new_documents": len(all_filenames - indexed_filenames),
            "deleted_documents": len(indexed_filenames - all_filenames),
            "modified_documents": len(self.get_modified_documents(folder_path)),
            "last_scan": self.indexed_docs.get("last_scan", "Never")
        }


class PDFRAGTool:
    """
    RAG Tool for document processing and retrieval
    Handles PDF/text document loading, embedding generation, and similarity search
    Phase 2.1: Now with table extraction, image OCR, and hybrid search capabilities
    """
    
    def __init__(self, config_path: str = None):
        """Initialize the PDF RAG tool with configuration"""
        if config_path is None:
            config_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'config.yaml')
        
        self.config = self._load_config(config_path)
        self.documents_path = self.config['document_config']['documents_path']
        self.vectorstore = None
        self.embeddings = None
        self.text_splitter = None
        
        # Initialize document tracker for incremental indexing
        tracker_path = self.config['document_config'].get(
            'index_tracker_path', 
            './indexed_documents.json'
        )
        self.doc_tracker = DocumentTracker(tracker_path)
        
        # Phase 2.1: Initialize enhanced components
        self.enhanced_processor = EnhancedDocumentProcessor(self.config)
        self.bm25_index = None
        self.bm25_documents = []
        self.bm25_index_path = os.path.join(
            self.config['chromadb_config']['persist_directory'],
            'bm25_index.pkl'
        )
        
        self._initialize_components()
        
        # Check if incremental indexing is enabled
        if self.config['document_config'].get('incremental_indexing', True):
            # Use incremental auto-indexing
            if self.config['document_config'].get('auto_index_on_startup', False):
                logger.info("Checking for new documents to index...")
                self._incremental_auto_index()
        else:
            # Use old all-or-nothing approach (backward compatibility)
            if self.config['document_config'].get('auto_index_on_startup', False):
                if self._should_auto_index():
                    logger.info("Auto-indexing documents on startup...")
                    self.load_and_index_documents()
                else:
                    logger.info("Vector store already contains documents, skipping auto-indexing")
                    # Load existing BM25 index if available
                    self._load_bm25_index()
        
        logger.info("PDFRAGTool initialized successfully with incremental indexing support")
    
    def _should_auto_index(self) -> bool:
        """Check if we should auto-index documents"""
        try:
            persist_dir = self.config['chromadb_config']['persist_directory']
            
            # If no persist directory exists, we should index
            if not os.path.exists(persist_dir):
                logger.info("No existing vector store found, will auto-index")
                return True
            
            # Try to load existing vector store and check if it has documents
            if self.vectorstore is None:
                self.vectorstore = Chroma(
                    persist_directory=persist_dir,
                    embedding_function=self.embeddings,
                    collection_name=self.config['chromadb_config']['collection_name']
                )
            
            # Check if collection has documents
            collection = self.vectorstore._collection
            doc_count = collection.count()
            
            if doc_count == 0:
                logger.info("Vector store is empty, will auto-index")
                return True
            else:
                logger.info(f"Vector store already contains {doc_count} chunks, skipping auto-index")
                return False
                
        except Exception as e:
            logger.warning(f"Error checking vector store: {e}, will auto-index")
            return True
    
    def _incremental_auto_index(self):
        """
        Perform incremental auto-indexing of new and modified documents only.
        This is much more efficient than re-indexing everything.
        """
        try:
            # Get document status
            status = self.doc_tracker.get_status(self.documents_path)
            logger.info(f"Document status - Total: {status['total_in_folder']}, "
                       f"Indexed: {status['total_indexed']}, "
                       f"New: {status['new_documents']}")
            
            # Get new documents to index
            allowed_formats = self.config['document_config'].get('allowed_formats', ['.pdf', '.txt'])
            # Add image formats if image processing is enabled
            if self.config.get('document_processing', {}).get('process_image_files', False):
                allowed_formats.extend(['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff'])
            
            new_docs = self.doc_tracker.get_new_documents(
                self.documents_path, 
                extensions=allowed_formats
            )
            
            # Get modified documents if reindexing is enabled
            modified_docs = []
            if self.config['document_config'].get('reindex_modified', False):
                modified_docs = self.doc_tracker.get_modified_documents(
                    self.documents_path,
                    extensions=allowed_formats
                )
                if modified_docs:
                    logger.info(f"Found {len(modified_docs)} modified documents to re-index")
            
            # Combine new and modified documents
            docs_to_index = new_docs + modified_docs
            
            if docs_to_index:
                logger.info(f"Indexing {len(docs_to_index)} document(s)...")
                
                # Initialize vector store if it doesn't exist
                if self.vectorstore is None:
                    persist_dir = self.config['chromadb_config']['persist_directory']
                    os.makedirs(persist_dir, exist_ok=True)
                    self.vectorstore = Chroma(
                        persist_directory=persist_dir,
                        embedding_function=self.embeddings,
                        collection_name=self.config['chromadb_config']['collection_name']
                    )
                
                # Process each document
                for doc_path in docs_to_index:
                    try:
                        logger.info(f"Indexing: {os.path.basename(doc_path)}")
                        
                        # Load and process the document
                        documents = []
                        if doc_path.endswith('.pdf'):
                            # Use enhanced processor for PDFs
                            processed_result = self.enhanced_processor.process_document(doc_path)
                            # Convert to Document object
                            if processed_result and processed_result.get('text'):
                                # Combine text with table content if available
                                full_text = processed_result['text']
                                if processed_result.get('tables'):
                                    for table in processed_result['tables']:
                                        full_text += f"\n\n[Table on page {table.get('page', 'unknown')}]\n{table.get('content', '')}"
                                
                                doc = Document(
                                    page_content=full_text,
                                    metadata={
                                        'source': doc_path,
                                        **processed_result.get('metadata', {})
                                    }
                                )
                                documents = [doc]
                        elif doc_path.endswith('.txt'):
                            loader = TextLoader(doc_path)
                            documents = loader.load()
                        elif doc_path.lower().endswith(('.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff')):
                            # Process image files if enabled
                            if self.config.get('document_processing', {}).get('process_image_files', False):
                                processed_result = self.enhanced_processor.process_document(doc_path)
                                # Convert to Document object
                                if processed_result and processed_result.get('text'):
                                    doc = Document(
                                        page_content=processed_result['text'],
                                        metadata={
                                            'source': doc_path,
                                            'type': 'image',
                                            **processed_result.get('metadata', {})
                                        }
                                    )
                                    documents = [doc]
                        
                        if documents:
                            # Split documents into chunks
                            chunks = self.text_splitter.split_documents(documents)
                            
                            # Add to vector store
                            self.vectorstore.add_documents(chunks)
                            
                            # Update BM25 index if it exists
                            if self.bm25_index is not None:
                                self._update_bm25_index_incremental(chunks)
                            
                            # Mark as indexed in tracker
                            self.doc_tracker.mark_as_indexed(doc_path, chunks_created=len(chunks))
                            logger.info(f"Successfully indexed {os.path.basename(doc_path)} ({len(chunks)} chunks)")
                        
                    except Exception as e:
                        logger.error(f"Failed to index {doc_path}: {e}")
                
                # Save BM25 index if updated
                if self.bm25_index is not None:
                    self._save_bm25_index()
                
                logger.info(f"Incremental indexing complete. Indexed {len(docs_to_index)} document(s)")
            else:
                logger.info("No new documents to index")
                # Load existing BM25 index if available
                self._load_bm25_index()
            
            # Handle deleted documents if enabled
            if self.config['document_config'].get('track_deletions', False):
                deleted_docs = self.doc_tracker.get_deleted_documents()
                if deleted_docs:
                    logger.info(f"Found {len(deleted_docs)} deleted documents to clean up")
                    for doc_path in deleted_docs:
                        # TODO: Implement removal from vector store
                        # This requires tracking document IDs in ChromaDB
                        self.doc_tracker.remove_from_index(doc_path)
                        logger.info(f"Removed {os.path.basename(doc_path)} from tracker")
            
        except Exception as e:
            logger.error(f"Error during incremental auto-indexing: {e}")
            # Fall back to checking if we should do full indexing
            if self._should_auto_index():
                logger.info("Falling back to full indexing...")
                self.load_and_index_documents()
    
    def _update_bm25_index_incremental(self, new_chunks: List[Document]):
        """Update BM25 index with new chunks incrementally"""
        try:
            # Add new chunks to BM25 documents
            new_texts = [doc.page_content for doc in new_chunks]
            tokenized_new = [text.lower().split() for text in new_texts]
            
            # If BM25 index exists, we need to rebuild it with all documents
            if self.bm25_documents:
                all_tokenized = self.bm25_documents + tokenized_new
                self.bm25_index = BM25Okapi(all_tokenized)
                self.bm25_documents = all_tokenized
            else:
                # Create new index
                self.bm25_index = BM25Okapi(tokenized_new)
                self.bm25_documents = tokenized_new
                
            logger.info(f"Updated BM25 index with {len(new_chunks)} new chunks")
        except Exception as e:
            logger.error(f"Failed to update BM25 index: {e}")
    
    def get_indexing_status(self) -> Dict:
        """
        Get detailed status of document indexing.
        Returns information about indexed, new, modified, and deleted documents.
        """
        return self.doc_tracker.get_status(self.documents_path)
    
    def index_new_documents_only(self):
        """
        Manually trigger incremental indexing of new documents only.
        This is useful when you've added new documents and want to index them
        without restarting the system.
        """
        logger.info("Manually triggering incremental indexing...")
        self._incremental_auto_index()
    
    def _load_config(self, config_path: str) -> dict:
        """Load configuration from YAML file"""
        try:
            with open(config_path, 'r') as file:
                config = yaml.safe_load(file)
                logger.info(f"Configuration loaded from {config_path}")
                return config
        except FileNotFoundError:
            logger.warning(f"Config file not found at {config_path}, using defaults")
            return self._get_default_config()
        except Exception as e:
            logger.error(f"Error loading config: {e}, using defaults")
            return self._get_default_config()
    
    def _get_default_config(self) -> dict:
        """Return default configuration"""
        return {
            'rag_config': {
                'chunk_size': 1000,
                'chunk_overlap': 200,
                'embedding_model': 'models/embedding-001'
            },
            'chromadb_config': {
                'mode': 'library',
                'persist_directory': './chroma_db',
                'collection_name': 'pdf_documents'
            },
            'search_config': {
                'max_results': 5,
                'relevance_threshold': 0.5
            },
            'document_config': {
                'documents_path': './Documents',
                'allowed_formats': ['.pdf', '.txt'],
                'auto_index_on_startup': True,
                'incremental_indexing': True,
                'index_tracker_path': './indexed_documents.json'
            }
        }
    
    def _initialize_components(self):
        """Initialize embeddings, text splitter, and vector store"""
        try:
            # Get API key from environment
            google_api_key = os.getenv("GOOGLE_API_KEY")
            if not google_api_key:
                raise ValueError("GOOGLE_API_KEY not found in environment variables")
            
            # Initialize embeddings with API key
            self.embeddings = GoogleGenerativeAIEmbeddings(
                model=self.config['rag_config']['embedding_model'],
                google_api_key=google_api_key
            )
            logger.info("Embeddings initialized successfully")
            
            # Initialize text splitter
            self.text_splitter = RecursiveCharacterTextSplitter(
                chunk_size=self.config['rag_config']['chunk_size'],
                chunk_overlap=self.config['rag_config']['chunk_overlap'],
                length_function=len,
                separators=["\n\n", "\n", ". ", " ", ""]
            )
            logger.info("Text splitter initialized successfully")
            
            # Initialize or load vector store
            persist_directory = self.config['chromadb_config']['persist_directory']
            if os.path.exists(persist_directory):
                logger.info(f"Loading existing vector store from {persist_directory}")
                self.vectorstore = Chroma(
                    persist_directory=persist_directory,
                    embedding_function=self.embeddings,
                    collection_name=self.config['chromadb_config']['collection_name']
                )
            else:
                logger.info("Vector store will be created when documents are loaded")
                
        except Exception as e:
            logger.error(f"Error initializing components: {e}")
            raise
    
    def clear_index(self) -> str:
        """
        Clear all documents from the vector store. Use this to start fresh.
        
        Returns:
            Status message
        """
        try:
            persist_dir = self.config['chromadb_config']['persist_directory']
            
            # Delete the existing vector store
            if os.path.exists(persist_dir):
                import shutil
                shutil.rmtree(persist_dir)
                logger.info(f"Cleared vector store at {persist_dir}")
            
            # Reset the vectorstore object
            self.vectorstore = None
            
            return "Vector store cleared successfully. Run 'load_and_index_documents' to re-index."
            
        except Exception as e:
            logger.error(f"Error clearing index: {e}")
            return f"Error clearing index: {str(e)}"
    
    def load_and_index_documents(self, clear_existing: bool = False) -> Dict[str, Any]:
        """
        Load all documents from the documents folder and index them.
        Phase 2.1: Now processes tables, images, and applies OCR when needed.
        
        Args:
            clear_existing: If True, clear existing index before loading new documents
            
        Returns:
            Status dictionary with indexing results
        """
        try:
            # Clear existing index if requested
            if clear_existing:
                if self.vectorstore is not None:
                    persist_dir = self.config['chromadb_config']['persist_directory']
                    if os.path.exists(persist_dir):
                        import shutil
                        shutil.rmtree(persist_dir)
                        self.vectorstore = None
                        self.bm25_index = None
                        self.bm25_documents = []
                        logger.info("Cleared existing vector store")
                
                # Also clear the document tracker
                self.doc_tracker.indexed_docs = {"documents": {}, "last_scan": None}
                self.doc_tracker._save_tracker()
                logger.info("Cleared document tracker")
            
            # Create documents folder if it doesn't exist
            if not os.path.exists(self.documents_path):
                os.makedirs(self.documents_path)
                logger.info(f"Created documents folder: {self.documents_path}")
            
            # Get all supported file formats
            doc_formats = self.config.get('supported_formats', {}).get('documents', ['.pdf', '.txt'])
            image_formats = self.config.get('supported_formats', {}).get('images', [])
            all_formats = doc_formats + image_formats
            
            # Load all documents
            all_documents = []
            all_texts = []
            file_to_chunks = {}  # Track chunks per file for document tracker
            
            # Process documents
            for format_type in all_formats:
                pattern = f"**/*{format_type}"
                files = list(Path(self.documents_path).glob(pattern))
                
                for file_path in files:
                    logger.info(f"Processing {file_path}")
                    
                    # Use enhanced processor for all file types
                    processed = self.enhanced_processor.process_document(str(file_path))
                    
                    # Extract text content
                    text_content = processed.get('text', '')
                    
                    # Add table content if available
                    if processed.get('tables'):
                        logger.info(f"Found {len(processed['tables'])} tables in {file_path}")
                        for table in processed['tables']:
                            text_content += f"\n\n[Table {table['table_index']}]\n{table['content']}\n"
                    
                    # Add OCR content from images if available
                    if processed.get('images'):
                        logger.info(f"Found {len(processed['images'])} images in {file_path}")
                        for img in processed['images']:
                            if img.get('ocr_text'):
                                text_content += f"\n\n[Image on page {img['page']}]\n{img['ocr_text']}\n"
                    
                    # Create document if there's content
                    if text_content.strip():
                        doc = Document(
                            page_content=text_content,
                            metadata={
                                'source': str(file_path),
                                'file_type': format_type,
                                'has_tables': len(processed.get('tables', [])) > 0,
                                'has_images': len(processed.get('images', [])) > 0,
                                'page_count': processed.get('metadata', {}).get('page_count', 1)
                            }
                        )
                        all_documents.append(doc)
                        file_to_chunks[str(file_path)] = doc  # Track for later
            
            if not all_documents:
                return {
                    "status": "warning",
                    "message": "No documents found in the documents folder",
                    "documents_indexed": 0
                }
            
            logger.info(f"Loaded {len(all_documents)} documents total")
            
            # Split documents into chunks
            logger.info("Splitting documents into chunks...")
            texts = self.text_splitter.split_documents(all_documents)
            logger.info(f"Created {len(texts)} text chunks from {len(all_documents)} documents")
            
            # Track chunks per file for document tracker
            chunks_per_file = {}
            for chunk in texts:
                source = chunk.metadata.get('source', '')
                if source not in chunks_per_file:
                    chunks_per_file[source] = 0
                chunks_per_file[source] += 1
            
            # Create or update vector store
            if self.vectorstore is None:
                logger.info("Creating new vector store...")
                self.vectorstore = Chroma.from_documents(
                    documents=texts,
                    embedding=self.embeddings,
                    persist_directory=self.config['chromadb_config']['persist_directory'],
                    collection_name=self.config['chromadb_config']['collection_name']
                )
            else:
                logger.info("Adding documents to existing vector store...")
                self.vectorstore.add_documents(texts)
            
            # Persist the vector store
            self.vectorstore.persist()
            logger.info("Vector store persisted successfully")
            
            # Phase 2.1: Build BM25 index
            logger.info("Building BM25 index for hybrid search...")
            self._build_bm25_index(texts)
            
            # Update document tracker for all indexed files
            for file_path, chunk_count in chunks_per_file.items():
                self.doc_tracker.mark_as_indexed(file_path, chunks_created=chunk_count)
            logger.info(f"Updated document tracker for {len(chunks_per_file)} files")
            
            return {
                "status": "success",
                "message": f"Successfully indexed {len(all_documents)} documents with enhanced processing",
                "documents_indexed": len(all_documents),
                "total_chunks": len(texts),
                "features_used": {
                    "table_extraction": self.enhanced_processor.extract_tables,
                    "image_processing": self.enhanced_processor.extract_images,
                    "ocr_enabled": self.enhanced_processor.ocr_enabled,
                    "hybrid_search": self.config['search_config'].get('search_mode', 'hybrid') == 'hybrid'
                }
            }
            
        except Exception as e:
            logger.error(f"Error during document indexing: {e}")
            return {
                "status": "error",
                "message": f"Failed to index documents: {str(e)}",
                "documents_indexed": 0
            }
    
    def _load_bm25_index(self):
        """Load existing BM25 index from disk"""
        try:
            if os.path.exists(self.bm25_index_path):
                with open(self.bm25_index_path, 'rb') as f:
                    data = pickle.load(f)
                    self.bm25_index = data['index']
                    self.bm25_documents = data['documents']
                logger.info(f"Loaded BM25 index with {len(self.bm25_documents)} documents")
        except Exception as e:
            logger.warning(f"Could not load BM25 index: {e}")
    
    def _save_bm25_index(self):
        """Save BM25 index to disk"""
        try:
            os.makedirs(os.path.dirname(self.bm25_index_path), exist_ok=True)
            with open(self.bm25_index_path, 'wb') as f:
                pickle.dump({
                    'index': self.bm25_index,
                    'documents': self.bm25_documents
                }, f)
            logger.info("BM25 index saved successfully")
        except Exception as e:
            logger.warning(f"Could not save BM25 index: {e}")
    
    def _build_bm25_index(self, documents: List[Document]):
        """Build BM25 index from documents"""
        # Tokenize documents for BM25
        tokenized_docs = []
        self.bm25_documents = []
        
        for doc in documents:
            # Simple tokenization (can be improved with NLTK or spaCy)
            tokens = doc.page_content.lower().split()
            tokenized_docs.append(tokens)
            self.bm25_documents.append(doc)
        
        # Create BM25 index
        self.bm25_index = BM25Okapi(tokenized_docs)
        logger.info(f"Built BM25 index with {len(documents)} documents")
        
        # Save the index
        self._save_bm25_index()
    
    def _keyword_search(self, query: str, k: int = 5) -> List[tuple]:
        """Perform keyword-based search using BM25"""
        if self.bm25_index is None:
            logger.warning("BM25 index not available, falling back to semantic search")
            return []
        
        # Tokenize query
        query_tokens = query.lower().split()
        
        # Get BM25 scores
        scores = self.bm25_index.get_scores(query_tokens)
        
        # Get top k documents
        top_indices = np.argsort(scores)[::-1][:k]
        
        results = []
        for idx in top_indices:
            if scores[idx] > 0:  # Only include documents with positive scores
                results.append((self.bm25_documents[idx], 1.0 - (scores[idx] / (scores[idx] + 1))))
        
        return results
    
    def _hybrid_search(self, query: str, k: int = 5) -> List[tuple]:
        """Perform hybrid search combining semantic and keyword search"""
        search_mode = self.config['search_config'].get('search_mode', 'hybrid')
        
        if search_mode == 'keyword':
            # Keyword search only
            return self._keyword_search(query, k)
        elif search_mode == 'semantic':
            # Semantic search only (existing behavior)
            return self.vectorstore.similarity_search_with_score(query, k=k)
        else:
            # Hybrid search
            semantic_weight = self.config['search_config'].get('hybrid_weights', {}).get('semantic', 0.7)
            keyword_weight = self.config['search_config'].get('hybrid_weights', {}).get('keyword', 0.3)
            
            # Get results from both methods
            semantic_results = []
            keyword_results = []
            
            try:
                # Semantic search
                semantic_results = self.vectorstore.similarity_search_with_score(query, k=k*2)
            except Exception as e:
                logger.warning(f"Semantic search failed: {e}")
            
            try:
                # Keyword search
                keyword_results = self._keyword_search(query, k=k*2)
            except Exception as e:
                logger.warning(f"Keyword search failed: {e}")
            
            # Combine and re-rank results
            combined_scores = {}
            all_docs = {}
            
            # Add semantic results
            for doc, score in semantic_results:
                doc_id = doc.page_content[:100]  # Use first 100 chars as ID
                combined_scores[doc_id] = combined_scores.get(doc_id, 0) + (1 - score) * semantic_weight
                all_docs[doc_id] = doc
            
            # Add keyword results
            for doc, score in keyword_results:
                doc_id = doc.page_content[:100]
                combined_scores[doc_id] = combined_scores.get(doc_id, 0) + (1 - score) * keyword_weight
                all_docs[doc_id] = doc
            
            # Sort by combined score
            sorted_results = sorted(combined_scores.items(), key=lambda x: x[1], reverse=True)
            
            # Return top k results
            final_results = []
            for doc_id, score in sorted_results[:k]:
                final_results.append((all_docs[doc_id], 1 - score))  # Convert back to distance
            
            return final_results
    
    def search_documents(self, query: str, k: int = 5) -> str:
        """
        Search through indexed PDF and text documents for relevant information.
        Use this when the user asks questions about their documents.
        Now supports hybrid search (semantic + keyword) for better accuracy.
        
        Args:
            query: The search query
            k: Number of results to return (defaults to 5)
            
        Returns:
            Formatted string with search results
        """
        try:
            if self.vectorstore is None:
                persist_dir = self.config['chromadb_config']['persist_directory']
                if os.path.exists(persist_dir):
                    self.vectorstore = Chroma(
                        persist_directory=persist_dir,
                        embedding_function=self.embeddings,
                        collection_name=self.config['chromadb_config']['collection_name']
                    )
                    logger.info(f"Loaded existing vector store from {persist_dir}")
                    # Also load BM25 index if not loaded
                    if self.bm25_index is None:
                        self._load_bm25_index()
                else:
                    return "No documents indexed yet. Please run 'index_documents' first."
            
            # Use the config value if k is still at default
            if k == 5:
                k = self.config['search_config']['max_results']
            
            # Phase 2.1: Use hybrid search
            search_mode = self.config['search_config'].get('search_mode', 'hybrid')
            logger.info(f"Performing {search_mode} search for query: '{query}'")
            
            # Query expansion for better coverage
            expanded_queries = self._expand_query(query)
            all_results = []
            
            for expanded_query in expanded_queries:
                # Use hybrid search method
                results = self._hybrid_search(expanded_query, k=k)
                all_results.extend(results)
            
            # Deduplicate and sort by relevance
            unique_results = []
            seen_chunks = set()
            for doc, score in sorted(all_results, key=lambda x: x[1]):
                chunk_key = (doc.metadata.get('source', ''), doc.page_content[:100])
                if chunk_key not in seen_chunks:
                    seen_chunks.add(chunk_key)
                    unique_results.append((doc, score))
                    if len(unique_results) >= k:
                        break
            
            # Filter by relevance threshold
            relevance_threshold = self.config['search_config'].get('relevance_threshold', 0.3)
            filtered_results = [
                (doc, score) for doc, score in unique_results 
                if (1 - score) >= relevance_threshold
            ]
            
            if not filtered_results:
                # If no results meet threshold, return top 3 anyway
                filtered_results = unique_results[:min(3, len(unique_results))]
                if filtered_results:
                    return self._format_results(filtered_results, query, low_relevance=True)
                else:
                    return f"No relevant documents found for query: '{query}'\nTry rephrasing your question or indexing more documents."
            
            return self._format_results(filtered_results, query)
            
        except Exception as e:
            logger.error(f"Error during document search: {e}")
            return f"An error occurred during search: {str(e)}"
    
    def _expand_query(self, query: str) -> List[str]:
        """
        Expand query for better search coverage
        """
        expanded = [query]  # Original query
        
        # Add variations for common patterns
        query_lower = query.lower()
        
        # If asking about specific metrics, add both singular and plural
        if any(word in query_lower for word in ['revenue', 'earning', 'profit', 'loss', 'sale']):
            # Add financial-specific expansions
            if 'revenue' in query_lower:
                expanded.append(query.replace('revenue', 'revenues'))
                expanded.append(query + " financial results")
            if 'earning' in query_lower:
                expanded.append(query.replace('earning', 'earnings'))
                expanded.append(query + " financial performance")
        
        # For question words, try statement form too
        if query_lower.startswith(('what', 'how', 'why', 'when', 'where')):
            # Convert question to statement form for better embedding match
            if query_lower.startswith('what is'):
                statement = query.replace('What is', '').replace('what is', '').strip('?')
                expanded.append(statement)
            elif query_lower.startswith('how'):
                statement = query.replace('How', '').replace('how', '').strip('?')
                expanded.append(statement)
        
        # Remove duplicates while preserving order
        seen = set()
        unique_expanded = []
        for q in expanded:
            if q not in seen:
                seen.add(q)
                unique_expanded.append(q)
        
        logger.debug(f"Expanded query from '{query}' to: {unique_expanded}")
        return unique_expanded
    
    def _format_results(self, results: List[tuple], query: str, low_relevance: bool = False) -> str:
        """
        Format search results for display
        """
        formatted_results = []
        
        if low_relevance:
            formatted_results.append(f"⚠️ Results have low relevance scores for query: '{query}'")
            formatted_results.append("Consider rephrasing your question for better results.")
        else:
            formatted_results.append(f"Found {len(results)} relevant documents for query: '{query}'")
        
        formatted_results.append("\n" + "="*60 + "\n")
        
        for i, (doc, score) in enumerate(results, 1):
            relevance = 1 - score  # Convert distance to similarity
            
            # Add relevance indicator
            if relevance >= 0.8:
                relevance_indicator = "🟢 High"
            elif relevance >= 0.5:
                relevance_indicator = "🟡 Medium"
            else:
                relevance_indicator = "🔴 Low"
            
            formatted_results.append(f"**Result {i}** ({relevance_indicator} Relevance: {relevance:.2f})")
            
            # Extract source info
            source = doc.metadata.get('source', 'Unknown')
            page = doc.metadata.get('page', None)
            if page is not None:
                formatted_results.append(f"Source: {source} (Page {page + 1})")
            else:
                formatted_results.append(f"Source: {source}")
            
            # Smart content extraction - try to get complete sentences
            content = doc.page_content.strip()
            
            # If content is short enough, show it all
            if len(content) <= 800:
                formatted_results.append(f"Content:\n{content}")
            else:
                # Try to find natural break points
                sentences = content.split('. ')
                truncated_content = ""
                for sentence in sentences:
                    if len(truncated_content) + len(sentence) < 750:
                        truncated_content += sentence + ". "
                    else:
                        break
                
                if truncated_content:
                    formatted_results.append(f"Content:\n{truncated_content.strip()}...")
                else:
                    # Fallback to simple truncation
                    formatted_results.append(f"Content:\n{content[:750]}...")
            
            formatted_results.append("\n" + "-"*40 + "\n")
        
        return "\n".join(formatted_results)
    
    def add_single_document(self, file_path: str) -> str:
        """
        Add a single document to the vector database.
        Provide the file path as argument.
        
        Args:
            file_path: Path to the document to add
            
        Returns:
            String message with status
        """
        try:
            if not os.path.exists(file_path):
                return f"Error: File not found: {file_path}"
            
            # Check if already indexed using tracker
            if self.doc_tracker.is_document_indexed(file_path):
                if not self.doc_tracker.has_document_changed(file_path):
                    return f"Document {os.path.basename(file_path)} is already indexed and hasn't changed."
                else:
                    logger.info(f"Document {os.path.basename(file_path)} has changed, re-indexing...")
            
            # Check file extension
            file_ext = Path(file_path).suffix.lower()
            allowed_formats = self.config['document_config']['allowed_formats']
            
            # Also check image formats if image processing is enabled
            if self.config.get('document_processing', {}).get('process_image_files', False):
                allowed_formats = allowed_formats + ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff']
            
            if file_ext not in allowed_formats:
                return f"Error: Unsupported file format: {file_ext}"
            
            # Load the document using enhanced processor for better handling
            if file_ext in ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff']:
                # Use enhanced processor for images
                processed_result = self.enhanced_processor.process_document(file_path)
                # Convert to Document object
                if processed_result and processed_result.get('text'):
                    doc = Document(
                        page_content=processed_result['text'],
                        metadata={
                            'source': file_path,
                            'type': 'image',
                            **processed_result.get('metadata', {})
                        }
                    )
                    documents = [doc]
                else:
                    return f"Error: No text could be extracted from image: {file_path}"
            elif file_ext == '.pdf':
                # Use enhanced processor for PDFs to get tables and images
                processed_result = self.enhanced_processor.process_document(file_path)
                # Convert to Document object
                if processed_result and processed_result.get('text'):
                    # Combine text with table content if available
                    full_text = processed_result['text']
                    if processed_result.get('tables'):
                        for table in processed_result['tables']:
                            full_text += f"\n\n[Table on page {table.get('page', 'unknown')}]\n{table.get('content', '')}"
                    
                    doc = Document(
                        page_content=full_text,
                        metadata={
                            'source': file_path,
                            **processed_result.get('metadata', {})
                        }
                    )
                    documents = [doc]
                else:
                    return f"Error: No text could be extracted from PDF: {file_path}"
            elif file_ext == '.txt':
                loader = TextLoader(file_path)
                documents = loader.load()
            else:
                return f"Error: Unsupported file format: {file_ext}"
            
            if not documents:
                return f"Error: No content found in document: {file_path}"
            
            # Split into chunks
            chunks = self.text_splitter.split_documents(documents)
            
            # Add to vector store
            if self.vectorstore is None:
                self._initialize_vectorstore()
            
            self.vectorstore.add_documents(chunks)
            self.vectorstore.persist()
            
            # Update BM25 index if it exists
            if self.bm25_index is not None:
                self._update_bm25_index_incremental(chunks)
                self._save_bm25_index()
            
            # Mark as indexed in tracker
            self.doc_tracker.mark_as_indexed(file_path, chunks_created=len(chunks))
            
            return f"Successfully added {os.path.basename(file_path)} to the database. Created {len(chunks)} chunks."
            
        except Exception as e:
            logger.error(f"Error adding document: {e}")
            return f"Error adding document: {str(e)}"
    
    def get_statistics(self) -> str:
        """
        Get statistics about indexed documents, including names and counts.
        Use this when asked about what documents are available or indexed.
        
        Returns:
            Formatted string with document statistics and names
        """
        try:
            # Get documents in folder
            docs_in_folder = []
            for format_type in self.config['document_config']['allowed_formats']:
                pattern = f"*{format_type}"
                docs_in_folder.extend(Path(self.documents_path).glob(f"**/{pattern}"))
            
            # Format document list
            doc_list = []
            for doc_path in docs_in_folder:
                doc_list.append(f"  • {doc_path.name}")
            
            # Get vector store statistics
            if self.vectorstore is None:
                chunks_info = "Vector store not initialized - no documents indexed yet."
                total_chunks = 0
            else:
                try:
                    collection = self.vectorstore._collection
                    total_chunks = collection.count()
                    
                    # Get unique sources from the vector store
                    results = collection.get()
                    unique_sources = set()
                    if results and 'metadatas' in results:
                        for metadata in results['metadatas']:
                            if metadata and 'source' in metadata:
                                # Extract just the filename from the path
                                source = metadata['source']
                                if '/' in source:
                                    source = source.split('/')[-1]
                                unique_sources.add(source)
                    
                    indexed_docs_list = "\n".join([f"  • {source}" for source in sorted(unique_sources)])
                    chunks_info = f"Total chunks in database: {total_chunks}"
                    
                except Exception as e:
                    logger.warning(f"Could not get vector store details: {e}")
                    chunks_info = "Vector store statistics unavailable"
                    indexed_docs_list = ""
                    total_chunks = 0
            
            # Build response
            response_parts = []
            
            response_parts.append("📊 **Document Statistics**\n")
            response_parts.append("="*50 + "\n")
            
            # Documents in folder
            response_parts.append(f"\n📁 **Documents in {self.documents_path}:**")
            if doc_list:
                response_parts.append("\n".join(doc_list))
                response_parts.append(f"\nTotal: {len(doc_list)} document(s)")
            else:
                response_parts.append("  No documents found in folder")
            
            # Indexed documents
            response_parts.append(f"\n\n🔍 **Indexed Documents in Vector Database:**")
            if self.vectorstore and total_chunks > 0:
                if indexed_docs_list:
                    response_parts.append(indexed_docs_list)
                response_parts.append(f"\n{chunks_info}")
                response_parts.append(f"Ready for searching: ✅")
            else:
                response_parts.append("  No documents indexed yet")
                response_parts.append("  Use 'load_and_index_documents' to index the documents")
            
            return "\n".join(response_parts)
            
        except Exception as e:
            logger.error(f"Error getting statistics: {e}")
            return f"Error getting document statistics: {str(e)}" 