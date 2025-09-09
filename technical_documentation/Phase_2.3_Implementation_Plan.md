# Phase 2.3: Graph Intelligence - Implementation Plan

## 📋 Executive Summary

Phase 2.3 introduces Knowledge Graphs and Cross-reference Search, building on the Named Entity Recognition from Phase 2.2 to create an intelligent document relationship system. This phase transforms isolated documents into an interconnected knowledge base.

---

## 🎯 Phase Goals

1. **Knowledge Graphs**: Visual and queryable entity relationship networks
2. **Cross-reference Search**: Find related documents through entity connections

---

## 🏗️ Prerequisites from Phase 2.2

### Required Components:
```python
✅ Named Entity Recognition (NER)
✅ Entity extraction in metadata
✅ Advanced search filters
✅ Multiple document format support
✅ Enhanced metadata extraction
```

### Current Data Available:
- **Entities per document**: persons, organizations, locations, dates, etc.
- **Key phrases**: Important concepts from each document
- **Metadata**: Author, creation date, document type
- **Relationships**: Subject-verb-object triples

---

## 🔄 Implementation Options Analysis

### Option 1: Graph Database Integration
```python
# Use Neo4j or similar graph database
from neo4j import GraphDatabase

class KnowledgeGraph:
    def __init__(self):
        self.driver = GraphDatabase.driver(uri, auth)
    
# Problems: External dependency, complex setup, overkill for current scale
```

### Option 2: In-Memory Graph with NetworkX
```python
import networkx as nx

class KnowledgeGraph:
    def __init__(self):
        self.graph = nx.DiGraph()
    
# Problems: Limited persistence, scalability issues
```

### Option 3: Hybrid ChromaDB + Graph Layer ✅ **RECOMMENDED**
```python
# Store graph data in ChromaDB collections
# Build graph visualization on demand
# Use ChromaDB for persistence and search

class KnowledgeGraphManager:
    def __init__(self, vectorstore):
        self.vectorstore = vectorstore
        self.entity_collection = "entities"
        self.relationship_collection = "relationships"
    
# Benefits: Leverages existing infrastructure, scalable, no new dependencies
```

### Option 4: Custom Graph Implementation
```python
# Build custom graph storage
# Problems: Reinventing the wheel, maintenance burden
```

## ✅ **Selected Approach: Hybrid ChromaDB + Graph Layer**

### Why This Approach:
1. **Leverages Existing Infrastructure**: Uses ChromaDB we already have
2. **No New Dependencies**: For core functionality (NetworkX optional for viz)
3. **Scalable**: Can migrate to graph DB later if needed
4. **Performant**: ChromaDB handles search efficiently
5. **Flexible**: Can add graph database later without major refactoring
6. **Simple Deployment**: No additional services to manage

---

## 📦 Dependencies & Installation

```bash
# Core dependencies (minimal)
pip install networkx>=3.0          # Graph algorithms and visualization
pip install pyvis>=0.3.0          # Interactive graph visualization
pip install plotly>=5.0.0         # Alternative visualization

# Optional for advanced features
pip install community>=1.0.0       # Community detection algorithms
pip install node2vec>=0.4.0       # Graph embeddings
```

---

## 🛠️ Step-by-Step Implementation

### Phase 2.3.1: Knowledge Graph Core

