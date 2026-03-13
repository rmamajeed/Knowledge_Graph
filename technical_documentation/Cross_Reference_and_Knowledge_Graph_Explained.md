# Cross-Reference Search & Knowledge Graphs Explained

## 📚 Phase 2.3: Cross-Reference Search

### What is Cross-Reference Search?

Cross-reference search is an **advanced document discovery feature** that finds relationships and connections between different documents in your corpus. Instead of just finding documents that match your query, it identifies documents that **reference each other** or share **common concepts, entities, or topics**.

### How It Works

```mermaid
graph LR
    A[User Query] --> B[Primary Search]
    B --> C[Find Matching Docs]
    C --> D[Extract References]
    D --> E[Find Related Docs]
    E --> F[Build Connection Map]
    F --> G[Return Network of Docs]
```

### Key Components

#### 1. **Reference Extraction**
```python
# Example: Extracting references from documents
references = {
    "doc1.pdf": {
        "mentions": ["Ford Q3 Report", "Tesla comparison"],
        "cited_by": ["analysis_2024.pdf"],
        "cites": ["industry_report.pdf"],
        "entities": ["Ford Motor Company", "Jim Farley"]
    }
}
```

#### 2. **Relationship Types**
- **Direct Citations**: Document A explicitly references Document B
- **Entity Co-occurrence**: Both documents mention "Ford" and "EVs"
- **Topic Similarity**: Documents share similar themes
- **Temporal Relations**: Documents from same time period
- **Author Relations**: Documents by same author/department

#### 3. **Search Examples**

**Traditional Search:**
```
Query: "Ford EV strategy"
Result: Documents containing these terms
```

**Cross-Reference Search:**
```
Query: "Ford EV strategy"
Results:
├── Primary: Ford Q4 2024 Report (main match)
├── Related: Ford Q3 2024 Report (referenced by Q4)
├── Related: EV Market Analysis (cites Ford data)
├── Related: Competitor Analysis (mentions Ford EVs)
└── Related: Industry Trends 2024 (shares entities)
```

### Real-World Use Cases

1. **Research & Academia**
   - Find all papers citing a specific study
   - Discover related research in a field
   - Track evolution of ideas across documents

2. **Legal Discovery**
   - Find all contracts referencing a master agreement
   - Discover related case files
   - Track document amendments and versions

3. **Business Intelligence**
   - Connect quarterly reports over time
   - Link product docs to support tickets
   - Find all documents about a specific project

### Implementation Approach

```python
class CrossReferenceSearch:
    def __init__(self):
        self.reference_graph = {}
        self.entity_index = {}
        self.topic_clusters = {}
    
    def search_with_references(self, query: str, depth: int = 2):
        """
        Search with cross-reference expansion
        
        Args:
            query: Search query
            depth: How many reference levels to follow
        """
        # Step 1: Primary search
        primary_results = self.search_documents(query)
        
        # Step 2: Extract references from primary results
        all_results = set(primary_results)
        current_level = primary_results
        
        for level in range(depth):
            next_level = set()
            for doc in current_level:
                # Find documents this one references
                references = self.extract_references(doc)
                # Find documents that reference this one
                citations = self.find_citations(doc)
                # Find documents with shared entities
                related = self.find_entity_matches(doc)
                
                next_level.update(references + citations + related)
            
            all_results.update(next_level)
            current_level = next_level
        
        return self.rank_by_relevance(all_results, query)
```

### Benefits

- **Comprehensive Discovery**: Find documents you didn't know existed
- **Context Understanding**: See how documents relate to each other
- **Research Efficiency**: Quickly build complete picture of a topic
- **Hidden Connections**: Discover non-obvious relationships

---

## 🕸️ Phase 4: Knowledge Graphs

### What is a Knowledge Graph?

A Knowledge Graph is a **visual and semantic representation** of relationships between entities, concepts, and documents in your system. It transforms unstructured text into a structured network of interconnected information.

### Visual Representation

```mermaid
graph TD
    Ford[Ford Company] --> Q4[Q4 2024 Report]
    Ford --> EV[EV Strategy]
    Q4 --> Revenue[$15.9B Revenue]
    Q4 --> Jim[CEO: Jim Farley]
    EV --> Model[Mustang Mach-E]
    EV --> Investment[$1.2B Investment]
    Jim --> Quote["Committed to EVs"]
    Model --> Sales[50K Units Sold]
    
    Tesla[Tesla] -.->|competitor| Ford
    Market[EV Market] --> Ford
    Market --> Tesla
    
    style Ford fill:#f9f,stroke:#333,stroke-width:4px
    style Q4 fill:#bbf,stroke:#333,stroke-width:2px
    style EV fill:#bfb,stroke:#333,stroke-width:2px
```

