"""
Neo4j RAG Tools for PDF Agent
Replaces ChromaDB with Neo4j for vector search and document management.
Uses HuggingFace embeddings (same as Insight Agent).
"""

import os
import logging
from typing import List, Dict, Any, Optional
from pathlib import Path
import yaml

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class Neo4jRAGTool:
    """
    RAG Tool using Neo4j for document retrieval.
    Provides semantic search over document chunks stored in Neo4j.
    """
    
    def __init__(self, config_path: str = None):
        """Initialize the Neo4j RAG tool with optional auto-indexing."""
        if config_path is None:
            config_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'config.yaml')
        
        self.config = self._load_config(config_path)
        self.documents_path = self.config.get('document_config', {}).get('documents_path', './Documents')
        self._client = None
        self._ingester = None
        
        # Check if auto-indexing is enabled
        doc_config = self.config.get('document_config', {})
        if doc_config.get('auto_index_on_startup', False):
            self._auto_index_new_documents()
        
        logger.info("Neo4jRAGTool initialized")
    
    def _auto_index_new_documents(self):
        """Check for and index new documents on startup."""
        logger.info("🔍 Checking for new documents to index...")
        
        try:
            docs_path = Path(self.documents_path)
            if not docs_path.exists():
                logger.warning(f"Documents folder not found: {self.documents_path}")
                return
            
            # Supported extensions
            extensions = ['.pdf', '.txt', '.md', '.jpg', '.jpeg', '.png']
            files = []
            for ext in extensions:
                files.extend(docs_path.glob(f"**/*{ext}"))
            
            if not files:
                logger.info("No documents found in folder")
                return
            
            # Get already indexed files from Neo4j
            indexed_hashes = set()
            try:
                client = self._get_client()
                result = client.run_query("MATCH (d:Document) RETURN d.hash as hash")
                indexed_hashes = {r["hash"] for r in result if r.get("hash")}
            except Exception as e:
                logger.warning(f"Could not check indexed documents: {e}")
            
            # Index new files only
            ingester = self._get_ingester()
            indexed = 0
            skipped = 0
            
            for file_path in files:
                try:
                    result = ingester.ingest_document(str(file_path))
                    if result.get("status") == "success":
                        indexed += 1
                        logger.info(f"  ✅ Indexed: {file_path.name}")
                    elif result.get("status") == "skipped":
                        skipped += 1
                except Exception as e:
                    logger.warning(f"  ❌ Error indexing {file_path.name}: {e}")
            
            if indexed > 0:
                logger.info(f"📚 Auto-indexed {indexed} new document(s), skipped {skipped} existing")
            else:
                logger.info(f"✓ All {skipped} document(s) already indexed")
                
        except Exception as e:
            logger.error(f"Error in auto-indexing: {e}")
    
    def _load_config(self, config_path: str) -> Dict:
        """Load configuration from YAML file."""
        try:
            with open(config_path, 'r') as f:
                config = yaml.safe_load(f)
                logger.info(f"Configuration loaded from {config_path}")
                return config
        except Exception as e:
            logger.warning(f"Could not load config: {e}, using defaults")
            return {}
    
    def _get_client(self):
        """Lazy load Neo4j client."""
        if self._client is None:
            from neo4j_backend.client import get_client
            self._client = get_client()
        return self._client
    
    def _get_ingester(self):
        """Lazy load UnifiedIngester."""
        if self._ingester is None:
            from neo4j_backend.ingestion import UnifiedIngester
            self._ingester = UnifiedIngester()
        return self._ingester
    
    def search_documents(self, query: str, k: int = 5) -> str:
        """
        Search through indexed documents for relevant information.
        Uses Neo4j vector similarity search on chunk embeddings.
        
        Args:
            query: The search query
            k: Number of results to return (defaults to 5)
        
        Returns:
            Formatted string with search results including source references.
        """
        try:
            # Get embedding for query
            from neo4j_backend.ingestion import embed_text
            query_embedding = embed_text(query)
            
            # Vector search on chunks
            search_query = """
            CALL db.index.vector.queryNodes('chunk_embeddings', $k, $embedding)
            YIELD node, score
            MATCH (d:Document)-[:CONTAINS]->(node)
            RETURN {
                text: node.text,
                document_title: d.title,
                document_path: d.path,
                domain: d.domain,
                score: score
            } as result
            ORDER BY result.score DESC
            """
            
            results = self._get_client().run_query(search_query, {
                "embedding": query_embedding,
                "k": k
            })
            
            if not results:
                return f"No documents found matching: '{query}'. Try a different search term."
            
            # Format results with source references
            output = [f"**Search Results for: \"{query}\"**\n"]
            output.append(f"Found {len(results)} relevant excerpts:\n")
            
            for i, r in enumerate(results, 1):
                result = r["result"]
                score = result.get("score", 0)
                title = result.get("document_title", "Unknown")
                path = result.get("document_path", "")
                text = result.get("text", "")[:300]  # Limit text length
                
                output.append(f"**Result {i}** (relevance: {score:.3f})")
                output.append(f"📄 **Source:** {title}")
                output.append(f"   **Path:** {path}")
                output.append(f"   \"{text}...\"")
                output.append("")
            
            return "\n".join(output)
            
        except Exception as e:
            logger.error(f"Error in search_documents: {e}")
            return f"Error searching documents: {str(e)}"
    
    def load_and_index_documents(self, clear_existing: bool = False) -> str:
        """
        Load and index documents from the documents folder into Neo4j.
        Uses UnifiedIngester for consistent processing.
        
        Args:
            clear_existing: If True, clear existing documents before indexing
        
        Returns:
            Status message with indexing results.
        """
        try:
            if clear_existing:
                self.clear_index()
            
            # Find all documents to index
            docs_path = Path(self.documents_path)
            if not docs_path.exists():
                return f"Documents folder not found: {self.documents_path}"
            
            # Get supported extensions
            extensions = ['.pdf', '.txt', '.md']
            files = []
            for ext in extensions:
                files.extend(docs_path.glob(f"**/*{ext}"))
            
            if not files:
                return f"No documents found in {self.documents_path}"
            
            # Index each file
            ingester = self._get_ingester()
            indexed = 0
            skipped = 0
            errors = []
            
            for file_path in files:
                try:
                    result = ingester.ingest_document(str(file_path))
                    if result.get("status") == "success":
                        indexed += 1
                    elif result.get("status") == "skipped":
                        skipped += 1
                    else:
                        errors.append(f"{file_path.name}: {result.get('message', 'Unknown error')}")
                except Exception as e:
                    errors.append(f"{file_path.name}: {str(e)}")
            
            # Build result message
            output = [f"**Indexing Complete**\n"]
            output.append(f"✅ Indexed: {indexed} documents")
            output.append(f"⏭️ Skipped (already indexed): {skipped}")
            
            if errors:
                output.append(f"\n❌ Errors ({len(errors)}):")
                for err in errors[:5]:  # Show first 5 errors
                    output.append(f"  • {err}")
            
            return "\n".join(output)
            
        except Exception as e:
            logger.error(f"Error in load_and_index_documents: {e}")
            return f"Error indexing documents: {str(e)}"
    
    def add_single_document(self, file_path: str) -> str:
        """
        Add a single document to the Neo4j index.
        
        Args:
            file_path: Path to the document to add
        
        Returns:
            Status message.
        """
        try:
            path = Path(file_path)
            if not path.exists():
                return f"File not found: {file_path}"
            
            ingester = self._get_ingester()
            result = ingester.ingest_document(str(path))
            
            if result.get("status") == "success":
                return f"✅ Successfully indexed: {path.name}\n   Chunks created: {result.get('chunks', 0)}"
            elif result.get("status") == "skipped":
                return f"⏭️ Document already indexed: {path.name}"
            else:
                return f"❌ Error indexing {path.name}: {result.get('message', 'Unknown error')}"
                
        except Exception as e:
            logger.error(f"Error in add_single_document: {e}")
            return f"Error adding document: {str(e)}"
    
    def get_statistics(self) -> str:
        """
        Get statistics about indexed documents.
        
        Returns:
            Formatted string with document statistics and names.
        """
        try:
            client = self._get_client()
            
            # Get document count and list
            doc_query = """
            MATCH (d:Document)
            RETURN d.title as title, d.path as path, d.domain as domain
            ORDER BY d.title
            """
            docs = client.run_query(doc_query)
            
            # Get chunk count
            chunk_query = "MATCH (c:Chunk) RETURN count(c) as count"
            chunk_result = client.run_query(chunk_query)
            chunk_count = chunk_result[0]["count"] if chunk_result else 0
            
            # Get available files in folder
            docs_path = Path(self.documents_path)
            available_files = []
            if docs_path.exists():
                for ext in ['.pdf', '.txt', '.md']:
                    available_files.extend([f.name for f in docs_path.glob(f"*{ext}")])
            
            # Format output
            output = ["**Document Statistics**\n"]
            output.append(f"📊 **Indexed:** {len(docs)} documents, {chunk_count} chunks")
            output.append(f"📁 **Available in folder:** {len(available_files)} files\n")
            
            if docs:
                output.append("**Indexed Documents:**")
                for doc in docs:
                    title = doc.get("title", "Unknown")
                    domain = doc.get("domain", "")
                    domain_str = f" [{domain}]" if domain else ""
                    output.append(f"  • {title}{domain_str}")
                    output.append(f"    📄 Path: {doc.get('path', 'N/A')}")
            
            if available_files and len(available_files) > len(docs):
                output.append(f"\n**Not Yet Indexed:**")
                indexed_titles = {d.get("title", "") for d in docs}
                for f in available_files[:10]:
                    if f not in indexed_titles:
                        output.append(f"  • {f}")
            
            return "\n".join(output)
            
        except Exception as e:
            logger.error(f"Error in get_statistics: {e}")
            return f"Error getting statistics: {str(e)}"
    
    def clear_index(self) -> str:
        """
        Clear all indexed documents and chunks from Neo4j.
        WARNING: This will delete all document data!
        
        Returns:
            Status message.
        """
        try:
            client = self._get_client()
            
            # Delete chunks first (they reference documents)
            chunk_delete = "MATCH (c:Chunk) DETACH DELETE c"
            client.run_query(chunk_delete)
            
            # Delete documents
            doc_delete = "MATCH (d:Document) DETACH DELETE d"
            client.run_query(doc_delete)
            
            # Note: We don't delete Concepts/People as they may be from transcripts
            
            return "✅ Index cleared. All documents and chunks have been removed from Neo4j."
            
        except Exception as e:
            logger.error(f"Error in clear_index: {e}")
            return f"Error clearing index: {str(e)}"


def get_neo4j_rag_tool(config_path: str = None) -> Neo4jRAGTool:
    """Get a Neo4jRAGTool instance."""
    return Neo4jRAGTool(config_path)
