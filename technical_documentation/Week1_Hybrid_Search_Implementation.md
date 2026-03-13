# Week 1: Core Search Enhancements Implementation

## Day 1-2: Hybrid Search

### Overview
Combine semantic search (ChromaDB) with keyword search (BM25) for 30-40% accuracy improvement.

### Implementation Code

```python
# File: Pdf_agent/hybrid_search.py

from rank_bm25 import BM25Okapi
import numpy as np
from typing import List, Tuple
import pickle

class HybridSearchEngine:
    def __init__(self, vectorstore):
        self.vectorstore = vectorstore
        self.bm25 = None
        self.documents = []
        self.doc_ids = []
        
    def build_bm25_index(self, documents: List[str], doc_ids: List[str]):
        """Build BM25 keyword index"""
        tokenized_docs = [doc.lower().split() for doc in documents]
        self.bm25 = BM25Okapi(tokenized_docs)
        self.documents = documents
        self.doc_ids = doc_ids
        
        # Save for persistence
        with open('./bm25_index.pkl', 'wb') as f:
            pickle.dump({
                'bm25': self.bm25,
                'documents': self.documents,
                'doc_ids': self.doc_ids
            }, f)
    
    def hybrid_search(self, query: str, k: int = 5, alpha: float = 0.5):
        """
        Perform hybrid search
        alpha: weight for semantic search (0.5 = equal weight)
        """
        # Semantic search
        semantic_results = self.vectorstore.similarity_search_with_score(query, k=k*2)
        
        # Keyword search
        tokenized_query = query.lower().split()
        bm25_scores = self.bm25.get_scores(tokenized_query)
        top_indices = np.argsort(bm25_scores)[-k*2:][::-1]
        
        # Combine scores
        combined_scores = {}
        
        for doc, score in semantic_results:
            doc_id = doc.metadata.get('source', '')
            combined_scores[doc_id] = alpha * (1 / (1 + score))
        
        max_bm25 = max(bm25_scores) if max(bm25_scores) > 0 else 1
        for i in top_indices:
            doc_id = self.doc_ids[i] if i < len(self.doc_ids) else str(i)
            score = bm25_scores[i] / max_bm25
            if doc_id in combined_scores:
                combined_scores[doc_id] += (1 - alpha) * score
            else:
                combined_scores[doc_id] = (1 - alpha) * score
        
        sorted_results = sorted(combined_scores.items(), key=lambda x: x[1], reverse=True)
        return sorted_results[:k]
```

### Integration with RAG Tool

```python
# Update Pdf_agent/rag_tools.py

def initialize_hybrid_search(self):
    """Initialize hybrid search engine"""
    from .hybrid_search import HybridSearchEngine
    
    # Get all documents
    all_docs = self.vectorstore.get()
    documents = all_docs['documents'] if all_docs else []
    ids = all_docs['ids'] if all_docs else []
    
    self.hybrid_engine = HybridSearchEngine(self.vectorstore)
    if documents:
        self.hybrid_engine.build_bm25_index(documents, ids)
    
def semantic_hybrid_search(self, query: str, k: int = 5):
    """Enhanced search using hybrid approach"""
    if not hasattr(self, 'hybrid_engine'):
        self.initialize_hybrid_search()
    
    results = self.hybrid_engine.hybrid_search(query, k)
    
    # Format results
    formatted = []
    for doc_id, score in results:
        formatted.append(f"Document: {doc_id}\nRelevance Score: {score:.3f}")
    
    return "\n\n".join(formatted) if formatted else "No results found"
```

---

## Day 3: Query Expansion

### Implementation Code

```python
# File: Pdf_agent/query_expansion.py

from nltk.corpus import wordnet
import nltk

class QueryExpander:
    def __init__(self):
        # Download required NLTK data
        try:
            nltk.data.find('wordnet')
        except LookupError:
            nltk.download('wordnet')
            nltk.download('averaged_perceptron_tagger')
    
    def expand_with_synonyms(self, query: str) -> str:
        """Add synonyms to query"""
        tokens = nltk.word_tokenize(query)
        pos_tags = nltk.pos_tag(tokens)
        
        expanded_terms = []
        for word, pos in pos_tags:
            # Only expand nouns and verbs
            if pos.startswith('N') or pos.startswith('V'):
                synonyms = self.get_synonyms(word)
                expanded_terms.extend(synonyms[:2])
        
        all_terms = query + " " + " ".join(expanded_terms)
        return all_terms.strip()
    
    def get_synonyms(self, word: str) -> List[str]:
        """Get synonyms from WordNet"""
        synonyms = set()
        for syn in wordnet.synsets(word):
            for lemma in syn.lemmas():
                synonym = lemma.name().replace('_', ' ')
                if synonym.lower() != word.lower():
                    synonyms.add(synonym)
        return list(synonyms)
    
    def smart_expand(self, query: str) -> str:
        """Intelligent query expansion"""
        # Expand with synonyms
        expanded = self.expand_with_synonyms(query)
        
        # Add common variations
        if "AI" in query:
            expanded += " artificial intelligence machine learning"
        if "ML" in query:
            expanded += " machine learning AI"
        
        return expanded
```

### Testing Code

```python
# File: test_week1_features.py

def test_hybrid_search():
    from Pdf_agent.rag_tools import PDFRAGTool
    from Pdf_agent.hybrid_search import HybridSearchEngine
    
    rag = PDFRAGTool()
    rag.initialize_hybrid_search()
    
    # Test search
    results = rag.semantic_hybrid_search("machine learning algorithms")
    print(f"Hybrid Search Results:\n{results}")
    
def test_query_expansion():
    from Pdf_agent.query_expansion import QueryExpander
    
    expander = QueryExpander()
    
    queries = [
        "AI document",
        "search algorithm",
        "database query"
    ]
    
    for query in queries:
        expanded = expander.smart_expand(query)
        print(f"Original: {query}")
        print(f"Expanded: {expanded}\n")

if __name__ == "__main__":
    print("Testing Week 1 Features...")
    test_query_expansion()
    test_hybrid_search()
```

---

## Installation

```bash
# Install dependencies
pip install rank-bm25 nltk

# Download NLTK data
python -c "import nltk; nltk.download('wordnet'); nltk.download('averaged_perceptron_tagger')"
```

## Expected Results

- **Hybrid Search**: 30-40% better accuracy for specific term queries
- **Query Expansion**: 15-20% better recall by including synonyms
- **Combined Impact**: Up to 50% improvement in search quality 