### Components of a Knowledge Graph

#### 1. **Entities (Nodes)**
- **People**: Jim Farley, Elon Musk
- **Organizations**: Ford, Tesla, Suppliers
- **Products**: Mustang Mach-E, F-150 Lightning
- **Concepts**: Electric Vehicles, Sustainability
- **Documents**: Reports, Articles, Presentations
- **Events**: Product launches, Earnings calls
- **Metrics**: Revenue, Sales figures, Market share

#### 2. **Relationships (Edges)**
- **Organizational**: "Jim Farley" --[CEO of]--> "Ford"
- **Financial**: "Ford" --[reported revenue]--> "$15.9B"
- **Competitive**: "Ford" --[competes with]--> "Tesla"
- **Temporal**: "Q4 Report" --[published on]--> "Jan 2024"
- **Reference**: "Analysis Doc" --[cites]--> "Q4 Report"

#### 3. **Properties (Attributes)**
```json
{
  "entity": "Ford Motor Company",
  "type": "Organization",
  "properties": {
    "industry": "Automotive",
    "founded": 1903,
    "headquarters": "Dearborn, Michigan",
    "stock_symbol": "F",
    "employees": 173000
  }
}
```

### How Knowledge Graphs Enhance RAG

#### Traditional RAG:
```
Query: "Who leads Ford's EV strategy?"
Process: Search → Find documents → Extract text → Return chunks
Result: Text snippets mentioning leadership and EVs
```

#### Knowledge Graph-Enhanced RAG:
```
Query: "Who leads Ford's EV strategy?"
Process: 
1. Identify entities: [Ford, EV strategy, leadership]
2. Traverse graph: Ford → EV Division → Head of EVs
3. Gather context: Related projects, timeline, reports
4. Generate answer with full context

Result: 
"Jim Farley, CEO of Ford, leads the EV strategy with 
Kumar Galhotra as President of Ford Blue and Model e. 
They announced a $1.2B investment in Q4 2024, targeting 
600,000 EV capacity by late 2024."
```

### Implementation Architecture

```python
class KnowledgeGraphRAG:
    def __init__(self):
        self.graph = nx.DiGraph()  # NetworkX directed graph
        self.entity_extractor = EntityExtractor()
        self.relation_extractor = RelationExtractor()
        self.embeddings = {}
    
    def build_graph_from_documents(self, documents):
        """Build knowledge graph from document corpus"""
        for doc in documents:
            # Extract entities
            entities = self.entity_extractor.extract(doc)
            
            # Extract relationships
            relations = self.relation_extractor.extract(doc, entities)
            
            # Add to graph
            for entity in entities:
                self.graph.add_node(
                    entity.id,
                    name=entity.name,
                    type=entity.type,
                    properties=entity.properties
                )
            
            for relation in relations:
                self.graph.add_edge(
                    relation.source,
                    relation.target,
                    type=relation.type,
                    properties=relation.properties
                )
    
    def query_with_graph(self, query: str):
        """Answer query using knowledge graph"""
        # Identify entities in query
        query_entities = self.entity_extractor.extract(query)
        
        # Find relevant subgraph
        subgraph = self.get_relevant_subgraph(query_entities)
        
        # Generate answer using graph context
        context = self.subgraph_to_context(subgraph)
        answer = self.generate_answer(query, context)
        
        return {
            "answer": answer,
            "entities": query_entities,
            "graph": subgraph,
            "visualization": self.create_visualization(subgraph)
        }
```

### Advanced Features

#### 1. **Graph Traversal Queries**
```python
# Find all documents about Ford's competitors
competitors = graph.neighbors("Ford", relationship="competes_with")
competitor_docs = []
for competitor in competitors:
    docs = graph.neighbors(competitor, relationship="mentioned_in")
    competitor_docs.extend(docs)
```

#### 2. **Path Finding**
```python
# Find connection path between two entities
path = nx.shortest_path(
    graph, 
    source="Jim Farley", 
    target="Mustang Mach-E"
)
# Result: Jim Farley → CEO of → Ford → manufactures → Mustang Mach-E
```

#### 3. **Pattern Matching**
```cypher
# Cypher-like query for complex patterns
MATCH (company:Organization)-[:PRODUCES]->(product:Vehicle)
WHERE product.type = 'Electric'
RETURN company.name, COUNT(product) as ev_count
```