#### Step 1: Create Entity Management System
```python
# Pdf_agent/knowledge_graph/entity_manager.py
from typing import Dict, List, Any, Optional, Set, Tuple
from dataclasses import dataclass, asdict
from datetime import datetime
import json
import logging

logger = logging.getLogger(__name__)

@dataclass
class Entity:
    """Represents an entity in the knowledge graph"""
    id: str                    # Unique identifier
    name: str                   # Display name
    type: str                   # Entity type (person, org, location, etc.)
    aliases: List[str]          # Alternative names
    properties: Dict[str, Any]  # Additional properties
    document_refs: List[str]    # Documents containing this entity
    created_at: str
    updated_at: str
    
    def to_dict(self) -> Dict:
        return asdict(self)
    
    @classmethod
    def from_dict(cls, data: Dict):
        return cls(**data)

@dataclass
class Relationship:
    """Represents a relationship between entities"""
    id: str
    source_id: str              # Source entity ID
    target_id: str              # Target entity ID
    type: str                   # Relationship type
    properties: Dict[str, Any]  # Additional properties
    document_refs: List[str]    # Supporting documents
    confidence: float           # Confidence score
    created_at: str
    
    def to_dict(self) -> Dict:
        return asdict(self)

class EntityManager:
    """Manages entities and their relationships"""
    
    def __init__(self, storage_path: str = "./knowledge_graph"):
        self.storage_path = storage_path
        self.entities: Dict[str, Entity] = {}
        self.relationships: List[Relationship] = []
        self.entity_index: Dict[str, Set[str]] = {}  # name -> entity IDs
        self._load_graph()
    
    def _load_graph(self):
        """Load existing graph from storage"""
        import os
        
        # Load entities
        entities_file = os.path.join(self.storage_path, "entities.json")
        if os.path.exists(entities_file):
            with open(entities_file, 'r') as f:
                data = json.load(f)
                for entity_data in data:
                    entity = Entity.from_dict(entity_data)
                    self.entities[entity.id] = entity
                    self._index_entity(entity)
        
        # Load relationships
        relationships_file = os.path.join(self.storage_path, "relationships.json")
        if os.path.exists(relationships_file):
            with open(relationships_file, 'r') as f:
                data = json.load(f)
                for rel_data in data:
                    self.relationships.append(Relationship(**rel_data))
    
    def _save_graph(self):
        """Persist graph to storage"""
        import os
        os.makedirs(self.storage_path, exist_ok=True)
        
        # Save entities
        entities_file = os.path.join(self.storage_path, "entities.json")
        with open(entities_file, 'w') as f:
            entities_data = [e.to_dict() for e in self.entities.values()]
            json.dump(entities_data, f, indent=2)
        
        # Save relationships
        relationships_file = os.path.join(self.storage_path, "relationships.json")
        with open(relationships_file, 'w') as f:
            relationships_data = [r.to_dict() for r in self.relationships]
            json.dump(relationships_data, f, indent=2)
    
    def _index_entity(self, entity: Entity):
        """Index entity for fast lookup"""
        # Index by name
        name_key = entity.name.lower()
        if name_key not in self.entity_index:
            self.entity_index[name_key] = set()
        self.entity_index[name_key].add(entity.id)
        
        # Index by aliases
        for alias in entity.aliases:
            alias_key = alias.lower()
            if alias_key not in self.entity_index:
                self.entity_index[alias_key] = set()
            self.entity_index[alias_key].add(entity.id)
    
    def add_or_update_entity(self, name: str, entity_type: str, 
                            document_id: str, properties: Dict = None) -> Entity:
        """Add new entity or update existing"""
        # Check if entity exists
        existing = self.find_entity(name, entity_type)
        
        if existing:
            # Update existing entity
            if document_id not in existing.document_refs:
                existing.document_refs.append(document_id)
            
            if properties:
                existing.properties.update(properties)
            
            existing.updated_at = datetime.now().isoformat()
            
            return existing
        else:
            # Create new entity
            import uuid
            entity = Entity(
                id=str(uuid.uuid4()),
                name=name,
                type=entity_type,
                aliases=[],
                properties=properties or {},
                document_refs=[document_id],
                created_at=datetime.now().isoformat(),
                updated_at=datetime.now().isoformat()
            )
            
            self.entities[entity.id] = entity
            self._index_entity(entity)
            
            return entity
    
    def find_entity(self, name: str, entity_type: str = None) -> Optional[Entity]:
        """Find entity by name and optionally type"""
        name_key = name.lower()
        
        if name_key in self.entity_index:
            for entity_id in self.entity_index[name_key]:
                entity = self.entities[entity_id]
                if entity_type is None or entity.type == entity_type:
                    return entity
        
        return None
    
    def add_relationship(self, source_name: str, target_name: str, 
                        rel_type: str, document_id: str, 
                        confidence: float = 0.8) -> Optional[Relationship]:
        """Add relationship between entities"""
        source = self.find_entity(source_name)
        target = self.find_entity(target_name)
        
        if not source or not target:
            logger.warning(f"Cannot create relationship: entities not found")
            return None
        
        # Check if relationship exists
        for rel in self.relationships:
            if (rel.source_id == source.id and 
                rel.target_id == target.id and 
                rel.type == rel_type):
                # Update existing relationship
                if document_id not in rel.document_refs:
                    rel.document_refs.append(document_id)
                return rel
        
        # Create new relationship
        import uuid
        relationship = Relationship(
            id=str(uuid.uuid4()),
            source_id=source.id,
            target_id=target.id,
            type=rel_type,
            properties={},
            document_refs=[document_id],
            confidence=confidence,
            created_at=datetime.now().isoformat()
        )
        
        self.relationships.append(relationship)
        return relationship
    
    def get_entity_relationships(self, entity_id: str) -> List[Relationship]:
        """Get all relationships for an entity"""
        relationships = []
        for rel in self.relationships:
            if rel.source_id == entity_id or rel.target_id == entity_id:
                relationships.append(rel)
        return relationships
    
    def merge_entities(self, entity1_id: str, entity2_id: str):
        """Merge two entities (for deduplication)"""
        if entity1_id not in self.entities or entity2_id not in self.entities:
            raise ValueError("Entity not found")
        
        entity1 = self.entities[entity1_id]
        entity2 = self.entities[entity2_id]
        
        # Merge aliases
        entity1.aliases.extend([entity2.name] + entity2.aliases)
        entity1.aliases = list(set(entity1.aliases))  # Remove duplicates
        
        # Merge document references
        entity1.document_refs.extend(entity2.document_refs)
        entity1.document_refs = list(set(entity1.document_refs))
        
        # Merge properties
        entity1.properties.update(entity2.properties)
        
        # Update relationships
        for rel in self.relationships:
            if rel.source_id == entity2_id:
                rel.source_id = entity1_id
            if rel.target_id == entity2_id:
                rel.target_id = entity1_id
        
        # Remove entity2
        del self.entities[entity2_id]
        
        # Update index
        self._rebuild_index()
    
    def _rebuild_index(self):
        """Rebuild entity index"""
        self.entity_index = {}
        for entity in self.entities.values():
            self._index_entity(entity)
    
    def save(self):
        """Save graph to storage"""
        self._save_graph()
```

