"""
Unified Ingestion Pipeline for Neo4j Knowledge Graph.
Handles both Zettelkasten-structured transcripts and raw documents.
Uses HuggingFace Inference API for embeddings.
"""

import os
import logging
import hashlib
import time
from typing import Dict, Any, List, Optional
from datetime import datetime
from pathlib import Path

import frontmatter
from langchain_text_splitters import RecursiveCharacterTextSplitter

from .client import get_client, Neo4jClient

logger = logging.getLogger(__name__)

# Configuration
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

# Lazy-loaded HuggingFace client
_hf_client = None


def _get_hf_client():
    """Get or create HuggingFace InferenceClient."""
    global _hf_client
    if _hf_client is None:
        from huggingface_hub import InferenceClient
        hf_token = os.getenv("HF_TOKEN") or os.getenv("HUGGINGFACE_TOKEN")
        if not hf_token:
            raise ValueError("HF_TOKEN environment variable required for HuggingFace API")
        _hf_client = InferenceClient(token=hf_token)
        logger.info("✅ HuggingFace InferenceClient initialized")
    return _hf_client


def embed_text(text: str, max_retries: int = 3, base_delay: float = 1.0) -> List[float]:
    """Embed a single text using HuggingFace Inference API."""
    client = _get_hf_client()
    
    for attempt in range(max_retries):
        try:
            result = client.feature_extraction(text, model=EMBEDDING_MODEL)
            # result is numpy array, convert to list
            if hasattr(result, 'flatten'):
                return result.flatten().tolist()
            return list(result)
        except Exception as e:
            if attempt < max_retries - 1:
                delay = base_delay * (2 ** attempt)
                logger.warning(f"⏳ HF API retry {attempt + 1}/{max_retries}: {e}")
                time.sleep(delay)
            else:
                raise Exception(f"HF API failed after {max_retries} attempts: {e}")


def embed_texts_batch(texts: List[str]) -> List[List[float]]:
    """Embed multiple texts using HuggingFace Inference API."""
    return [embed_text(text) for text in texts]