### Visualization Examples

#### 1. **Entity-Centric View**
Shows all connections for a specific entity (e.g., "Ford")

#### 2. **Document Network View**
Shows how documents reference and relate to each other

#### 3. **Timeline View**
Shows temporal relationships between events and documents

#### 4. **Hierarchical View**
Shows organizational or categorical structures

### Benefits of Knowledge Graphs

1. **Enhanced Understanding**
   - See relationships not visible in text
   - Understand context and connections
   - Navigate information intuitively

2. **Better Answers**
   - More accurate responses
   - Complete context inclusion
   - Multi-hop reasoning capability

3. **Visual Exploration**
   - Interactive graph navigation
   - Pattern discovery
   - Relationship visualization

4. **Scalability**
   - Efficient relationship queries
   - Fast path finding
   - Incremental updates

### Real-World Applications

1. **Enterprise Knowledge Management**
   - Map organizational knowledge
   - Track project dependencies
   - Identify expertise and resources

2. **Research & Development**
   - Track research relationships
   - Identify knowledge gaps
   - Accelerate discovery

3. **Customer Support**
   - Connect products to issues
   - Link solutions to problems
   - Track issue patterns

4. **Compliance & Audit**
   - Track regulatory requirements
   - Map policy relationships
   - Ensure coverage

---

## 🔗 How They Work Together

### Synergy Between Cross-Reference Search and Knowledge Graphs

```mermaid
graph TB
    Query[User Query] --> CrossRef[Cross-Reference Search]
    Query --> KG[Knowledge Graph]
    
    CrossRef --> Related[Find Related Docs]
    KG --> Entities[Extract Entities]
    
    Related --> Enrich[Enrich with Graph Data]
    Entities --> Enrich
    
    Enrich --> Enhanced[Enhanced Results]
    
    Enhanced --> Visual[Interactive Visualization]
    Enhanced --> Answer[Comprehensive Answer]
    
    style Query fill:#ffd,stroke:#333,stroke-width:2px
    style Enhanced fill:#dfd,stroke:#333,stroke-width:2px
```

### Example Workflow

**User Query**: "What is Ford's competitive position in EVs?"

1. **Cross-Reference Search**:
   - Finds Ford's reports
   - Discovers competitor analyses
   - Locates market research documents

2. **Knowledge Graph**:
   - Maps Ford → EV Products → Market Share
   - Identifies competitors and their relationships
   - Extracts metrics and comparisons

3. **Combined Result**:
   - Complete competitive analysis
   - Visual graph of market relationships
   - Timeline of competitive moves
   - Comprehensive answer with citations

---

## 📊 Implementation Complexity

### Phase 2.3: Cross-Reference Search
- **Complexity**: Medium
- **Time Estimate**: 1 week
- **Key Challenges**: 
  - Reference extraction accuracy
  - Efficient graph traversal
  - Relevance ranking

### Phase 4: Knowledge Graphs
- **Complexity**: High
- **Time Estimate**: 3-4 weeks
- **Key Challenges**:
  - Entity recognition accuracy
  - Relationship extraction
  - Graph visualization
  - Scalability with large graphs

### Required Technologies

#### For Cross-Reference Search:
- **Graph Database**: Neo4j or NetworkX
- **NLP Libraries**: spaCy for reference extraction
- **Search Enhancement**: Elasticsearch or similar

#### For Knowledge Graphs:
- **Graph Database**: Neo4j (preferred) or Amazon Neptune
- **NLP/NER**: spaCy, Hugging Face models
- **Visualization**: D3.js, Cytoscape, or Gephi
- **Graph Analytics**: NetworkX, igraph

---

## 🎯 Value Proposition

### Why Implement These Features?

1. **Competitive Advantage**
   - Most RAG systems don't have these features
   - Provides unique insights
   - Better user experience

2. **Improved Accuracy**
   - More context = better answers
   - Relationship awareness
   - Multi-document reasoning

3. **User Efficiency**
   - Faster information discovery
   - Visual understanding
   - Reduced search iterations

4. **Scalability**
   - Handles growing document corpus
   - Maintains performance
   - Incremental updates

---

*These advanced features would transform your RAG system from a simple search tool into an intelligent knowledge platform.*

---

## 🔍 Phase 2.3: Advanced Search with Filters

### What is Advanced Search with Filters?