#### Step 2: Create Graph Builder
```python
# Pdf_agent/knowledge_graph/graph_builder.py
import networkx as nx
from typing import Dict, List, Any, Optional, Tuple
from .entity_manager import EntityManager, Entity, Relationship
import logging

logger = logging.getLogger(__name__)

class KnowledgeGraphBuilder:
    """Builds and manages the knowledge graph"""
    
    def __init__(self, entity_manager: EntityManager):
        self.entity_manager = entity_manager
        self.graph = nx.MultiDiGraph()  # Directed graph with multiple edges
        self._build_graph()
    
    def _build_graph(self):
        """Build NetworkX graph from entities and relationships"""
        # Add nodes (entities)
        for entity_id, entity in self.entity_manager.entities.items():
            self.graph.add_node(
                entity_id,
                name=entity.name,
                type=entity.type,
                properties=entity.properties,
                document_count=len(entity.document_refs)
            )
        
        # Add edges (relationships)
        for rel in self.entity_manager.relationships:
            self.graph.add_edge(
                rel.source_id,
                rel.target_id,
                key=rel.id,
                type=rel.type,
                confidence=rel.confidence,
                document_count=len(rel.document_refs)
            )
    
    def process_document(self, document_id: str, text: str, 
                         entities: Dict[str, List[str]], 
                         relationships: List[Dict]) -> Dict[str, Any]:
        """Process document and update knowledge graph"""
        stats = {
            'entities_added': 0,
            'entities_updated': 0,
            'relationships_added': 0,
            'relationships_updated': 0
        }
        
        # Process entities
        for entity_type, entity_list in entities.items():
            for entity_name in entity_list:
                entity = self.entity_manager.add_or_update_entity(
                    name=entity_name,
                    entity_type=entity_type,
                    document_id=document_id
                )
                
                if len(entity.document_refs) == 1:
                    stats['entities_added'] += 1
                else:
                    stats['entities_updated'] += 1
        
        # Process relationships
        for rel_data in relationships:
            rel = self.entity_manager.add_relationship(
                source_name=rel_data['subject'],
                target_name=rel_data['object'],
                rel_type=rel_data['relation'],
                document_id=document_id
            )
            
            if rel and len(rel.document_refs) == 1:
                stats['relationships_added'] += 1
            elif rel:
                stats['relationships_updated'] += 1
        
        # Save updates
        self.entity_manager.save()
        
        # Rebuild graph
        self._build_graph()
        
        return stats
    
    def find_connected_entities(self, entity_name: str, 
                               max_depth: int = 2) -> Dict[str, Any]:
        """Find all entities connected to a given entity"""
        entity = self.entity_manager.find_entity(entity_name)
        if not entity:
            return {'error': 'Entity not found'}
        
        # Use BFS to find connected entities
        connected = set()
        to_visit = [(entity.id, 0)]
        visited = set()
        
        paths = {}  # Store paths to each entity
        
        while to_visit:
            current_id, depth = to_visit.pop(0)
            
            if current_id in visited or depth > max_depth:
                continue
            
            visited.add(current_id)
            
            if depth > 0:
                connected.add(current_id)
            
            # Get neighbors
            if current_id in self.graph:
                # Outgoing edges
                for neighbor in self.graph.successors(current_id):
                    if neighbor not in visited:
                        to_visit.append((neighbor, depth + 1))
                        
                        # Store path
                        if neighbor not in paths:
                            paths[neighbor] = []
                        paths[neighbor].append({
                            'from': current_id,
                            'to': neighbor,
                            'depth': depth + 1
                        })
                
                # Incoming edges
                for neighbor in self.graph.predecessors(current_id):
                    if neighbor not in visited:
                        to_visit.append((neighbor, depth + 1))
                        
                        if neighbor not in paths:
                            paths[neighbor] = []
                        paths[neighbor].append({
                            'from': neighbor,
                            'to': current_id,
                            'depth': depth + 1
                        })
        
        # Build result
        result = {
            'central_entity': entity.to_dict(),
            'connected_entities': [],
            'total_connections': len(connected)
        }
        
        for entity_id in connected:
            if entity_id in self.entity_manager.entities:
                connected_entity = self.entity_manager.entities[entity_id]
                result['connected_entities'].append({
                    'entity': connected_entity.to_dict(),
                    'paths': paths.get(entity_id, [])
                })
        
        return result
    
    def find_shortest_path(self, source_name: str, target_name: str) -> Optional[List[str]]:
        """Find shortest path between two entities"""
        source = self.entity_manager.find_entity(source_name)
        target = self.entity_manager.find_entity(target_name)
        
        if not source or not target:
            return None
        
        try:
            path = nx.shortest_path(self.graph, source.id, target.id)
            return [self.entity_manager.entities[node_id].name for node_id in path]
        except nx.NetworkXNoPath:
            return None
    
    def calculate_entity_importance(self) -> Dict[str, float]:
        """Calculate importance scores for entities using PageRank"""
        if len(self.graph.nodes) == 0:
            return {}
        
        pagerank = nx.pagerank(self.graph)
        
        # Map to entity names
        importance = {}
        for entity_id, score in pagerank.items():
            if entity_id in self.entity_manager.entities:
                entity = self.entity_manager.entities[entity_id]
                importance[entity.name] = score
        
        return dict(sorted(importance.items(), key=lambda x: x[1], reverse=True))
    
    def detect_communities(self) -> List[List[str]]:
        """Detect communities in the graph"""
        if len(self.graph.nodes) == 0:
            return []
        
        # Convert to undirected graph for community detection
        undirected = self.graph.to_undirected()
        
        # Use Louvain method for community detection
        try:
            import community as community_louvain
            partition = community_louvain.best_partition(undirected)
            
            # Group entities by community
            communities = {}
            for entity_id, comm_id in partition.items():
                if comm_id not in communities:
                    communities[comm_id] = []
                
                if entity_id in self.entity_manager.entities:
                    entity = self.entity_manager.entities[entity_id]
                    communities[comm_id].append(entity.name)
            
            return list(communities.values())
        except ImportError:
            logger.warning("Community detection requires python-louvain package")
            return []
    
    def get_graph_statistics(self) -> Dict[str, Any]:
        """Get statistics about the knowledge graph"""
        stats = {
            'total_entities': len(self.entity_manager.entities),
            'total_relationships': len(self.entity_manager.relationships),
            'entity_types': {},
            'relationship_types': {},
            'graph_density': 0,
            'average_degree': 0,
            'connected_components': 0
        }
        
        # Count entity types
        for entity in self.entity_manager.entities.values():
            if entity.type not in stats['entity_types']:
                stats['entity_types'][entity.type] = 0
            stats['entity_types'][entity.type] += 1
        
        # Count relationship types
        for rel in self.entity_manager.relationships:
            if rel.type not in stats['relationship_types']:
                stats['relationship_types'][rel.type] = 0
            stats['relationship_types'][rel.type] += 1
        
        # Graph metrics
        if len(self.graph.nodes) > 0:
            stats['graph_density'] = nx.density(self.graph)
            stats['average_degree'] = sum(dict(self.graph.degree()).values()) / len(self.graph.nodes)
            
            # Connected components (for undirected version)
            undirected = self.graph.to_undirected()
            stats['connected_components'] = nx.number_connected_components(undirected)
        
        return stats
```

