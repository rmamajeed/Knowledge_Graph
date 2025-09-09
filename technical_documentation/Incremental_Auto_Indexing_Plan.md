# Incremental Auto-Indexing Implementation Plan

## 🎯 Goal
Implement smart auto-indexing that detects and indexes ONLY new documents on startup, avoiding re-processing of already indexed documents.

## 📊 Current vs Proposed System

### Current System (All or Nothing)
```
Startup → Check if DB empty → 
  - Empty: Index ALL documents
  - Not Empty: Skip ALL indexing
```

### Proposed System (Incremental)
```
Startup → Compare folder vs indexed → 
  - Index ONLY new documents
  - Skip already indexed documents
```

## 🏗️ Implementation Strategy

### Option 1: Document Tracking File (Recommended)
**Approach**: Maintain a JSON manifest file tracking indexed documents

```python
# indexed_documents.json
{
  "documents": {
    "Ford-Q4-2024-Earnings.pdf": {
      "path": "./Documents/Ford-Q4-2024-Earnings.pdf",
      "indexed_at": "2025-01-05T14:23:45",
      "file_hash": "sha256:abc123...",
      "size": 2453678,
      "chunks_created": 15
    },
    "sample_test.txt": {
      "path": "./Documents/sample_test.txt",
      "indexed_at": "2025-01-05T14:23:46",
      "file_hash": "sha256:def456...",
      "size": 1234,
      "chunks_created": 2
    }
  },
  "last_scan": "2025-01-05T14:23:46",
  "total_chunks": 43
}
```

**Pros:**
- Fast lookup (O(1) for checking if document exists)
- Tracks modification (via hash comparison)
- Portable and debuggable
- Survives database corruption

**Cons:**
- Additional file to maintain
- Can get out of sync if manually edited

### Option 2: Vector Store Metadata
**Approach**: Store document info in ChromaDB metadata

```python
# Store with each chunk
metadata = {
    "source": "Ford-Q4-2024.pdf",
    "file_hash": "sha256:abc123...",
    "indexed_at": "2025-01-05T14:23:45",
    "chunk_index": 1,
    "total_chunks": 15
}
```

**Pros:**
- Single source of truth
- No sync issues

**Cons:**
- Slower to query all unique documents
- Tied to vector store implementation
- Lost if database corrupted

### Option 3: Hybrid Approach (Best)
**Combine both methods for reliability**

## 📝 Detailed Implementation Plan

### Phase 1: Core Infrastructure (2 hours)

#### 1.1 Create Document Tracker Class
```python
class DocumentTracker:
    def __init__(self, tracker_path="./indexed_documents.json"):
        self.tracker_path = tracker_path
        self.indexed_docs = self._load_tracker()
    
    def _compute_file_hash(self, filepath):
        """Compute SHA256 hash of file content"""
        pass
    
    def is_document_indexed(self, filepath):
        """Check if document is already indexed"""
        pass
    
    def has_document_changed(self, filepath):
        """Check if document content has changed"""
        pass
    
    def mark_as_indexed(self, filepath, metadata):
        """Mark document as indexed with metadata"""
        pass
    
    def get_new_documents(self, folder_path):
        """Get list of documents that need indexing"""
        pass
    
    def get_modified_documents(self, folder_path):
        """Get list of documents that have been modified"""
        pass
```

#### 1.2 Modify PDFRAGTool.__init__
```python
def __init__(self):
    # ... existing code ...
    
    # Initialize document tracker
    self.doc_tracker = DocumentTracker()
    
    # Modified auto-indexing logic
    if self.config['document_config'].get('auto_index_on_startup', False):
        self._incremental_auto_index()
```

#### 1.3 Implement Incremental Indexing
```python
def _incremental_auto_index(self):
    """Perform incremental auto-indexing of new documents only"""
    
    # Get all documents in folder
    docs_folder = self.config['document_config']['documents_path']
    
    # Get new documents
    new_docs = self.doc_tracker.get_new_documents(docs_folder)
    
    # Get modified documents (optional)
    if self.config.get('reindex_modified', False):
        modified_docs = self.doc_tracker.get_modified_documents(docs_folder)
        new_docs.extend(modified_docs)
    
    if new_docs:
        logger.info(f"Found {len(new_docs)} new/modified documents to index")
        for doc_path in new_docs:
            self.add_single_document(doc_path)
            self.doc_tracker.mark_as_indexed(doc_path, {
                'indexed_at': datetime.now().isoformat(),
                'file_hash': self._compute_hash(doc_path)
            })
    else:
        logger.info("No new documents to index")
```