Advanced Search with Filters is a **sophisticated query system** that allows users to apply complex conditional logic, metadata filters, and multi-faceted search criteria to precisely find the documents they need. It goes beyond simple keyword matching to enable SQL-like querying of your document corpus.

### Traditional vs Advanced Filtered Search

#### Traditional Search:
```
Query: "Ford earnings 2024"
Result: All documents mentioning these terms
Problem: Too many results, includes irrelevant content
```

#### Advanced Filtered Search:
```
Query: {
    "text": "earnings",
    "filters": {
        "company": "Ford",
        "date_range": ["2024-01-01", "2024-12-31"],
        "document_type": "financial_report",
        "confidence": "> 0.8"
    },
    "exclude": {
        "tags": ["draft", "internal"]
    }
}
Result: Only official Ford financial reports from 2024
```

### Filter Types and Capabilities

#### 1. **Metadata Filters**
```python
filters = {
    "author": "Jim Farley",                    # Exact match
    "department": ["Finance", "Strategy"],     # Any of these
    "created_date": {"$gte": "2024-01-01"},   # Greater than or equal
    "file_size": {"$lt": 10000000},           # Less than 10MB
    "language": "en",                          # Language filter
    "security_level": {"$ne": "confidential"}  # Not equal to
}
```

#### 2. **Content-Based Filters**
```python
content_filters = {
    "must_contain": ["revenue", "profit"],     # All required
    "should_contain": ["forecast", "outlook"], # At least one
    "must_not_contain": ["draft", "preliminary"], # None of these
    "regex_pattern": r"\$\d+\.?\d*[BMK]",     # Pattern matching ($15.9B)
    "sentiment": "positive",                   # Sentiment analysis
    "readability_score": {"$gte": 60}         # Flesch reading ease
}
```

#### 3. **Structural Filters**
```python
structure_filters = {
    "has_tables": True,                        # Contains tables
    "has_images": False,                       # No images
    "page_count": {"$between": [10, 50]},     # Page range
    "has_sections": ["Executive Summary"],     # Required sections
    "format": ["pdf", "docx"],                # File formats
    "ocr_confidence": {"$gte": 0.9}           # OCR quality threshold
}
```

#### 4. **Temporal Filters**
```python
temporal_filters = {
    "publication_date": {
        "$between": ["2024-Q1", "2024-Q4"]
    },
    "last_modified": {
        "$within_last": "30 days"
    },
    "event_date": {                           # Date mentioned in content
        "$year": 2024,
        "$quarter": 4
    },
    "relative_date": "last_quarter"           # Dynamic date ranges
}
```

### Complex Query Examples

#### Example 1: Financial Analysis Query
```python
query = {
    "search_text": "electric vehicle investment",
    "filters": {
        "AND": [
            {"company": {"$in": ["Ford", "GM", "Tesla"]}},
            {"document_type": "earnings_report"},
            {"date": {"$gte": "2024-01-01"}},
            {"OR": [
                {"mentions_amount": {"$gte": 1000000000}},
                {"contains_forecast": True}
            ]}
        ]
    },
    "sort_by": "relevance_score",
    "limit": 10
}
```

#### Example 2: Compliance Search
```python
query = {
    "search_text": "data privacy",
    "filters": {
        "document_type": "policy",
        "compliance_standard": {"$in": ["GDPR", "CCPA"]},
        "status": "active",
        "last_reviewed": {"$within_last": "6 months"},
        "NOT": {
            "tags": ["deprecated", "draft"]
        }
    },
    "return_fields": ["title", "summary", "compliance_checklist"]
}
```

#### Example 3: Research Query with Relationships
```python
query = {
    "search_text": "battery technology",
    "filters": {
        "publication_year": {"$gte": 2023},
        "citation_count": {"$gte": 10},
        "authors": {
            "$has_affiliation": "MIT"
        },
        "related_to": {
            "entities": ["lithium-ion", "solid-state"],
            "min_relevance": 0.7
        }
    },
    "expand": {
        "citations": True,
        "related_papers": 5
    }
}
```

### Implementation Architecture