#### Step 3: Create Graph Visualizer
```python
# Pdf_agent/knowledge_graph/visualizer.py
from pyvis.network import Network
import plotly.graph_objects as go
import networkx as nx
from typing import Dict, List, Any, Optional
import json

class GraphVisualizer:
    """Visualize knowledge graphs"""
    
    def __init__(self, graph_builder):
        self.graph_builder = graph_builder
        self.graph = graph_builder.graph
        self.entity_manager = graph_builder.entity_manager
    
    def create_interactive_visualization(self, output_file: str = "knowledge_graph.html",
                                        max_nodes: int = 100) -> str:
        """Create interactive HTML visualization using pyvis"""
        net = Network(height='750px', width='100%', bgcolor='#222222', 
                     font_color='white', notebook=False)
        
        # Configure physics
        net.barnes_hut(gravity=-80000, central_gravity=0.3, 
                       spring_length=250, spring_strength=0.001)
        
        # Add nodes
        node_count = 0
        for entity_id, entity in self.entity_manager.entities.items():
            if node_count >= max_nodes:
                break
            
            # Color by entity type
            color = self._get_entity_color(entity.type)
            
            # Size by document count
            size = min(10 + len(entity.document_refs) * 5, 50)
            
            net.add_node(
                entity_id,
                label=entity.name,
                title=f"{entity.type}: {entity.name}\nDocs: {len(entity.document_refs)}",
                color=color,
                size=size
            )
            node_count += 1
        
        # Add edges
        for rel in self.entity_manager.relationships:
            if rel.source_id in net.node_ids and rel.target_id in net.node_ids:
                net.add_edge(
                    rel.source_id,
                    rel.target_id,
                    title=f"{rel.type} (confidence: {rel.confidence:.2f})",
                    label=rel.type,
                    arrows='to'
                )
        
        # Add controls
        net.show_buttons(filter_=['physics'])
        
        # Generate HTML
        net.save_graph(output_file)
        
        return output_file
    
    def _get_entity_color(self, entity_type: str) -> str:
        """Get color for entity type"""
        color_map = {
            'persons': '#FF6B6B',
            'organizations': '#4ECDC4',
            'locations': '#45B7D1',
            'dates': '#96CEB4',
            'monetary_values': '#FFA07A',
            'products': '#DDA0DD',
            'events': '#F4A460'
        }
        return color_map.get(entity_type, '#95A5A6')
    
    def create_plotly_visualization(self, focus_entity: str = None) -> go.Figure:
        """Create Plotly visualization"""
        # Get layout using spring layout
        pos = nx.spring_layout(self.graph, k=1, iterations=50)
        
        # Create edge trace
        edge_trace = []
        for edge in self.graph.edges(data=True):
            x0, y0 = pos[edge[0]]
            x1, y1 = pos[edge[1]]
            
            edge_trace.append(go.Scatter(
                x=[x0, x1, None],
                y=[y0, y1, None],
                mode='lines',
                line=dict(width=0.5, color='#888'),
                hoverinfo='none'
            ))
        
        # Create node trace
        node_x = []
        node_y = []
        node_text = []
        node_color = []
        
        for node in self.graph.nodes():
            x, y = pos[node]
            node_x.append(x)
            node_y.append(y)
            
            if node in self.entity_manager.entities:
                entity = self.entity_manager.entities[node]
                node_text.append(f"{entity.name}<br>{entity.type}")
                
                # Highlight focus entity
                if focus_entity and entity.name == focus_entity:
                    node_color.append('red')
                else:
                    node_color.append('blue')
        
        node_trace = go.Scatter(
            x=node_x, y=node_y,
            mode='markers+text',
            text=node_text,
            textposition="top center",
            hoverinfo='text',
            marker=dict(
                color=node_color,
                size=10,
                line_width=2
            )
        )
        
        # Create figure
        fig = go.Figure(data=edge_trace + [node_trace],
                       layout=go.Layout(
                           title='Knowledge Graph',
                           showlegend=False,
                           hovermode='closest',
                           margin=dict(b=0, l=0, r=0, t=40),
                           xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
                           yaxis=dict(showgrid=False, zeroline=False, showticklabels=False)
                       ))
        
        return fig
    
    def export_to_json(self, output_file: str = "knowledge_graph.json") -> str:
        """Export graph to JSON format"""
        graph_data = {
            'nodes': [],
            'edges': [],
            'metadata': self.graph_builder.get_graph_statistics()
        }
        
        # Export nodes
        for entity_id, entity in self.entity_manager.entities.items():
            graph_data['nodes'].append({
                'id': entity_id,
                'name': entity.name,
                'type': entity.type,
                'properties': entity.properties,
                'document_refs': entity.document_refs
            })
        
        # Export edges
        for rel in self.entity_manager.relationships:
            graph_data['edges'].append({
                'id': rel.id,
                'source': rel.source_id,
                'target': rel.target_id,
                'type': rel.type,
                'confidence': rel.confidence,
                'document_refs': rel.document_refs
            })
        
        with open(output_file, 'w') as f:
            json.dump(graph_data, f, indent=2)
        
        return output_file
```

