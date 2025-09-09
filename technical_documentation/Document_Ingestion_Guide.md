# Document Ingestion Guide & PDF Agent Capabilities

## 📋 Step-by-Step Process for Adding New Documents

### Method 1: Automatic Ingestion (Default - Recommended)

1. **Add Documents to Folder**
   ```bash
   # Simply copy your PDF or TXT files to the Documents folder
   cp your_document.pdf ./Documents/
   cp another_document.txt ./Documents/
   ```

2. **Documents are Auto-Indexed on Agent Startup**
   - When the PDF agent initializes, it automatically checks `config.yaml`
   - If `auto_index_on_startup: true` (default), all documents in the folder are indexed
   - The system will:
     - Load all PDFs using PyPDFLoader
     - Load all text files using TextLoader
     - Split documents into chunks (1000 chars with 200 overlap)
     - Generate embeddings using Google's embedding model
     - Store in ChromaDB vector database

3. **Verification**
   - The agent logs will show:
     ```
     INFO - Loaded X PDF documents
     INFO - Loaded Y text documents
     INFO - Created Z text chunks from N documents
     INFO - Vector store persisted successfully
     ```

### Method 2: Manual Ingestion (On-Demand)

1. **Place Documents in Folder**
   ```bash
   cp new_document.pdf ./Documents/
   ```

2. **Use the PDF Agent's Tools**
   - **Option A: Re-index all documents**
     ```
     Agent command: "Please re-index all documents"
     → Uses: load_and_index_documents() tool
     ```
   
   - **Option B: Add single document**
     ```
     Agent command: "Add the document ./Documents/new_document.pdf"
     → Uses: add_single_document(file_path) tool
     ```

3. **Check Status**
   ```
   Agent command: "Show me statistics about indexed documents"
   → Uses: get_statistics() tool
   → Returns: total chunks, document count, storage info
   ```

### Method 3: Batch Processing via Test Script

```bash
# Run the test script which will index all documents
python test_rag_system.py
```

---

## 🚀 PDF Agent Current Capabilities

### 1. **Document Search & Retrieval**
- **Semantic Search**: Find information using natural language queries
- **Similarity Scoring**: Results ranked by relevance (0.0 to 1.0)
- **Context-Aware**: Understands meaning, not just keywords
- **Multi-Document**: Search across all indexed documents simultaneously

**Example Queries:**
```
"What does the document say about machine learning?"
"Find information about project deadlines"
"Summarize the key points about budget allocation"
```

### 2. **Document Management**
- **Batch Indexing**: Process entire folders of documents
- **Single Document Addition**: Add documents one at a time
- **Mixed Format Support**: Handle both PDFs and text files
- **Persistent Storage**: Documents remain indexed between sessions

**Supported Operations:**
```
- Index all documents in folder
- Add specific document by path
- Get statistics (chunk count, document list)
- Re-index to update changes
```

### 3. **Information Extraction**
- **Chunk-Based Retrieval**: Returns relevant sections, not entire documents
- **Source Attribution**: Each result includes source file and page number
- **Score Filtering**: Only returns results above relevance threshold (0.5)
- **Top-K Results**: Configurable number of results (default: 5)

**Response Format:**
```
Query: "What is the project timeline?"
Response:
- Result 1 (Score: 0.85):
  Source: project_plan.pdf, Page: 3
  Content: "The project timeline spans 6 months..."
  
- Result 2 (Score: 0.72):
  Source: requirements.pdf, Page: 7
  Content: "Timeline milestones include..."
```

### 4. **Query Capabilities**
- **Question Answering**: Direct answers to questions about document content
- **Information Synthesis**: Combine information from multiple sources
- **Fact Extraction**: Pull specific facts, dates, numbers
- **Contextual Understanding**: Maintains conversation context

### 5. **Technical Features**
- **Vector Similarity Search**: Uses cosine similarity for matching
- **Embedding-Based**: Google's embedding-001 model for semantic understanding
- **Chunked Processing**: 1000 character chunks with 200 char overlap
- **Metadata Preservation**: Keeps track of source, page numbers
- **Filter Support**: Can filter results by metadata (if provided)

---

## 📊 Current Limitations & Considerations

### What the Agent CAN Do:
✅ Search for information across all indexed documents
✅ Answer questions based on document content
✅ Provide source citations
✅ Handle multiple document formats (PDF, TXT)
✅ Maintain persistent index between sessions
✅ Process documents in batch or individually
✅ Filter results by relevance

### What the Agent CANNOT Do (Yet):
❌ Process images or tables within PDFs
❌ Handle scanned PDFs without OCR
❌ Process Word documents (.docx)
❌ Real-time document monitoring (must manually re-index)
❌ Complex reasoning beyond document content
❌ Generate new content not in documents
❌ Handle very large files (>50MB by default)

---

## 🔧 Configuration Options

You can modify behavior by editing `config.yaml`:

```yaml
rag_config:
  chunk_size: 1000          # Adjust for longer/shorter chunks
  chunk_overlap: 200        # Overlap between chunks
  embedding_model: "models/embedding-001"  # Google's embedding model

search_config:
  max_results: 5            # Number of results to return
  relevance_threshold: 0.5  # Minimum score for results (0.0-1.0)

document_config:
  allowed_formats: [".pdf", ".txt"]  # Add more formats if needed
  max_file_size: 50         # MB - increase for larger documents
  auto_index_on_startup: true  # Set to false for manual control
```

---

## 🎯 Best Practices

1. **Document Preparation**
   - Use text-based PDFs (not scanned images)
   - Organize documents by topic in subfolders
   - Use descriptive filenames for better tracking
   - Keep individual files under 50MB

2. **Query Optimization**
   - Be specific in your questions
   - Use terms likely to appear in documents
   - Ask one question at a time for best results
   - Reference document names if known

3. **Index Management**
   - Re-index after adding many new documents
   - Check statistics regularly to verify document count
   - Clear and rebuild index if experiencing issues
   - Keep backup of original documents

4. **Performance Tips**
   - Smaller chunk sizes = more precise results but slower
   - Larger chunk sizes = faster but may miss details
   - Adjust relevance threshold based on your needs
   - Limit max_results for faster responses

---

## 📝 Example Workflow

```python
# 1. Add documents
cp company_handbook.pdf ./Documents/
cp meeting_notes.txt ./Documents/
cp project_specs.pdf ./Documents/

# 2. Start the agent (auto-indexes on startup)
# Agent initializes and indexes all documents

# 3. Query the agent
"What are the company's remote work policies?"
→ Agent searches company_handbook.pdf
→ Returns relevant sections with page numbers

"What were the action items from the last meeting?"
→ Agent searches meeting_notes.txt
→ Returns specific action items

"What is the budget for the new project?"
→ Agent searches project_specs.pdf
→ Returns budget information

# 4. Add more documents later
cp new_requirements.pdf ./Documents/

# 5. Re-index to include new document
"Please re-index all documents"
→ Agent runs load_and_index_documents()
→ All documents including new one are indexed

# 6. Verify
"How many documents are indexed?"
→ Agent runs get_statistics()
→ Returns: "4 documents, 127 chunks indexed"
```

---

*Last Updated: Sep 2024*
*System: PDF Agent with LangChain RAG Tools* 