class UnifiedIngester:
    """
    Ingests documents into Neo4j with unified handling for:
    - Zettelkasten transcripts (.md with YAML frontmatter)
    - Raw documents (.pdf, .txt, images)
    """
    
    def __init__(self, config_path: str = "./config.yaml"):
        self.client = get_client(config_path)
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=2000,
            chunk_overlap=400,
            separators=["\n\n", "\n", ". ", " ", ""]
        )
        
        # Track what's already indexed
        self._indexed_hashes = self._load_indexed_hashes()
    
    def _load_indexed_hashes(self) -> set:
        """Load hashes of already-indexed documents from Neo4j"""
        try:
            result = self.client.run_query(
                "MATCH (d:Document) RETURN d.hash as hash"
            )
            return {r["hash"] for r in result if r["hash"]}
        except:
            return set()
    
    def _compute_hash(self, filepath: str) -> str:
        """Compute SHA256 hash of a file"""
        with open(filepath, "rb") as f:
            return hashlib.sha256(f.read()).hexdigest()
    
    def _is_zettelkasten(self, filepath: str) -> bool:
        """Check if file is a Zettelkasten-structured markdown"""
        if not filepath.endswith('.md'):
            return False
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read(500)  # Check first 500 chars
                return content.startswith('---')
        except:
            return False
    
    def ingest_document(self, filepath: str, force: bool = False) -> Dict[str, Any]:
        """
        Ingest a single document into Neo4j.
        Returns statistics about what was created.
        """
        filepath = os.path.abspath(filepath)
        file_hash = self._compute_hash(filepath)
        
        # Skip if already indexed
        if file_hash in self._indexed_hashes and not force:
            logger.info(f"⏭️ Skipping already indexed: {os.path.basename(filepath)}")
            return {"status": "skipped", "reason": "already_indexed"}
        
        # Route to appropriate handler
        if self._is_zettelkasten(filepath):
            result = self._ingest_zettelkasten(filepath, file_hash)
        else:
            result = self._ingest_raw_document(filepath, file_hash)
        
        self._indexed_hashes.add(file_hash)
        return result
    
    def _ingest_zettelkasten(self, filepath: str, file_hash: str) -> Dict[str, Any]:
        """Ingest a Zettelkasten-structured markdown file"""
        logger.info(f"📚 Ingesting Zettelkasten: {os.path.basename(filepath)}")
        
        # Parse frontmatter and content
        with open(filepath, 'r', encoding='utf-8') as f:
            post = frontmatter.load(f)
        
        metadata = dict(post.metadata)
        content = post.content
        
        stats = {
            "document": 0,
            "chunks": 0,
            "concepts": 0,
            "people": 0,
            "relationships": 0,
            "cross_domain_insights": 0
        }
        
        # Create Document node
        doc_id = metadata.get("note_id", os.path.basename(filepath))
        self.client.run_query("""
            MERGE (d:Document {id: $id})
            SET d.title = $title,
                d.path = $path,
                d.hash = $hash,
                d.type = 'zettelkasten',
                d.domain = $domain,
                d.difficulty = $difficulty,
                d.ingested_at = datetime()
        """, {
            "id": doc_id,
            "title": metadata.get("title", os.path.basename(filepath)),
            "path": filepath,
            "hash": file_hash,
            "domain": metadata.get("classification", {}).get("primary_domain", "Unknown"),
            "difficulty": metadata.get("classification", {}).get("difficulty_level", "Unknown")
        })
        stats["document"] = 1
        
        # Create Domain node and link
        domain = metadata.get("classification", {}).get("primary_domain")
        if domain:
            self.client.run_query("""
                MERGE (dom:Domain {name: $domain})
                WITH dom
                MATCH (d:Document {id: $doc_id})
                MERGE (d)-[:IN_DOMAIN]->(dom)
            """, {"domain": domain, "doc_id": doc_id})
        
        # Create Chunks with embeddings
        chunks = self.text_splitter.split_text(content)
        for i, chunk_text in enumerate(chunks):
            embedding = embed_text(chunk_text)
            self.client.run_query("""
                MATCH (d:Document {id: $doc_id})
                CREATE (c:Chunk {
                    id: $chunk_id,
                    text: $text,
                    embedding: $embedding,
                    chunk_index: $index
                })
                CREATE (d)-[:CONTAINS]->(c)
            """, {
                "doc_id": doc_id,
                "chunk_id": f"{doc_id}_chunk_{i}",
                "text": chunk_text,
                "embedding": embedding,
                "index": i
            })
            stats["chunks"] += 1
        
        # Create Concept nodes
        concepts = metadata.get("concepts", [])
        for concept in concepts:
            concept_name = concept.get("name", "")
            if not concept_name:
                continue
            
            # Create concept with embedding
            embedding = embed_text(
                f"{concept_name}: {concept.get('definition', '')}"
            )
            
            self.client.run_query("""
                MERGE (c:Concept {name: $name})
                SET c.definition = $definition,
                    c.abstraction_level = $abstraction,
                    c.confidence = $confidence,
                    c.embedding = $embedding
                WITH c
                MATCH (d:Document {id: $doc_id})
                MERGE (d)-[:DEFINES]->(c)
            """, {
                "name": concept_name,
                "definition": concept.get("definition", ""),
                "abstraction": concept.get("abstraction_level", "Unknown"),
                "confidence": concept.get("confidence", 1.0),
                "embedding": embedding,
                "doc_id": doc_id
            })
            stats["concepts"] += 1
            
            # Link to parent concepts
            for parent in concept.get("parent_concepts", []):
                self.client.run_query("""
                    MATCH (c:Concept {name: $child})
                    MERGE (p:Concept {name: $parent})
                    MERGE (p)-[:PARENT_OF]->(c)
                """, {"child": concept_name, "parent": parent})
            
            # Link to related concepts
            for related in concept.get("related_concepts", []):
                self.client.run_query("""
                    MATCH (c:Concept {name: $concept})
                    MERGE (r:Concept {name: $related})
                    MERGE (c)-[:RELATED_TO]->(r)
                """, {"concept": concept_name, "related": related})
        
        # Create Person nodes
        people = metadata.get("entities", {}).get("people", [])
        for person in people:
            person_name = person.get("name", "")
            if not person_name:
                continue
            
            self.client.run_query("""
                MERGE (p:Person {name: $name})
                SET p.role = $role,
                    p.contribution = $contribution
                WITH p
                MATCH (d:Document {id: $doc_id})
                MERGE (d)-[:MENTIONS]->(p)
            """, {
                "name": person_name,
                "role": person.get("role", ""),
                "contribution": person.get("contribution", ""),
                "doc_id": doc_id
            })
            stats["people"] += 1
        
        # Create Relationships between concepts
        relationships = metadata.get("relationships", [])
        for rel in relationships:
            source = rel.get("source_concept", "")
            target = rel.get("target_concept", "")
            if not source or not target:
                continue
            
            self.client.run_query("""
                MATCH (s:Concept {name: $source})
                MATCH (t:Concept {name: $target})
                MERGE (s)-[r:HAS_RELATIONSHIP {type: $type}]->(t)
                SET r.strength = $strength,
                    r.evidence = $evidence,
                    r.reasoning = $reasoning
            """, {
                "source": source,
                "target": target,
                "type": rel.get("relationship_type", "relates_to"),
                "strength": rel.get("strength", 0.5),
                "evidence": rel.get("evidence", ""),
                "reasoning": rel.get("reasoning", "")
            })
            stats["relationships"] += 1
        
        # Create Cross-Domain Insights
        insights = metadata.get("cross_domain_insights", [])
        for insight in insights:
            source_concept = insight.get("source_concept", "")
            target_concept = insight.get("target_concept", "")
            if not source_concept or not target_concept:
                continue
            
            self.client.run_query("""
                MERGE (s:Concept {name: $source})
                SET s.domain = $source_domain
                MERGE (t:Concept {name: $target})
                SET t.domain = $target_domain
                MERGE (s)-[r:CROSS_DOMAIN_INSIGHT]->(t)
                SET r.connection_type = $type,
                    r.insight = $insight,
                    r.explanation = $explanation,
                    r.confidence = $confidence
            """, {
                "source": source_concept,
                "target": target_concept,
                "source_domain": insight.get("source_domain", ""),
                "target_domain": insight.get("target_domain", ""),
                "type": insight.get("connection_type", ""),
                "insight": insight.get("insight", ""),
                "explanation": insight.get("explanation", ""),
                "confidence": insight.get("confidence", 0.5)
            })
            stats["cross_domain_insights"] += 1
        
        logger.info(f"✅ Ingested {os.path.basename(filepath)}: {stats}")
        return {"status": "success", "type": "zettelkasten", "stats": stats}
    
    def _ingest_raw_document(self, filepath: str, file_hash: str) -> Dict[str, Any]:
        """Ingest a raw document (PDF, TXT, image)"""
        logger.info(f"📄 Ingesting raw document: {os.path.basename(filepath)}")
        
        # Import the existing enhanced processor
        try:
            from Pdf_agent.enhanced_document_processor import EnhancedDocumentProcessor
            import yaml
            with open("./config.yaml", 'r') as f:
                config = yaml.safe_load(f)
            processor = EnhancedDocumentProcessor(config)
        except ImportError:
            processor = None
        
        # Extract text based on file type
        ext = os.path.splitext(filepath)[1].lower()
        text = ""
        
        if ext == '.txt':
            with open(filepath, 'r', encoding='utf-8') as f:
                text = f.read()
        elif ext == '.pdf' and processor:
            result = processor.process_pdf_advanced(filepath)
            text = result.get("text", "")
            # Include table content
            for table in result.get("tables", []):
                text += f"\n\n[Table from page {table.get('page', '?')}]\n{table.get('markdown', '')}"
        elif ext in ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff'] and processor:
            result = processor.process_image_file(filepath)
            text = result.get("text", "")
        else:
            logger.warning(f"Unsupported format: {ext}")
            return {"status": "error", "reason": f"unsupported_format: {ext}"}
        
        if not text.strip():
            logger.warning(f"No text extracted from {filepath}")
            return {"status": "error", "reason": "no_text_extracted"}
        
        stats = {"document": 0, "chunks": 0}
        
        # Create Document node
        doc_id = os.path.basename(filepath).replace('.', '_')
        self.client.run_query("""
            MERGE (d:Document {id: $id})
            SET d.title = $title,
                d.path = $path,
                d.hash = $hash,
                d.type = 'raw',
                d.format = $format,
                d.ingested_at = datetime()
        """, {
            "id": doc_id,
            "title": os.path.basename(filepath),
            "path": filepath,
            "hash": file_hash,
            "format": ext
        })
        stats["document"] = 1
        
        # Create Chunks with embeddings
        chunks = self.text_splitter.split_text(text)
        for i, chunk_text in enumerate(chunks):
            embedding = embed_text(chunk_text)
            self.client.run_query("""
                MATCH (d:Document {id: $doc_id})
                CREATE (c:Chunk {
                    id: $chunk_id,
                    text: $text,
                    embedding: $embedding,
                    chunk_index: $index
                })
                CREATE (d)-[:CONTAINS]->(c)
            """, {
                "doc_id": doc_id,
                "chunk_id": f"{doc_id}_chunk_{i}",
                "text": chunk_text,
                "embedding": embedding,
                "index": i
            })
            stats["chunks"] += 1
        
        logger.info(f"✅ Ingested {os.path.basename(filepath)}: {stats}")
        return {"status": "success", "type": "raw", "stats": stats}
    
    def ingest_folder(self, folder_path: str, force: bool = False) -> Dict[str, Any]:
        """Ingest all documents in a folder"""
        folder = Path(folder_path)
        if not folder.exists():
            return {"status": "error", "reason": f"Folder not found: {folder_path}"}
        
        # Supported extensions
        extensions = {'.md', '.pdf', '.txt', '.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff'}
        
        files = [f for f in folder.rglob('*') if f.suffix.lower() in extensions]
        
        results = {
            "total": len(files),
            "success": 0,
            "skipped": 0,
            "failed": 0,
            "details": []
        }
        
        for filepath in files:
            try:
                result = self.ingest_document(str(filepath), force=force)
                if result["status"] == "success":
                    results["success"] += 1
                elif result["status"] == "skipped":
                    results["skipped"] += 1
                else:
                    results["failed"] += 1
                results["details"].append({
                    "file": str(filepath.name),
                    **result
                })
            except Exception as e:
                logger.error(f"Error ingesting {filepath}: {e}")
                results["failed"] += 1
                results["details"].append({
                    "file": str(filepath.name),
                    "status": "error",
                    "reason": str(e)
                })
        
        logger.info(f"📊 Ingestion complete: {results['success']}/{results['total']} successful")
        return results
    
    def get_ingestion_stats(self) -> Dict[str, int]:
        """Get current ingestion statistics from Neo4j"""
        return self.client.get_statistics()


# CLI interface
if __name__ == "__main__":
    import argparse
    from dotenv import load_dotenv
    load_dotenv()
    
    logging.basicConfig(level=logging.INFO)
    
    parser = argparse.ArgumentParser(description="Ingest documents into Neo4j")
    parser.add_argument("--folder", help="Folder to ingest")
    parser.add_argument("--file", help="Single file to ingest")
    parser.add_argument("--force", action="store_true", help="Re-ingest even if already indexed")
    args = parser.parse_args()
    
    ingester = UnifiedIngester()
    
    if args.file:
        result = ingester.ingest_document(args.file, force=args.force)
        print(f"Result: {result}")
    elif args.folder:
        result = ingester.ingest_folder(args.folder, force=args.force)
        print(f"Result: {result}")
    else:
        print("Please specify --folder or --file")