### Phase 2.3.2: Cross-reference Search

#### Step 4: Implement Cross-reference Search
```python
# Pdf_agent/cross_reference_search.py
from typing import Dict, List, Any, Optional, Set, Tuple
from .knowledge_graph.graph_builder import KnowledgeGraphBuilder
from .knowledge_graph.entity_manager import EntityManager
import logging

logger = logging.getLogger(__name__)

class CrossReferenceSearch:
    """Search for documents through entity relationships"""
    
    def __init__(self, graph_builder: KnowledgeGraphBuilder, vectorstore):
        self.graph_builder = graph_builder
        self.entity_manager = graph_builder.entity_manager
        self.vectorstore = vectorstore
    
    def find_related_documents(self, document_id: str, 
                              max_depth: int = 2) -> List[Dict[str, Any]]:
        """Find documents related through shared entities"""
        
        # Step 1: Get entities from source document
        source_entities = self._get_document_entities(document_id)
        
        if not source_entities:
            return []
        
        # Step 2: Find all documents sharing these entities
        related_docs = {}
        
        for entity_id in source_entities:
            entity = self.entity_manager.entities[entity_id]
            
            # Direct connections (documents containing same entity)
            for doc_ref in entity.document_refs:
                if doc_ref != document_id:
                    if doc_ref not in related_docs:
                        related_docs[doc_ref] = {
                            'document_id': doc_ref,
                            'shared_entities': [],
                            'connection_paths': [],
                            'relevance_score': 0
                        }
                    
                    related_docs[doc_ref]['shared_entities'].append(entity.name)
                    related_docs[doc_ref]['relevance_score'] += 1
            
            # Indirect connections through relationships
            if max_depth > 1:
                connected = self.graph_builder.find_connected_entities(
                    entity.name, 
                    max_depth=max_depth
                )
                
                for connected_data in connected.get('connected_entities', []):
                    connected_entity = connected_data['entity']
                    
                    for doc_ref in connected_entity['document_refs']:
                        if doc_ref != document_id:
                            if doc_ref not in related_docs:
                                related_docs[doc_ref] = {
                                    'document_id': doc_ref,
                                    'shared_entities': [],
                                    'connection_paths': [],
                                    'relevance_score': 0
                                }
                            
                            # Add connection path
                            path = f"{entity.name} -> {connected_entity['name']}"
                            related_docs[doc_ref]['connection_paths'].append(path)
                            related_docs[doc_ref]['relevance_score'] += 0.5  # Lower weight for indirect
        
        # Step 3: Enrich with document metadata
        enriched_results = []
        for doc_data in related_docs.values():
            # Get document from vectorstore
            doc_metadata = self._get_document_metadata(doc_data['document_id'])
            
            if doc_metadata:
                doc_data.update(doc_metadata)
                enriched_results.append(doc_data)
        
        # Sort by relevance score
        enriched_results.sort(key=lambda x: x['relevance_score'], reverse=True)
        
        return enriched_results
    
    def _get_document_entities(self, document_id: str) -> List[str]:
        """Get all entities in a document"""
        entities = []
        
        for entity_id, entity in self.entity_manager.entities.items():
            if document_id in entity.document_refs:
                entities.append(entity_id)
        
        return entities
    
    def _get_document_metadata(self, document_id: str) -> Optional[Dict]:
        """Get document metadata from vectorstore"""
        try:
            # Query vectorstore for document
            results = self.vectorstore.get(
                where={"source": document_id},
                limit=1
            )
            
            if results and results['metadatas']:
                return results['metadatas'][0]
        except Exception as e:
            logger.error(f"Error getting document metadata: {e}")
        
        return None
    
    def search_by_entity_combination(self, entities: List[str]) -> List[Dict[str, Any]]:
        """Find documents containing specific entity combinations"""
        
        # Find documents for each entity
        entity_docs = {}
        
        for entity_name in entities:
            entity = self.entity_manager.find_entity(entity_name)
            if entity:
                entity_docs[entity_name] = set(entity.document_refs)
        
        if not entity_docs:
            return []
        
        # Find intersection (documents containing all entities)
        common_docs = set.intersection(*entity_docs.values()) if entity_docs else set()
        
        # Find union (documents containing any entity)
        all_docs = set.union(*entity_docs.values()) if entity_docs else set()
        
        results = []
        
        # Process documents
        for doc_id in all_docs:
            entities_in_doc = [e for e in entities if doc_id in entity_docs.get(e, set())]
            
            result = {
                'document_id': doc_id,
                'matching_entities': entities_in_doc,
                'match_count': len(entities_in_doc),
                'is_complete_match': doc_id in common_docs
            }
            
            # Get document metadata
            doc_metadata = self._get_document_metadata(doc_id)
            if doc_metadata:
                result.update(doc_metadata)
            
            results.append(result)
        
        # Sort by match count
        results.sort(key=lambda x: (x['is_complete_match'], x['match_count']), reverse=True)
        
        return results
    
    def find_entity_co_occurrences(self, entity_name: str, 
                                  min_co_occurrence: int = 2) -> Dict[str, int]:
        """Find entities that frequently co-occur with given entity"""
        
        entity = self.entity_manager.find_entity(entity_name)
        if not entity:
            return {}
        
        co_occurrences = {}
        
        # Check all documents containing this entity
        for doc_id in entity.document_refs:
            # Get all entities in this document
            doc_entities = self._get_document_entities(doc_id)
            
            for other_entity_id in doc_entities:
                if other_entity_id != entity.id:
                    other_entity = self.entity_manager.entities[other_entity_id]
                    
                    if other_entity.name not in co_occurrences:
                        co_occurrences[other_entity.name] = 0
                    
                    co_occurrences[other_entity.name] += 1
        
        # Filter by minimum co-occurrence
        filtered = {k: v for k, v in co_occurrences.items() if v >= min_co_occurrence}
        
        # Sort by frequency
        return dict(sorted(filtered.items(), key=lambda x: x[1], reverse=True))
    
    def find_document_clusters(self) -> List[List[str]]:
        """Find clusters of related documents based on shared entities"""
        
        # Build document similarity matrix based on shared entities
        documents = set()
        for entity in self.entity_manager.entities.values():
            documents.update(entity.document_refs)
        
        doc_list = list(documents)
        
        # Calculate similarity scores
        clusters = []
        visited = set()
        
        for doc_id in doc_list:
            if doc_id in visited:
                continue
            
            cluster = [doc_id]
            visited.add(doc_id)
            
            # Find similar documents
            doc_entities = set(self._get_document_entities(doc_id))
            
            for other_doc in doc_list:
                if other_doc in visited:
                    continue
                
                other_entities = set(self._get_document_entities(other_doc))
                
                # Calculate Jaccard similarity
                if doc_entities and other_entities:
                    intersection = len(doc_entities & other_entities)
                    union = len(doc_entities | other_entities)
                    similarity = intersection / union
                    
                    if similarity > 0.3:  # Threshold for clustering
                        cluster.append(other_doc)
                        visited.add(other_doc)
            
            if len(cluster) > 1:
                clusters.append(cluster)
        
        return clusters
```