```python
class AdvancedSearchFilter:
    def __init__(self):
        self.query_parser = QueryParser()
        self.filter_engine = FilterEngine()
        self.metadata_index = MetadataIndex()
        
    def search(self, query_dict: Dict) -> SearchResults:
        """
        Execute advanced filtered search
        """
        # Parse complex query
        parsed_query = self.query_parser.parse(query_dict)
        
        # Build filter pipeline
        pipeline = []
        
        # Add metadata filters
        if parsed_query.metadata_filters:
            pipeline.append(
                self.filter_engine.build_metadata_filter(
                    parsed_query.metadata_filters
                )
            )
        
        # Add content filters
        if parsed_query.content_filters:
            pipeline.append(
                self.filter_engine.build_content_filter(
                    parsed_query.content_filters
                )
            )
        
        # Add temporal filters
        if parsed_query.temporal_filters:
            pipeline.append(
                self.filter_engine.build_temporal_filter(
                    parsed_query.temporal_filters
                )
            )
        
        # Execute search with filters
        results = self.execute_pipeline(
            query=parsed_query.search_text,
            pipeline=pipeline
        )
        
        # Apply post-processing
        results = self.apply_sorting(results, parsed_query.sort_by)
        results = self.apply_pagination(results, parsed_query.limit)
        
        return results
    
    def build_filter_ast(self, filter_dict: Dict):
        """
        Build Abstract Syntax Tree for complex boolean logic
        """
        if "AND" in filter_dict:
            return AndNode([self.build_filter_ast(f) for f in filter_dict["AND"]])
        elif "OR" in filter_dict:
            return OrNode([self.build_filter_ast(f) for f in filter_dict["OR"]])
        elif "NOT" in filter_dict:
            return NotNode(self.build_filter_ast(filter_dict["NOT"]))
        else:
            return LeafNode(filter_dict)
```

### Filter Query Language (FQL)

A SQL-like syntax for advanced filtering:

```sql
-- Find recent Ford financial documents
SELECT * FROM documents
WHERE company = 'Ford'
  AND document_type IN ('earnings_report', 'annual_report')
  AND publication_date >= '2024-01-01'
  AND sentiment = 'positive'
  AND has_tables = true
ORDER BY publication_date DESC
LIMIT 10;

-- Complex nested query
SELECT title, summary, entities FROM documents
WHERE (
    (company = 'Ford' AND topic = 'EVs')
    OR 
    (company = 'Tesla' AND topic = 'autonomous')
  )
  AND publication_year = 2024
  AND language = 'en'
  AND NOT status = 'draft';
```

### Real-World Use Cases

1. **Legal Discovery**
   - Filter by date ranges, parties involved, document types
   - Exclude privileged documents
   - Find documents matching complex legal criteria

2. **Financial Research**
   - Filter by companies, time periods, financial metrics
   - Exclude preliminary or unaudited reports
   - Find documents with specific monetary thresholds

3. **Regulatory Compliance**
   - Filter by compliance standards, jurisdictions
   - Find documents needing review
   - Track policy updates and changes

4. **Academic Research**
   - Filter by publication date, journal, citation count
   - Find peer-reviewed articles only
   - Exclude retracted papers

### Benefits

- **Precision**: Find exactly what you need
- **Efficiency**: Reduce noise in search results
- **Flexibility**: Combine multiple criteria
- **Scalability**: Handle large document sets
- **Compliance**: Meet regulatory search requirements

---

## 🏷️ Phase 2.3: Named Entity Recognition (NER)

### What is Named Entity Recognition?

Named Entity Recognition (NER) is an **AI-powered information extraction technique** that automatically identifies and classifies named entities in text into predefined categories such as persons, organizations, locations, dates, monetary values, and more. It transforms unstructured text into structured, searchable data.

### How NER Works

```mermaid
graph LR
    A[Raw Text] --> B[Tokenization]
    B --> C[Entity Detection]
    C --> D[Entity Classification]
    D --> E[Entity Linking]
    E --> F[Structured Output]
    
    subgraph "Entity Types"
        G[PERSON: Jim Farley]
        H[ORG: Ford Motor Co]
        I[MONEY: $15.9B]
        J[DATE: Q4 2024]
        K[LOCATION: Detroit]
        L[PRODUCT: Mustang]
    end
    
    F --> G
    F --> H
    F --> I
    F --> J
    F --> K
    F --> L
```

### Entity Categories

#### 1. **Standard Entities**
```python
standard_entities = {
    "PERSON": ["Jim Farley", "Elon Musk", "Mary Barra"],
    "ORGANIZATION": ["Ford", "Tesla", "General Motors"],
    "LOCATION": ["Detroit", "Michigan", "USA"],
    "DATE": ["January 2024", "Q4 2024", "last quarter"],
    "TIME": ["9:00 AM EST", "market close", "after hours"],
    "MONEY": ["$15.9 billion", "$1.2M", "€500K"],
    "PERCENT": ["25%", "3.5 percent", "quarter of"],
    "QUANTITY": ["50,000 units", "2 million", "dozens"]
}
```