### Phase 2: Advanced Features (1 hour)

#### 2.1 Handle Deletions
```python
def _handle_deleted_documents(self):
    """Remove chunks for deleted documents"""
    indexed_docs = self.doc_tracker.get_all_indexed()
    
    for doc_path in indexed_docs:
        if not os.path.exists(doc_path):
            logger.info(f"Document {doc_path} deleted, removing from index")
            self._remove_document_chunks(doc_path)
            self.doc_tracker.remove_from_index(doc_path)
```

#### 2.2 Configuration Options
```yaml
# config.yaml additions
document_config:
  auto_index_on_startup: true
  incremental_indexing: true  # New!
  reindex_modified: true      # New!
  track_deletions: true        # New!
  index_tracker_path: "./indexed_documents.json"  # New!
```

#### 2.3 Manual Tools
```python
def get_indexing_status(self):
    """Get detailed status of indexed vs available documents"""
    return {
        'indexed_documents': self.doc_tracker.get_all_indexed(),
        'available_documents': self._scan_documents_folder(),
        'new_documents': self.doc_tracker.get_new_documents(),
        'modified_documents': self.doc_tracker.get_modified_documents(),
        'deleted_documents': self.doc_tracker.get_deleted_documents()
    }

def index_new_documents_only(self):
    """Manually trigger incremental indexing"""
    self._incremental_auto_index()
```

### Phase 3: Testing & Validation (30 mins)

#### Test Scenarios
1. **Fresh Start**: No tracker file exists
2. **New Document**: Add document to folder
3. **Modified Document**: Change existing document
4. **Deleted Document**: Remove document from folder
5. **Corrupted Tracker**: Handle invalid JSON
6. **Performance**: Test with 100+ documents

## 🔄 Migration Path

### For Existing Users
1. First run creates tracker from existing index
2. Scan vector store for unique documents
3. Build initial tracker file
4. Continue with incremental indexing

```python
def _migrate_to_tracker(self):
    """One-time migration to create tracker from existing index"""
    if not os.path.exists(self.tracker_path) and self.vectorstore:
        logger.info("Migrating to document tracker system...")
        # Query all unique sources from vector store
        # Create initial tracker file
```

## 📈 Benefits

1. **Efficiency**: Only process new documents
2. **Speed**: Startup time O(n) where n = new documents
3. **Reliability**: Track document changes
4. **Transparency**: See what's indexed
5. **Control**: Fine-grained indexing options

## ⚠️ Considerations

1. **Hash Computation**: Use file modification time as quick check
2. **Large Files**: Consider chunked hashing for performance
3. **Concurrency**: Lock tracker file during updates
4. **Backup**: Keep tracker backup for recovery

## 🚀 Quick Implementation

### Minimal Version (30 mins)
Just track filenames, not hashes:

```python
def _simple_incremental_index(self):
    # Load list of indexed files
    tracker_file = "./indexed_files.txt"
    indexed = set()
    if os.path.exists(tracker_file):
        with open(tracker_file, 'r') as f:
            indexed = set(line.strip() for line in f)
    
    # Find new files
    docs_folder = "./Documents"
    all_docs = set(glob.glob(f"{docs_folder}/**/*.pdf", recursive=True))
    all_docs.update(glob.glob(f"{docs_folder}/**/*.txt", recursive=True))
    
    new_docs = all_docs - indexed
    
    # Index new documents
    for doc in new_docs:
        self.add_single_document(doc)
        indexed.add(doc)
    
    # Update tracker
    with open(tracker_file, 'w') as f:
        f.write('\n'.join(sorted(indexed)))
```

## 📋 Implementation Checklist

- [ ] Create DocumentTracker class
- [ ] Add file hashing functionality
- [ ] Modify auto-indexing logic
- [ ] Add configuration options
- [ ] Implement deletion handling
- [ ] Create migration script
- [ ] Add status reporting tools
- [ ] Write unit tests
- [ ] Update documentation
- [ ] Test with real documents

## 🎯 Success Metrics

- New document detection: 100% accuracy
- Duplicate prevention: Zero re-indexing
- Startup time: < 2 seconds for 0 new docs
- Modified detection: 100% accuracy (if enabled)
- Deletion handling: Automatic cleanup

This implementation will transform the auto-indexing from a blunt "all or nothing" tool into a smart, efficient system that saves time and resources! 