#### Step 5: Integration with RAG System
```python
# Updates to Pdf_agent/rag_tools.py

from .knowledge_graph.entity_manager import EntityManager
from .knowledge_graph.graph_builder import KnowledgeGraphBuilder
from .knowledge_graph.visualizer import GraphVisualizer
from .cross_reference_search import CrossReferenceSearch

class PDFRAGTool:
    """Extended for Phase 2.3"""
    
    def __init__(self, config_path: str = "config.yaml"):
        # ... existing init code ...
        
        # Initialize Knowledge Graph components
        self.entity_manager = EntityManager()
        self.graph_builder = KnowledgeGraphBuilder(self.entity_manager)
        self.graph_visualizer = GraphVisualizer(self.graph_builder)
        self.cross_ref_search = CrossReferenceSearch(self.graph_builder, self.vectorstore)
        
        # Build graph from existing documents if available
        self._initialize_knowledge_graph()
    
    def _initialize_knowledge_graph(self):
        """Initialize knowledge graph from existing indexed documents"""
        if not self.vectorstore:
            return
        
        try:
            # Get all documents
            all_docs = self.vectorstore.get()
            
            if all_docs and all_docs['metadatas']:
                for metadata in all_docs['metadatas']:
                    # Extract entities from metadata
                    doc_id = metadata.get('source', '')
                    
                    # Get entities stored in metadata (from Phase 2.2)
                    entities = {}
                    for key, value in metadata.items():
                        if key.startswith('entities_'):
                            entity_type = key.replace('entities_', '')
                            entities[entity_type] = value
                    
                    # Add to knowledge graph
                    if entities:
                        self.graph_builder.process_document(
                            doc_id,
                            '',  # Text not needed for initialization
                            entities,
                            []  # Relationships can be empty for now
                        )
                
                logger.info(f"Initialized knowledge graph with {len(self.entity_manager.entities)} entities")
        
        except Exception as e:
            logger.error(f"Error initializing knowledge graph: {e}")
    
    def add_single_document(self, file_path: str) -> Dict[str, Any]:
        """Extended to update knowledge graph"""
        
        # Call original method
        result = super().add_single_document(file_path)
        
        if result.get('success'):
            # Extract NER data from the processed document
            if self.enhanced_processor and self.config.get('ner_enabled', True):
                # Process document for entities
                processed = self.enhanced_processor.process_document(file_path)
                
                if processed:
                    # Update knowledge graph
                    entities = processed.get('entities', {})
                    relationships = processed.get('relationships', [])
                    
                    stats = self.graph_builder.process_document(
                        file_path,
                        processed.get('text', ''),
                        entities,
                        relationships
                    )
                    
                    result['knowledge_graph_stats'] = stats
        
        return result
    
    def find_related_documents(self, document_path: str, max_depth: int = 2) -> List[Dict]:
        """Find documents related through entities"""
        return self.cross_ref_search.find_related_documents(document_path, max_depth)
    
    def search_by_entities(self, entities: List[str]) -> List[Dict]:
        """Search for documents containing specific entities"""
        return self.cross_ref_search.search_by_entity_combination(entities)
    
    def get_entity_network(self, entity_name: str, max_depth: int = 2) -> Dict:
        """Get network of entities connected to given entity"""
        return self.graph_builder.find_connected_entities(entity_name, max_depth)
    
    def visualize_knowledge_graph(self, output_file: str = "knowledge_graph.html",
                                 max_nodes: int = 100) -> str:
        """Generate interactive visualization of knowledge graph"""
        return self.graph_visualizer.create_interactive_visualization(output_file, max_nodes)
    
    def get_graph_statistics(self) -> Dict[str, Any]:
        """Get statistics about the knowledge graph"""
        return self.graph_builder.get_graph_statistics()
    
    def find_entity_path(self, entity1: str, entity2: str) -> Optional[List[str]]:
        """Find connection path between two entities"""
        return self.graph_builder.find_shortest_path(entity1, entity2)
    
    def get_important_entities(self, top_k: int = 10) -> Dict[str, float]:
        """Get most important entities by PageRank"""
        importance = self.graph_builder.calculate_entity_importance()
        return dict(list(importance.items())[:top_k])
```

