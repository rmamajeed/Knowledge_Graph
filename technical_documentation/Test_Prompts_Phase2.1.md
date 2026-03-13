# Test Prompts for Phase 2.1 RAG System

## 🚀 Quick Start
Open your browser and go to: **http://127.0.0.1:8000**

---

## 1️⃣ Test Incremental Indexing

### Verify Current Index Status
```
What documents do you have indexed? Show me the statistics.
```

### Check Specific Document
```
Do you have information about the test document for incremental indexing?
```

---

## 2️⃣ Test Hybrid Search (Semantic + Keyword)

### Keyword-Heavy Query
```
Find information about "Q4 2024 earnings" from Ford
```

### Semantic Query
```
What are the company's thoughts on future growth and profitability?
```

### Mixed Query (Best for Hybrid)
```
Tell me about Ford's revenue in Q4 2024 and their electric vehicle strategy
```

---

## 3️⃣ Test Table Extraction

### Query Table Data
```
What are the financial metrics from the Ford earnings report? Show me the numbers in a table format.
```

### Specific Table Query
```
What were Ford's quarterly revenues mentioned in the documents?
```

---

## 4️⃣ Test OCR Capabilities

### Query OCR Content
```
What text did you extract from the OCR test image?
```

### Image with Table
```
What information is in the image with table document?
```

---

## 5️⃣ Test Document Management

### Add New Document
```
Add a document from the path: Documents/test_incremental.txt
```

### Clear Index
```
Clear the entire document index and start fresh
```

### Re-index All
```
Re-index all documents in the Documents folder
```

---

## 6️⃣ Test Search Quality

### Query Expansion Test
```
Find information about automobiles and transportation
```
(Should also find results about "cars", "vehicles", etc.)

### Relevance Filtering
```
What are the least relevant documents about "technology"?
```

---

## 7️⃣ Test Multi-Format Support

### PDF Query
```
What PDFs do you have indexed and what are their main topics?
```

### Text File Query
```
What plain text files are indexed? What do they contain?
```

### Image File Query
```
What image files have been processed? What text was extracted from them?
```

---

## 8️⃣ Test Error Handling

### Non-existent Document
```
Find information about unicorns and dragons in the documents
```

### Invalid File Path
```
Add document from path: /nonexistent/file.pdf
```

---

## 9️⃣ Advanced Queries

### Cross-Document Query
```
Compare the information across all documents about financial performance
```

### Specific Chunk Query
```
Search for "incremental indexing" and show me exactly which document it comes from
```

### Complex Multi-Part Query
```
1. How many documents are indexed?
2. Which ones contain tables?
3. What's the total size of all indexed documents?
```

---

## 🎯 Expected Behaviors

✅ **Incremental Indexing**: Only new documents indexed on startup
✅ **Hybrid Search**: Better results for specific terms + concepts
✅ **Table Extraction**: Structured data from PDFs accessible
✅ **OCR**: Text from images searchable
✅ **Fast Startup**: < 5 seconds initialization
✅ **Document Tracking**: Knows what's already indexed
✅ **No Hallucinations**: Only answers from indexed documents

---

## ⚠️ Edge Cases to Test

1. **Empty Query**: Just press enter without typing
2. **Very Long Query**: Paste a paragraph as a question
3. **Special Characters**: "Find info about $$$, @#%, etc."
4. **Case Sensitivity**: "FORD vs ford vs FoRd"
5. **Partial Words**: "Find info about increm..." (incomplete)

---

## 📊 Performance Metrics to Note

- **Startup Time**: Should be < 5 seconds
- **Search Response**: Should be < 2 seconds
- **Indexing New Doc**: Should be < 1 second per document
- **Memory Usage**: Monitor if it stays stable

---

## 🔄 Test Sequence for Full Validation

1. Start fresh: Clear index
2. Let auto-indexing run
3. Query existing documents
4. Add a new document manually
5. Restart the system
6. Verify only the new document was indexed
7. Test search on all documents
8. Test specific features (OCR, tables)
9. Clear and re-index everything
10. Verify all features still work

---

## 💡 Tips for Testing

- Use the Junior agent for general questions
- The PDF agent will be automatically invoked for document queries
- Watch the terminal for INFO logs showing what's happening
- Check `indexed_documents.json` to see tracking data
- Monitor `chroma_db/` folder size for storage efficiency 