#### 2. **Domain-Specific Entities**
```python
# Automotive Industry Entities
automotive_entities = {
    "VEHICLE_MODEL": ["Mustang Mach-E", "F-150 Lightning", "Model 3"],
    "TECHNOLOGY": ["LiDAR", "battery management system", "ADAS"],
    "SUPPLIER": ["Bosch", "Continental", "Magna"],
    "PLANT": ["Rouge Complex", "Fremont Factory"],
    "REGULATION": ["CAFE standards", "Euro 7", "CARB"],
    "METRIC": ["MPGe", "range", "torque", "horsepower"]
}

# Financial Entities
financial_entities = {
    "TICKER": ["F", "TSLA", "GM"],
    "FINANCIAL_METRIC": ["EBITDA", "P/E ratio", "market cap"],
    "TRANSACTION": ["acquisition", "merger", "IPO"],
    "ANALYST": ["Morgan Stanley", "Goldman Sachs"],
    "RATING": ["Buy", "Hold", "Sell", "Outperform"]
}
```

#### 3. **Custom Entity Types**
```python
custom_entities = {
    "PROJECT_CODE": ["Project Titan", "Blue Oval City"],
    "INTERNAL_ID": ["DOC-2024-1234", "REF-789"],
    "DEPARTMENT": ["Engineering", "Marketing", "Finance"],
    "RISK_LEVEL": ["High", "Medium", "Low"],
    "COMPLIANCE_TERM": ["GDPR compliant", "SOC 2 certified"]
}
```

### NER Implementation Examples

#### Basic NER Extraction
```python
class NamedEntityRecognizer:
    def __init__(self):
        # Load pre-trained NER model (e.g., spaCy, Transformers)
        self.nlp = spacy.load("en_core_web_trf")
        self.custom_patterns = self.load_custom_patterns()
        
    def extract_entities(self, text: str) -> Dict:
        """
        Extract named entities from text
        """
        doc = self.nlp(text)
        
        entities = {
            "persons": [],
            "organizations": [],
            "locations": [],
            "dates": [],
            "money": [],
            "custom": []
        }
        
        # Extract standard entities
        for ent in doc.ents:
            if ent.label_ == "PERSON":
                entities["persons"].append({
                    "text": ent.text,
                    "start": ent.start_char,
                    "end": ent.end_char,
                    "confidence": ent._.confidence if hasattr(ent._, 'confidence') else 1.0
                })
            elif ent.label_ == "ORG":
                entities["organizations"].append({
                    "text": ent.text,
                    "normalized": self.normalize_org_name(ent.text)
                })
            # ... continue for other entity types
        
        # Extract custom entities
        entities["custom"] = self.extract_custom_entities(doc)
        
        # Link entities to knowledge base
        entities = self.link_entities(entities)
        
        return entities
```

#### Advanced Entity Resolution
```python
class EntityResolver:
    def __init__(self, knowledge_base):
        self.kb = knowledge_base
        self.alias_map = self.build_alias_map()
        
    def resolve_entity(self, entity_text: str, context: str) -> Entity:
        """
        Resolve entity to canonical form using context
        """
        # Check for exact match
        if entity_text in self.kb:
            return self.kb[entity_text]
        
        # Check aliases
        if entity_text.lower() in self.alias_map:
            return self.alias_map[entity_text.lower()]
        
        # Use context for disambiguation
        candidates = self.find_candidates(entity_text)
        if candidates:
            return self.disambiguate_with_context(
                candidates, 
                context
            )
        
        # Create new entity if not found
        return self.create_new_entity(entity_text, context)
    
    def disambiguate_with_context(self, candidates: List, context: str):
        """
        Use context to choose correct entity
        
        Example: "Ford" could be:
        - Ford Motor Company (if context mentions cars)
        - Gerald Ford (if context mentions presidents)
        - Ford Foundation (if context mentions philanthropy)
        """
        context_embeddings = self.get_embeddings(context)
        
        best_match = None
        best_score = 0
        
        for candidate in candidates:
            score = self.calculate_similarity(
                context_embeddings,
                candidate.context_embeddings
            )
            if score > best_score:
                best_score = score
                best_match = candidate
        
        return best_match
```

### Entity Relationship Extraction