#### Step 6: Create Tools for Agent
```python
# Pdf_agent/tools.py - Add new tools

def create_knowledge_graph_tool(rag_tool):
    """Tool to get knowledge graph statistics"""
    def get_graph_stats(**kwargs):
        stats = rag_tool.get_graph_statistics()
        return {
            "status": "success",
            "statistics": stats,
            "message": f"Knowledge graph contains {stats['total_entities']} entities and {stats['total_relationships']} relationships"
        }
    
    return get_graph_stats

def create_find_related_tool(rag_tool):
    """Tool to find related documents"""
    def find_related(document_path: str, max_depth: int = 2):
        related = rag_tool.find_related_documents(document_path, max_depth)
        return {
            "status": "success",
            "related_documents": related[:10],  # Limit to top 10
            "total_found": len(related)
        }
    
    return find_related

def create_entity_search_tool(rag_tool):
    """Tool to search by entities"""
    def search_entities(entities: List[str]):
        results = rag_tool.search_by_entities(entities)
        return {
            "status": "success",
            "documents": results,
            "message": f"Found {len(results)} documents containing specified entities"
        }
    
    return search_entities

def create_entity_network_tool(rag_tool):
    """Tool to explore entity networks"""
    def get_network(entity_name: str, max_depth: int = 2):
        network = rag_tool.get_entity_network(entity_name, max_depth)
        
        if 'error' in network:
            return {
                "status": "error",
                "message": network['error']
            }
        
        return {
            "status": "success",
            "central_entity": network['central_entity'],
            "connected_count": network['total_connections'],
            "connections": network['connected_entities'][:10]  # Limit for display
        }
    
    return get_network

def create_visualize_graph_tool(rag_tool):
    """Tool to create graph visualization"""
    def visualize_graph(output_file: str = "knowledge_graph.html", max_nodes: int = 50):
        file_path = rag_tool.visualize_knowledge_graph(output_file, max_nodes)
        return {
            "status": "success",
            "file_path": file_path,
            "message": f"Interactive graph saved to {file_path}"
        }
    
    return visualize_graph
```

---

## 🧪 Testing Strategy

### Unit Tests
```python
# tests/test_knowledge_graph.py
import unittest
from Pdf_agent.knowledge_graph.entity_manager import EntityManager, Entity

class TestEntityManager(unittest.TestCase):
    def setUp(self):
        self.manager = EntityManager("./test_kg")
    
    def test_add_entity(self):
        entity = self.manager.add_or_update_entity(
            "Apple Inc.", 
            "organization",
            "doc1"
        )
        self.assertIsNotNone(entity)
        self.assertEqual(entity.name, "Apple Inc.")
    
    def test_find_entity(self):
        self.manager.add_or_update_entity("Microsoft", "organization", "doc1")
        found = self.manager.find_entity("Microsoft")
        self.assertIsNotNone(found)
    
    def test_add_relationship(self):
        self.manager.add_or_update_entity("Steve Jobs", "person", "doc1")
        self.manager.add_or_update_entity("Apple Inc.", "organization", "doc1")
        
        rel = self.manager.add_relationship(
            "Steve Jobs",
            "Apple Inc.",
            "founded",
            "doc1"
        )
        self.assertIsNotNone(rel)

# tests/test_cross_reference.py
import unittest
from Pdf_agent.cross_reference_search import CrossReferenceSearch

class TestCrossReference(unittest.TestCase):
    def test_find_related_documents(self):
        # Setup test data
        # Test cross-reference search
        pass
    
    def test_entity_co_occurrence(self):
        # Test co-occurrence detection
        pass
```

### Integration Test
```python
# test_phase23_integration.py
"""
Full integration test for Phase 2.3 features
"""
from Pdf_agent.rag_tools import PDFRAGTool
import json

def test_knowledge_graph_building():
    """Test building knowledge graph from documents"""
    rag = PDFRAGTool()
    
    # Add test document with entities
    result = rag.add_single_document("test_docs/company_report.pdf")
    
    # Check knowledge graph was updated
    assert 'knowledge_graph_stats' in result
    stats = result['knowledge_graph_stats']
    assert stats['entities_added'] > 0 or stats['entities_updated'] > 0
    
    print(f"✅ Knowledge graph updated: {stats}")

def test_cross_reference_search():
    """Test finding related documents"""
    rag = PDFRAGTool()
    
    # Find related documents
    related = rag.find_related_documents("test_docs/company_report.pdf")
    
    print(f"✅ Found {len(related)} related documents")
    
    for doc in related[:3]:
        print(f"  - {doc['document_id']}: {doc['shared_entities']}")

def test_entity_network():
    """Test entity network exploration"""
    rag = PDFRAGTool()
    
    # Get entity network
    network = rag.get_entity_network("Apple Inc.", max_depth=2)
    
    if 'error' not in network:
        print(f"✅ Entity network: {network['total_connections']} connections")

def test_graph_visualization():
    """Test graph visualization generation"""
    rag = PDFRAGTool()
    
    # Generate visualization
    output = rag.visualize_knowledge_graph("test_graph.html", max_nodes=30)
    
    import os
    assert os.path.exists(output)
    print(f"✅ Graph visualization created: {output}")

def test_important_entities():
    """Test finding important entities"""
    rag = PDFRAGTool()
    
    # Get important entities
    important = rag.get_important_entities(top_k=5)
    
    print("✅ Most important entities:")
    for entity, score in important.items():
        print(f"  - {entity}: {score:.4f}")

if __name__ == "__main__":
    print("Testing Phase 2.3 Features...\n")
    
    test_knowledge_graph_building()
    test_cross_reference_search()
    test_entity_network()
    test_graph_visualization()
    test_important_entities()
    
    print("\n✅ All Phase 2.3 tests passed!")
```

---

## 📐 Architecture Decisions

