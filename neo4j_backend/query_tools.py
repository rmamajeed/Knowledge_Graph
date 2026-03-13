"""
Graph Query Tools for Neo4j Knowledge Graph.
Provides functions for the Insight Agent to explore and discover connections.
"""

import logging
from typing import Dict, Any, List, Optional, Tuple
from .client import get_client, Neo4jClient
from .ingestion import embed_text

logger = logging.getLogger(__name__)


class GraphQueryTools:
    """
    Query tools for exploring the knowledge graph.
    Used by the Insight Agent for discovery and connection finding.
    """
    
    def __init__(self, config_path: str = "./config.yaml"):
        self.client = get_client(config_path)
    
    def _get_source_documents(self, concept_names: List[str]) -> Dict[str, List[Dict]]:
        """
        Get source documents for a list of concept names.
        Returns dict mapping concept name to list of source docs.
        """
        if not concept_names:
            return {}
        
        query = """
        UNWIND $names as name
        MATCH (c:Concept {name: name})<-[:DEFINES]-(d:Document)
        RETURN c.name as concept, collect({title: d.title, path: d.path, domain: d.domain}) as sources
        """
        try:
            results = self.client.run_query(query, {"names": concept_names})
            return {r["concept"]: r["sources"] for r in results}
        except Exception as e:
            logger.warning(f"Error fetching source documents: {e}")
            return {}
    
    def find_connections(
        self, 
        source: str, 
        target: str, 
        max_depth: int = 5
    ) -> Dict[str, Any]:
        """
        Find shortest path(s) between two concepts or entities.
        Uses Neo4j's shortestPath algorithm.
        
        Args:
            source: Name of source concept/entity
            target: Name of target concept/entity
            max_depth: Maximum path length to search
            
        Returns:
            Dict with paths, relationships, and explanation
        """
        # Try to find path between any node types
        query = """
        MATCH (start), (end)
        WHERE (start:Concept OR start:Person OR start:Document OR start:Domain)
          AND (end:Concept OR end:Person OR end:Document OR end:Domain)
          AND (toLower(start.name) CONTAINS toLower($source) 
               OR toLower(start.title) CONTAINS toLower($source)
               OR toLower(start.id) CONTAINS toLower($source))
          AND (toLower(end.name) CONTAINS toLower($target) 
               OR toLower(end.title) CONTAINS toLower($target)
               OR toLower(end.id) CONTAINS toLower($target))
        WITH start, end
        MATCH path = shortestPath((start)-[*1..{max_depth}]-(end))
        RETURN path, 
               [node in nodes(path) | 
                CASE 
                    WHEN node:Concept THEN {type: 'Concept', name: node.name, definition: node.definition}
                    WHEN node:Person THEN {type: 'Person', name: node.name, role: node.role}
                    WHEN node:Document THEN {type: 'Document', title: node.title}
                    WHEN node:Domain THEN {type: 'Domain', name: node.name}
                    ELSE {type: labels(node)[0], name: coalesce(node.name, node.title, node.id)}
                END
               ] as node_details,
               [rel in relationships(path) | type(rel)] as rel_types
        LIMIT 5
        """.replace("{max_depth}", str(max_depth))
        
        try:
            results = self.client.run_query(query, {"source": source, "target": target})
            
            if not results:
                return {
                    "found": False,
                    "message": f"No connection found between '{source}' and '{target}' within {max_depth} hops",
                    "paths": []
                }
            
            paths = []
            for result in results:
                path_desc = []
                nodes = result["node_details"]
                rels = result["rel_types"]
                
                for i, node in enumerate(nodes):
                    path_desc.append(f"{node['type']}: {node.get('name', node.get('title', 'Unknown'))}")
                    if i < len(rels):
                        path_desc.append(f"--[{rels[i]}]-->")
                
                paths.append({
                    "nodes": nodes,
                    "relationships": rels,
                    "description": " ".join(path_desc)
                })
            
            return {
                "found": True,
                "source": source,
                "target": target,
                "num_paths": len(paths),
                "paths": paths
            }
            
        except Exception as e:
            logger.error(f"Error finding connections: {e}")
            return {"found": False, "error": str(e), "paths": []}
    
    def explore_neighbors(
        self, 
        concept: str, 
        depth: int = 2,
        limit: int = 20
    ) -> Dict[str, Any]:
        """
        Explore nodes connected to a given concept/entity.
        Returns the local neighborhood in the graph.
        
        Args:
            concept: Name of concept/entity to explore from
            depth: How many hops to explore
            limit: Maximum number of neighbors to return
            
        Returns:
            Dict with related concepts, people, documents
        """
        query = """
        MATCH (center)
        WHERE (center:Concept OR center:Person OR center:Document)
          AND (toLower(center.name) CONTAINS toLower($concept)
               OR toLower(center.title) CONTAINS toLower($concept))
        WITH center LIMIT 1
        
        // Get source document for center if it's a concept
        OPTIONAL MATCH (center:Concept)<-[:DEFINES]-(source_doc:Document)
        WITH center, collect(DISTINCT {title: source_doc.title, path: source_doc.path})[0] as center_source
        
        OPTIONAL MATCH (center)-[r1]-(neighbor1)
        WHERE neighbor1:Concept OR neighbor1:Person OR neighbor1:Document OR neighbor1:Domain
        WITH center, center_source, collect(DISTINCT {
            node: neighbor1,
            rel: type(r1),
            distance: 1
        }) as hop1
        
        OPTIONAL MATCH (center)-[]->(mid)-[r2]-(neighbor2)
        WHERE (neighbor2:Concept OR neighbor2:Person) 
          AND neighbor2 <> center
          AND $depth >= 2
        WITH center, center_source, hop1, collect(DISTINCT {
            node: neighbor2,
            rel: type(r2),
            via: CASE WHEN mid:Concept THEN mid.name ELSE coalesce(mid.title, mid.name) END,
            distance: 2
        })[0..$limit] as hop2
        
        RETURN {
            center: CASE 
                WHEN center:Concept THEN {type: 'Concept', name: center.name, definition: center.definition, source: center_source}
                WHEN center:Person THEN {type: 'Person', name: center.name, role: center.role}
                WHEN center:Document THEN {type: 'Document', title: center.title, path: center.path}
                ELSE {type: labels(center)[0], name: coalesce(center.name, center.title)}
            END,
            neighbors: [n in hop1 WHERE n.node IS NOT NULL | {
                type: labels(n.node)[0],
                name: coalesce(n.node.name, n.node.title),
                relationship: n.rel,
                distance: n.distance,
                definition: n.node.definition,
                path: n.node.path
            }][0..$limit],
            extended: [n in hop2 WHERE n.node IS NOT NULL | {
                type: labels(n.node)[0],
                name: coalesce(n.node.name, n.node.title),
                via: n.via,
                relationship: n.rel,
                distance: n.distance
            }]
        } as result
        """
        
        try:
            results = self.client.run_query(query, {
                "concept": concept, 
                "depth": depth, 
                "limit": limit
            })
            
            if not results or not results[0].get("result"):
                return {
                    "found": False,
                    "message": f"Concept '{concept}' not found in knowledge graph"
                }
            
            result = results[0]["result"]
            return {
                "found": True,
                "center": result["center"],
                "direct_neighbors": result["neighbors"],
                "extended_neighbors": result.get("extended", []),
                "total_connections": len(result["neighbors"]) + len(result.get("extended", []))
            }
            
        except Exception as e:
            logger.error(f"Error exploring neighbors: {e}")
            return {"found": False, "error": str(e)}
    
    def cross_domain_bridge(
        self, 
        domain1: Optional[str] = None,
        domain2: Optional[str] = None,
        limit: int = 10
    ) -> Dict[str, Any]:
        """
        Find concepts that bridge different domains.
        These are the cross-domain insights stored in the graph.
        
        Args:
            domain1: Optional first domain to filter
            domain2: Optional second domain to filter
            limit: Maximum number of bridges to return
            
        Returns:
            Dict with bridging concepts and their connections
        """
        # First, get cross-domain insight relationships
        query = """
        MATCH (s:Concept)-[r:CROSS_DOMAIN_INSIGHT]->(t:Concept)
        WHERE ($domain1 IS NULL OR s.domain CONTAINS $domain1 OR toLower(r.source_domain) CONTAINS toLower($domain1))
          AND ($domain2 IS NULL OR t.domain CONTAINS $domain2 OR toLower(r.target_domain) CONTAINS toLower($domain2))
        RETURN {
            source: {name: s.name, domain: coalesce(s.domain, 'Unknown'), definition: s.definition},
            target: {name: t.name, domain: coalesce(t.domain, 'Unknown'), definition: t.definition},
            connection_type: r.connection_type,
            insight: r.insight,
            explanation: r.explanation,
            confidence: r.confidence
        } as bridge
        ORDER BY r.confidence DESC
        LIMIT $limit
        """
        
        try:
            results = self.client.run_query(query, {
                "domain1": domain1,
                "domain2": domain2,
                "limit": limit
            })
            
            bridges = [r["bridge"] for r in results]
            
            # Also find concepts that appear in multiple domains
            multi_domain_query = """
            MATCH (c:Concept)<-[:DEFINES]-(d:Document)
            WITH c, collect(DISTINCT d.domain) as domains
            WHERE size(domains) > 1
            RETURN {
                concept: c.name,
                definition: c.definition,
                domains: domains
            } as multi
            LIMIT $limit
            """
            
            multi_results = self.client.run_query(multi_domain_query, {"limit": limit})
            multi_domain = [r["multi"] for r in multi_results]
            
            return {
                "cross_domain_insights": bridges,
                "multi_domain_concepts": multi_domain,
                "total_bridges": len(bridges),
                "domains_analyzed": [domain1, domain2] if domain1 or domain2 else "all"
            }
            
        except Exception as e:
            logger.error(f"Error finding cross-domain bridges: {e}")
            return {"error": str(e), "cross_domain_insights": [], "multi_domain_concepts": []}
    
    def serendipity_search(
        self, 
        query_text: str,
        exploration_depth: int = 3,
        num_seeds: int = 3,
        limit: int = 10
    ) -> Dict[str, Any]:
        """
        Discover unexpected connections using semantic + graph traversal.
        Combines vector search with graph exploration for serendipitous insights.
        
        Args:
            query_text: Text to find semantic matches for
            exploration_depth: How far to explore from semantic matches
            num_seeds: Number of semantic matches to use as seeds
            limit: Maximum results per category
            
        Returns:
            Dict with discovered concepts, unexpected connections, and insights
        """
        try:
            # Step 1: Get embedding for query
            query_embedding = embed_text(query_text)
            
            # Step 2: Find semantically similar concepts (seed nodes)
            vector_query = """
            CALL db.index.vector.queryNodes('concept_embeddings', $num_seeds, $embedding)
            YIELD node, score
            RETURN node.name as name, node.definition as definition, 
                   node.domain as domain, score
            ORDER BY score DESC
            """
            
            seeds = self.client.run_query(vector_query, {
                "embedding": query_embedding,
                "num_seeds": num_seeds
            })
            
            if not seeds:
                # Fallback to chunk search
                chunk_query = """
                CALL db.index.vector.queryNodes('chunk_embeddings', $num_seeds, $embedding)
                YIELD node, score
                MATCH (d:Document)-[:CONTAINS]->(node)
                OPTIONAL MATCH (d)-[:DEFINES]->(c:Concept)
                RETURN coalesce(c.name, d.title) as name, 
                       coalesce(c.definition, left(node.text, 200)) as definition,
                       d.domain as domain, score
                ORDER BY score DESC
                """
                seeds = self.client.run_query(chunk_query, {
                    "embedding": query_embedding,
                    "num_seeds": num_seeds
                })
            
            seed_names = [s["name"] for s in seeds if s.get("name")]
            
            # Step 3: Explore graph from seeds to find unexpected connections
            explore_query = """
            UNWIND $seeds as seed_name
            MATCH (seed:Concept {name: seed_name})
            
            // Find paths through the graph
            MATCH path = (seed)-[*1..{depth}]-(discovered)
            WHERE discovered:Concept 
              AND discovered.name <> seed_name
              AND NOT discovered.name IN $seeds
            
            // Calculate "surprise" - concepts from different domains or distant connections
            WITH discovered, 
                 length(path) as distance,
                 seed.domain as seed_domain,
                 discovered.domain as disc_domain
            
            RETURN DISTINCT {
                name: discovered.name,
                definition: discovered.definition,
                domain: disc_domain,
                distance: distance,
                is_cross_domain: seed_domain <> disc_domain
            } as discovery
            ORDER BY discovery.is_cross_domain DESC, discovery.distance DESC
            LIMIT $limit
            """.replace("{depth}", str(exploration_depth))
            
            discoveries = self.client.run_query(explore_query, {
                "seeds": seed_names,
                "limit": limit
            })
            
            discovered = [d["discovery"] for d in discoveries]
            
            # Step 4: Find any unexpected person connections
            people_query = """
            UNWIND $seeds as seed_name
            MATCH (seed:Concept {name: seed_name})
            MATCH path = (seed)-[*1..3]-(p:Person)
            RETURN DISTINCT {
                name: p.name,
                role: p.role,
                contribution: p.contribution,
                connected_via: seed_name
            } as person
            LIMIT $limit
            """
            
            people = self.client.run_query(people_query, {
                "seeds": seed_names,
                "limit": limit
            })
            
            related_people = [p["person"] for p in people]
            
            return {
                "query": query_text,
                "semantic_seeds": seeds,
                "discovered_concepts": discovered,
                "related_people": related_people,
                "exploration_summary": {
                    "seeds_used": len(seed_names),
                    "concepts_discovered": len(discovered),
                    "people_connected": len(related_people),
                    "cross_domain_discoveries": sum(1 for d in discovered if d.get("is_cross_domain"))
                }
            }
            
        except Exception as e:
            logger.error(f"Error in serendipity search: {e}")
            return {"error": str(e), "query": query_text}
    
    def semantic_search(
        self,
        query_text: str,
        search_type: str = "concepts",
        limit: int = 10
    ) -> Dict[str, Any]:
        """
        Perform semantic similarity search on the knowledge graph.
        
        Args:
            query_text: Text to search for
            search_type: 'concepts', 'chunks', or 'all'
            limit: Maximum number of results
            
        Returns:
            Dict with semantically similar nodes
        """
        try:
            query_embedding = embed_text(query_text)
            results = {"concepts": [], "chunks": []}
            
            if search_type in ["concepts", "all"]:
                concept_query = """
                CALL db.index.vector.queryNodes('concept_embeddings', $limit, $embedding)
                YIELD node, score
                OPTIONAL MATCH (node)<-[:DEFINES]-(d:Document)
                RETURN {
                    name: node.name,
                    definition: node.definition,
                    domain: node.domain,
                    score: score,
                    source_document: d.title,
                    source_path: d.path
                } as result
                """
                concept_results = self.client.run_query(concept_query, {
                    "embedding": query_embedding,
                    "limit": limit
                })
                results["concepts"] = [r["result"] for r in concept_results]
            
            if search_type in ["chunks", "all"]:
                chunk_query = """
                CALL db.index.vector.queryNodes('chunk_embeddings', $limit, $embedding)
                YIELD node, score
                MATCH (d:Document)-[:CONTAINS]->(node)
                RETURN {
                    text: left(node.text, 500),
                    document: d.title,
                    domain: d.domain,
                    source_path: d.path,
                    score: score
                } as result
                """
                chunk_results = self.client.run_query(chunk_query, {
                    "embedding": query_embedding,
                    "limit": limit
                })
                results["chunks"] = [r["result"] for r in chunk_results]
            
            return {
                "query": query_text,
                "results": results,
                "total": len(results["concepts"]) + len(results["chunks"])
            }
            
        except Exception as e:
            logger.error(f"Error in semantic search: {e}")
            return {"error": str(e), "query": query_text}
    
    def get_graph_statistics(self) -> Dict[str, Any]:
        """Get comprehensive statistics about the knowledge graph."""
        stats = self.client.get_statistics()
        
        # Get relationship counts
        rel_query = """
        MATCH ()-[r]->()
        RETURN type(r) as rel_type, count(r) as count
        ORDER BY count DESC
        """
        rel_results = self.client.run_query(rel_query)
        relationships = {r["rel_type"]: r["count"] for r in rel_results}
        
        # Get domain distribution
        domain_query = """
        MATCH (d:Document)
        RETURN d.domain as domain, count(d) as count
        """
        domain_results = self.client.run_query(domain_query)
        domains = {r["domain"]: r["count"] for r in domain_results if r["domain"]}
        
        return {
            "nodes": stats,
            "relationships": relationships,
            "domains": domains,
            "total_relationships": sum(relationships.values())
        }


# Convenience function for quick access
def get_query_tools(config_path: str = "./config.yaml") -> GraphQueryTools:
    """Get a GraphQueryTools instance."""
    return GraphQueryTools(config_path)