```python
class RelationshipExtractor:
    def extract_relationships(self, text: str, entities: Dict) -> List:
        """
        Extract relationships between entities
        """
        relationships = []
        
        # Pattern-based extraction
        patterns = [
            {
                "pattern": "{PERSON} is the CEO of {ORG}",
                "relation": "CEO_OF"
            },
            {
                "pattern": "{ORG} acquired {ORG} for {MONEY}",
                "relation": "ACQUIRED"
            },
            {
                "pattern": "{PRODUCT} manufactured by {ORG}",
                "relation": "MANUFACTURES"
            }
        ]
        
        for pattern in patterns:
            matches = self.match_pattern(text, pattern, entities)
            relationships.extend(matches)
        
        # Dependency parsing for complex relationships
        doc = self.nlp(text)
        for token in doc:
            if token.dep_ == "nsubj" and token.head.pos_ == "VERB":
                subj_ent = self.get_entity_for_token(token, entities)
                obj_ent = self.get_entity_for_token(
                    self.find_object(token.head), 
                    entities
                )
                if subj_ent and obj_ent:
                    relationships.append({
                        "subject": subj_ent,
                        "relation": token.head.lemma_,
                        "object": obj_ent
                    })
        
        return relationships
```

### Real-World NER Applications

#### 1. **Document Enrichment**
```python
# Original text
text = "Ford CEO Jim Farley announced a $1.2B investment in EVs during the Q4 2024 earnings call."

# After NER
enriched_doc = {
    "text": text,
    "entities": {
        "organizations": [{"name": "Ford", "type": "automotive", "ticker": "F"}],
        "persons": [{"name": "Jim Farley", "role": "CEO", "company": "Ford"}],
        "money": [{"amount": 1200000000, "currency": "USD", "formatted": "$1.2B"}],
        "dates": [{"date": "2024-Q4", "type": "quarter"}],
        "topics": ["EVs", "investment", "earnings"]
    },
    "relationships": [
        {"Jim Farley": "CEO_OF", "Ford": True},
        {"Ford": "INVESTS", "$1.2B": "in EVs"}
    ]
}
```

#### 2. **Smart Search Queries**
```python
# User query: "Show me all documents about Ford executives"
# NER identifies "Ford" as ORG and "executives" as ROLE

enhanced_query = {
    "entities": {
        "organization": "Ford Motor Company",  # Resolved from "Ford"
        "role_type": ["CEO", "CFO", "President", "VP"]  # Expanded from "executives"
    },
    "include_related": {
        "persons": True,  # Find all persons with these roles
        "time_period": "current"  # Only current executives
    }
}
```

#### 3. **Automated Tagging**
```python
def auto_tag_document(text: str) -> Dict:
    """
    Automatically tag documents based on extracted entities
    """
    entities = extract_entities(text)
    
    tags = {
        "companies": list(set(entities["organizations"])),
        "people": list(set(entities["persons"])),
        "locations": list(set(entities["locations"])),
        "topics": extract_topics(text),
        "document_type": classify_document_type(entities),
        "time_period": extract_time_period(entities["dates"]),
        "monetary_scale": classify_monetary_scale(entities["money"])
    }
    
    return tags
```

### Integration with RAG System

```python
class NEREnhancedRAG:
    def __init__(self):
        self.ner = NamedEntityRecognizer()
        self.entity_index = EntityIndex()
        self.vector_store = VectorStore()
        
    def index_document(self, document: str):
        """
        Index document with entity extraction
        """
        # Extract entities
        entities = self.ner.extract_entities(document)
        
        # Create entity-aware chunks
        chunks = self.create_smart_chunks(document, entities)
        
        # Store with entity metadata
        for chunk in chunks:
            self.vector_store.add(
                text=chunk.text,
                metadata={
                    "entities": chunk.entities,
                    "entity_density": len(chunk.entities) / len(chunk.text.split()),
                    "key_entities": chunk.key_entities
                }
            )
        
        # Update entity index
        self.entity_index.update(entities, document.id)
    
    def search_with_entities(self, query: str):
        """
        Entity-aware search
        """
        # Extract entities from query
        query_entities = self.ner.extract_entities(query)
        
        # Expand query with entity synonyms
        expanded_query = self.expand_with_entity_aliases(query, query_entities)
        
        # Search with entity boost
        results = self.vector_store.search(
            query=expanded_query,
            filter={
                "entities": {
                    "$overlap": query_entities,
                    "$boost": 2.0  # Boost documents with matching entities
                }
            }
        )
        
        return results
```

### Benefits of NER in RAG Systems

1. **Improved Search Accuracy**
   - Find documents by entity mentions
   - Disambiguate similar names
   - Handle entity variations and aliases