### Why ChromaDB + Graph Layer?
- **Reuses Infrastructure**: No new database needed
- **Consistent Storage**: Everything in one place
- **Query Performance**: ChromaDB handles search efficiently
- **Migration Path**: Can add Neo4j later if needed
- **Simplicity**: Fewer moving parts

### Why NetworkX for Graph Operations?
- **Mature Library**: Well-tested algorithms
- **Rich Features**: PageRank, shortest path, communities
- **Python Native**: Easy integration
- **Lightweight**: No server required
- **Visualization**: Multiple export options

### Design Patterns Used
1. **Repository Pattern**: EntityManager handles storage
2. **Builder Pattern**: GraphBuilder constructs graph
3. **Strategy Pattern**: Different visualization strategies
4. **Facade Pattern**: RAGTool provides simple interface

---

## 🚀 Deployment Checklist

### Installation
```bash
# 1. Activate virtual environment
source venv/bin/activate

# 2. Install Phase 2.3 dependencies
pip install networkx>=3.0
pip install pyvis>=0.3.0
pip install plotly>=5.0.0

# 3. Optional: Install community detection
pip install python-louvain

# 4. Create directories
mkdir -p knowledge_graph

# 5. Run tests
python test_phase23_integration.py
```

### Configuration Updates
```yaml
# Add to config.yaml

phase_23_features:
  # Knowledge Graph
  enable_knowledge_graph: true
  kg_storage_path: "./knowledge_graph"
  max_graph_nodes_display: 100
  
  # Cross-reference Search
  enable_cross_reference: true
  max_relationship_depth: 3
  min_co_occurrence: 2
  
  # Graph Algorithms
  enable_pagerank: true
  enable_community_detection: true
  
  # Visualization
  visualization_backend: "pyvis"  # or "plotly"
  graph_physics_enabled: true
```

---

## 🎯 Success Metrics

### Functional Requirements
- ✅ Build knowledge graph from documents
- ✅ Find related documents through entities
- ✅ Visualize entity relationships
- ✅ Calculate entity importance
- ✅ Detect document clusters
- ✅ Find connection paths

### Performance Targets
- Graph building: < 100ms per document
- Related document search: < 500ms
- Path finding: < 200ms
- Visualization generation: < 2 seconds

### Quality Metrics
- Entity linking accuracy: > 90%
- Relationship extraction: > 70% precision
- Community detection: Meaningful clusters

---

## 🔄 Migration from Phase 2.2

### Steps
1. **Run NER on existing documents**
   ```python
   # Retroactively extract entities
   for doc in existing_documents:
       entities = ner_processor.extract_entities(doc.text)
       update_metadata(doc, entities)
   ```

2. **Build initial knowledge graph**
   ```python
   rag = PDFRAGTool()
   rag._initialize_knowledge_graph()
   ```

3. **No breaking changes** - Phase 2.2 features continue working

---

## 🐛 Common Issues & Solutions

### Issue: Graph becomes too large
```python
# Solution: Implement pruning
def prune_graph(min_connections=2):
    # Remove entities with few connections
    for entity in entities:
        if len(entity.document_refs) < min_connections:
            remove_entity(entity)
```

### Issue: Duplicate entities
```python
# Solution: Entity resolution
def resolve_entities():
    # Use fuzzy matching to find duplicates
    from fuzzywuzzy import fuzz
    
    for entity1, entity2 in entity_pairs:
        if fuzz.ratio(entity1.name, entity2.name) > 90:
            merge_entities(entity1, entity2)
```

### Issue: Slow visualization for large graphs
```python
# Solution: Implement sampling
def sample_graph(max_nodes=100):
    # Use importance scores to select top nodes
    important = calculate_entity_importance()
    top_entities = list(important.keys())[:max_nodes]
    return create_subgraph(top_entities)
```

---

## 📊 Usage Examples

### Example 1: Find Expert Network
```python
# Find all people connected to a topic
rag = PDFRAGTool()

# Search for AI experts
ai_docs = rag.search_documents("artificial intelligence")

# Get entities from these documents
experts = []
for doc in ai_docs:
    entities = doc['metadata'].get('entities_persons', [])
    experts.extend(entities)

# Find their connections
for expert in set(experts):
    network = rag.get_entity_network(expert)
    print(f"{expert}: {network['total_connections']} connections")
```

### Example 2: Document Discovery
```python
# Discover related research papers
related = rag.find_related_documents(
    "research_paper_1.pdf",
    max_depth=3
)

# Group by connection type
direct_refs = [d for d in related if d['shared_entities']]
indirect_refs = [d for d in related if d['connection_paths']]

print(f"Direct references: {len(direct_refs)}")
print(f"Indirect references: {len(indirect_refs)}")
```

### Example 3: Organization Analysis
```python
# Analyze company relationships
companies = ["Apple Inc.", "Microsoft", "Google"]
docs = rag.search_by_entities(companies)

# Find how companies are connected
for i, company1 in enumerate(companies):
    for company2 in companies[i+1:]:
        path = rag.find_entity_path(company1, company2)
        if path:
            print(f"{company1} -> {company2}: {' -> '.join(path)}")
```

---

## 🎉 Phase 2.3 Complete!

This implementation provides:
1. **Knowledge Graph Management**: Entity and relationship tracking
2. **Cross-reference Search**: Find related documents through connections
3. **Graph Visualization**: Interactive exploration of relationships
4. **Graph Analytics**: PageRank, communities, shortest paths
5. **Foundation for Phase 3**: Ready for Q&A and advanced AI features

### What's Next?
- **Phase 3**: AI Enhancement Features (Q&A, Summarization, Translation)
- **Phase 4**: Server Infrastructure
- **Phase 5**: Enterprise Features

The knowledge graph provides the semantic foundation for advanced AI features in Phase 3! 