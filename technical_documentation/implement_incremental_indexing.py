#!/usr/bin/env python3
"""
Quick implementation of incremental auto-indexing for the RAG system.
This can be integrated into Pdf_agent/rag_tools.py
"""

import os
import json
import hashlib
import glob
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Set, Tuple

class DocumentTracker:
    """Track which documents have been indexed to enable incremental indexing"""
    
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
                print(f"⚠️ Corrupted tracker file, creating new one")
                return {"documents": {}, "last_scan": None}
        return {"documents": {}, "last_scan": None}
    
    def _save_tracker(self):
        """Save tracker to file"""
        with open(self.tracker_path, 'w') as f:
            json.dump(self.indexed_docs, f, indent=2)
    
    def _compute_file_hash(self, filepath: str) -> str:
        """Compute SHA256 hash of file content (first 1MB for performance)"""
        sha256_hash = hashlib.sha256()
        with open(filepath, "rb") as f:
            # Read first 1MB for performance on large files
            data = f.read(1024 * 1024)
            sha256_hash.update(data)
        return sha256_hash.hexdigest()
    
    def _get_file_info(self, filepath: str) -> Dict:
        """Get file information"""
        stat = os.stat(filepath)
        return {
            "path": filepath,
            "size": stat.st_size,
            "modified": datetime.fromtimestamp(stat.st_mtime).isoformat(),
            "hash": self._compute_file_hash(filepath)
        }
    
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
    
    def get_new_documents(self, folder_path: str, extensions: List[str] = [".pdf", ".txt"]) -> List[str]:
        """Get list of documents that need indexing"""
        new_docs = []
        
        # Find all documents in folder
        for ext in extensions:
            pattern = os.path.join(folder_path, f"*{ext}")
            for filepath in glob.glob(pattern):
                if not self.is_document_indexed(filepath):
                    new_docs.append(filepath)
        
        return new_docs
    
    def get_modified_documents(self, folder_path: str, extensions: List[str] = [".pdf", ".txt"]) -> List[str]:
        """Get list of documents that have been modified"""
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
        for ext in [".pdf", ".txt", ".jpg", ".png"]:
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


def demonstrate_incremental_indexing():
    """Demonstrate how incremental indexing would work"""
    
    print("\n" + "="*60)
    print("INCREMENTAL AUTO-INDEXING DEMONSTRATION")
    print("="*60)
    
    # Initialize tracker
    tracker = DocumentTracker()
    
    # Get status
    docs_folder = "./Documents"
    status = tracker.get_status(docs_folder)
    
    print("\n📊 Current Status:")
    print(f"  Documents in folder: {status['total_in_folder']}")
    print(f"  Documents indexed: {status['total_indexed']}")
    print(f"  New documents: {status['new_documents']}")
    print(f"  Modified documents: {status['modified_documents']}")
    print(f"  Deleted documents: {status['deleted_documents']}")
    print(f"  Last scan: {status['last_scan']}")
    
    # Find new documents
    new_docs = tracker.get_new_documents(docs_folder)
    
    if new_docs:
        print(f"\n✅ Found {len(new_docs)} new document(s) to index:")
        for doc in new_docs:
            print(f"  - {os.path.basename(doc)}")
        
        print("\n🔄 Simulating indexing process...")
        for doc in new_docs:
            # Simulate indexing
            print(f"  Indexing: {os.path.basename(doc)}")
            # In real implementation, this would call:
            # self.add_single_document(doc)
            tracker.mark_as_indexed(doc, chunks_created=10)  # Simulated chunk count
        
        print("\n✅ Indexing complete!")
    else:
        print("\n✅ No new documents to index!")
    
    # Find modified documents
    modified_docs = tracker.get_modified_documents(docs_folder)
    if modified_docs:
        print(f"\n📝 Found {len(modified_docs)} modified document(s):")
        for doc in modified_docs:
            print(f"  - {os.path.basename(doc)}")
    
    # Find deleted documents
    deleted_docs = tracker.get_deleted_documents()
    if deleted_docs:
        print(f"\n🗑️ Found {len(deleted_docs)} deleted document(s):")
        for doc in deleted_docs:
            print(f"  - {os.path.basename(doc)}")
    
    # Show final status
    final_status = tracker.get_status(docs_folder)
    print("\n📊 Final Status:")
    print(f"  Documents indexed: {final_status['total_indexed']}")
    print(f"  New documents remaining: {final_status['new_documents']}")
    
    print("\n" + "="*60)
    print("💡 INTEGRATION INSTRUCTIONS:")
    print("="*60)
    print("""
1. Copy DocumentTracker class to Pdf_agent/rag_tools.py
2. In PDFRAGTool.__init__, add:
   self.doc_tracker = DocumentTracker()
   
3. Replace _should_auto_index() with:
   def _should_auto_index(self):
       new_docs = self.doc_tracker.get_new_documents(self.documents_path)
       return len(new_docs) > 0
       
4. In load_and_index_documents(), after indexing each doc:
   self.doc_tracker.mark_as_indexed(doc_path, chunks_created=len(chunks))
   
5. Add to config.yaml:
   document_config:
     incremental_indexing: true
     reindex_modified: true
    """)


def show_comparison():
    """Show comparison between current and proposed system"""
    print("\n" + "="*60)
    print("CURRENT vs INCREMENTAL INDEXING")
    print("="*60)
    
    print("\n📌 CURRENT SYSTEM:")
    print("  Startup → Check if DB empty")
    print("    ├─ Empty (0 docs) → Index ALL documents")
    print("    └─ Not Empty (43 docs) → Skip ALL indexing")
    print("\n  Problem: Can't index new documents without clearing DB!")
    
    print("\n✨ INCREMENTAL SYSTEM:")
    print("  Startup → Check tracker file")
    print("    ├─ Compare folder vs indexed")
    print("    ├─ Find new documents → Index ONLY new")
    print("    ├─ Find modified → Re-index if enabled")
    print("    └─ Find deleted → Clean up chunks")
    print("\n  Benefit: Smart, efficient, automatic!")
    
    print("\n📊 EXAMPLE SCENARIO:")
    print("  Day 1: 3 documents → Index 3 (first run)")
    print("  Day 2: +2 new documents → Index only 2 new")
    print("  Day 3: No changes → Index 0 (skip)")
    print("  Day 4: +1 new, 1 modified → Index 2")
    print("  Day 5: 1 deleted → Clean up chunks")


if __name__ == "__main__":
    # Check if indexed_documents.json exists
    if os.path.exists("./indexed_documents.json"):
        print("\n⚠️ Tracker file already exists. Contents:")
        with open("./indexed_documents.json", 'r') as f:
            data = json.load(f)
            print(f"  Indexed documents: {len(data.get('documents', {}))}")
            for name in data.get('documents', {}).keys():
                print(f"    - {name}")
    
    demonstrate_incremental_indexing()
    show_comparison() 