2. **Automatic Metadata Extraction**
   - Auto-tag documents
   - Build entity indexes
   - Create relationship graphs

3. **Enhanced Question Answering**
   - Better understanding of "who", "what", "where", "when"
   - Entity-aware responses
   - Fact extraction and validation

4. **Content Organization**
   - Group documents by entities
   - Track entity mentions over time
   - Build entity timelines

5. **Compliance and Monitoring**
   - Track mentions of specific people/companies
   - Monitor regulatory terms
   - Identify sensitive information

### Performance Considerations

```python
class OptimizedNER:
    def __init__(self):
        self.batch_size = 32
        self.cache = LRUCache(maxsize=1000)
        
    def batch_process_documents(self, documents: List[str]):
        """
        Process documents in batches for efficiency
        """
        results = []
        
        for i in range(0, len(documents), self.batch_size):
            batch = documents[i:i + self.batch_size]
            
            # Check cache
            uncached = []
            cached_results = {}
            
            for doc in batch:
                doc_hash = hashlib.md5(doc.encode()).hexdigest()
                if doc_hash in self.cache:
                    cached_results[doc] = self.cache[doc_hash]
                else:
                    uncached.append(doc)
            
            # Process uncached documents
            if uncached:
                batch_results = self.ner_model.batch_process(uncached)
                
                # Update cache
                for doc, result in zip(uncached, batch_results):
                    doc_hash = hashlib.md5(doc.encode()).hexdigest()
                    self.cache[doc_hash] = result
                    cached_results[doc] = result
            
            results.extend(cached_results.values())
        
        return results
```

---

## 🔗 How All Features Work Together

### Integrated Advanced Search System

When combining all these features, you create a powerful search and discovery system:

```python
class IntegratedAdvancedSearch:
    def __init__(self):
        self.ner = NamedEntityRecognizer()
        self.filter_engine = AdvancedSearchFilter()
        self.cross_ref = CrossReferenceSearch()
        self.knowledge_graph = KnowledgeGraphRAG()
        
    def intelligent_search(self, query: str, options: Dict):
        """
        Perform intelligent search using all advanced features
        """
        # Step 1: Extract entities from query
        query_entities = self.ner.extract_entities(query)
        
        # Step 2: Build filters based on entities
        auto_filters = self.build_filters_from_entities(query_entities)
        
        # Step 3: Merge with user-provided filters
        final_filters = self.merge_filters(auto_filters, options.get("filters", {}))
        
        # Step 4: Execute filtered search
        primary_results = self.filter_engine.search({
            "text": query,
            "filters": final_filters,
            "entities": query_entities
        })
        
        # Step 5: Expand with cross-references
        if options.get("include_references", True):
            related_docs = self.cross_ref.find_related_documents(
                primary_results,
                depth=options.get("reference_depth", 2)
            )
            primary_results.extend(related_docs)
        
        # Step 6: Enrich with knowledge graph
        if options.get("use_knowledge_graph", True):
            kg_context = self.knowledge_graph.get_context_for_entities(
                query_entities
            )
            primary_results = self.enrich_with_graph_data(
                primary_results, 
                kg_context
            )
        
        # Step 7: Rank and return results
        return self.rank_results(primary_results, query, query_entities)
```

### Example: Complete Advanced Query

**User Query**: "Find all recent financial reports from automotive companies discussing EV investments over $1 billion, excluding draft documents"

**System Process**:

1. **NER Extraction**:
   - Entities: "automotive companies" (ORG type), "EV" (TOPIC), "$1 billion" (MONEY)
   - Time: "recent" → last 12 months

2. **Filter Construction**:
   ```python
   filters = {
       "industry": "automotive",
       "document_type": "financial_report",
       "date": {"$gte": "2024-01-01"},
       "mentioned_amount": {"$gte": 1000000000},
       "topics": {"$contains": ["EV", "electric vehicle"]},
       "status": {"$ne": "draft"}
   }
   ```

3. **Cross-Reference Expansion**:
   - Find related analyst reports
   - Include referenced competitor reports
   - Add industry comparison documents

4. **Knowledge Graph Enhancement**:
   - Link companies to their EV projects
   - Add context about investment history
   - Include competitive landscape

5. **Final Result**:
   - Ranked list of relevant documents
   - Entity highlights
   - Relationship visualization
   - Filter summary

---

*These advanced search features transform your RAG system into a sophisticated information retrieval platform capable of handling complex queries with precision and intelligence.* 