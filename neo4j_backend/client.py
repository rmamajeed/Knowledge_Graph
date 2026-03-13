"""
Neo4j Client - Connection manager for unified vector + graph database.
Handles connection pooling, vector index creation, and schema setup.
"""

import os
import logging
from typing import Optional, Dict, Any, List
from neo4j import GraphDatabase, Driver
import yaml

logger = logging.getLogger(__name__)


class Neo4jClient:
    """
    Neo4j connection manager with vector index support.
    Uses Neo4j 5.11+ native vector search.
    """
    
    def __init__(self, config_path: str = "./config.yaml"):
        self.config = self._load_config(config_path)
        self.driver: Optional[Driver] = None
        self._connect()
    
    def _load_config(self, config_path: str) -> Dict[str, Any]:
        """Load Neo4j configuration from config.yaml"""
        default_config = {
            "uri": "bolt://localhost:7687",
            "username": "neo4j",
            "password": os.getenv("NEO4J_PASSWORD", "password"),
            "database": "neo4j"
        }
        
        try:
            with open(config_path, 'r') as f:
                config = yaml.safe_load(f)
                neo4j_config = config.get("neo4j_config", {})
                # Merge with defaults
                for key, value in neo4j_config.items():
                    if isinstance(value, str) and value.startswith("${") and value.endswith("}"):
                        env_var = value[2:-1]
                        default_config[key] = os.getenv(env_var, default_config.get(key, ""))
                    else:
                        default_config[key] = value
        except FileNotFoundError:
            logger.warning(f"Config file not found at {config_path}, using defaults")
        
        return default_config
    
    def _connect(self):
        """Establish connection to Neo4j database"""
        try:
            self.driver = GraphDatabase.driver(
                self.config["uri"],
                auth=(self.config["username"], self.config["password"])
            )
            # Verify connection
            self.driver.verify_connectivity()
            logger.info("✅ Neo4j connection established")
        except Exception as e:
            logger.error(f"❌ Failed to connect to Neo4j: {e}")
            raise
    
    def close(self):
        """Close the database connection"""
        if self.driver:
            self.driver.close()
            logger.info("Neo4j connection closed")
    
    def verify_connection(self) -> bool:
        """Verify that Neo4j is connected and responsive"""
        try:
            with self.driver.session(database=self.config["database"]) as session:
                result = session.run("RETURN 1 as test")
                return result.single()["test"] == 1
        except Exception as e:
            logger.error(f"Connection verification failed: {e}")
            return False
    
    def create_vector_index(self, 
                           index_name: str = "chunk_embeddings",
                           label: str = "Chunk",
                           property_name: str = "embedding",
                           dimensions: int = 768,
                           similarity_function: str = "cosine") -> bool:
        """
        Create a vector index for semantic search.
        Uses Neo4j 5.11+ native vector index.
        """
        query = f"""
        CREATE VECTOR INDEX {index_name} IF NOT EXISTS
        FOR (n:{label}) ON n.{property_name}
        OPTIONS {{
            indexConfig: {{
                `vector.dimensions`: {dimensions},
                `vector.similarity_function`: '{similarity_function}'
            }}
        }}
        """
        try:
            with self.driver.session(database=self.config["database"]) as session:
                session.run(query)
            logger.info(f"✅ Vector index '{index_name}' created/verified")
            return True
        except Exception as e:
            logger.error(f"Failed to create vector index: {e}")
            return False
    
    def create_fulltext_index(self,
                             index_name: str = "chunk_fulltext",
                             label: str = "Chunk",
                             properties: List[str] = None) -> bool:
        """Create a fulltext index for keyword search"""
        if properties is None:
            properties = ["text"]
        
        props_str = ", ".join([f"n.{p}" for p in properties])
        query = f"""
        CREATE FULLTEXT INDEX {index_name} IF NOT EXISTS
        FOR (n:{label}) ON EACH [{props_str}]
        """
        try:
            with self.driver.session(database=self.config["database"]) as session:
                session.run(query)
            logger.info(f"✅ Fulltext index '{index_name}' created/verified")
            return True
        except Exception as e:
            logger.error(f"Failed to create fulltext index: {e}")
            return False
    
    def setup_schema(self) -> bool:
        """
        Set up all indexes and constraints for the knowledge graph.
        Call this on first initialization.
        """
        success = True
        
        # Vector indexes for semantic search (384 dims for all-MiniLM-L6-v2)
        success &= self.create_vector_index("chunk_embeddings", "Chunk", "embedding", 384)
        success &= self.create_vector_index("concept_embeddings", "Concept", "embedding", 384)
        
        # Fulltext indexes for keyword search
        success &= self.create_fulltext_index("chunk_fulltext", "Chunk", ["text"])
        success &= self.create_fulltext_index("concept_fulltext", "Concept", ["name", "definition"])
        
        # Uniqueness constraints
        constraints = [
            ("Document", "path"),
            ("Concept", "name"),
            ("Person", "name"),
            ("Domain", "name"),
        ]
        
        for label, prop in constraints:
            try:
                with self.driver.session(database=self.config["database"]) as session:
                    session.run(f"""
                        CREATE CONSTRAINT {label.lower()}_{prop}_unique IF NOT EXISTS
                        FOR (n:{label}) REQUIRE n.{prop} IS UNIQUE
                    """)
                logger.info(f"✅ Constraint on {label}.{prop} created/verified")
            except Exception as e:
                logger.warning(f"Could not create constraint on {label}.{prop}: {e}")
        
        return success
    
    def run_query(self, query: str, parameters: Dict[str, Any] = None) -> List[Dict]:
        """Execute a Cypher query and return results as list of dicts"""
        with self.driver.session(database=self.config["database"]) as session:
            result = session.run(query, parameters or {})
            return [record.data() for record in result]
    
    def vector_search(self, 
                     query_embedding: List[float],
                     index_name: str = "chunk_embeddings",
                     k: int = 5) -> List[Dict]:
        """
        Perform vector similarity search.
        Returns top-k most similar nodes.
        """
        query = f"""
        CALL db.index.vector.queryNodes('{index_name}', {k}, $embedding)
        YIELD node, score
        RETURN node, score
        ORDER BY score DESC
        """
        return self.run_query(query, {"embedding": query_embedding})
    
    def get_statistics(self) -> Dict[str, int]:
        """Get counts of all node types in the database"""
        query = """
        CALL apoc.meta.stats() YIELD labels
        RETURN labels
        """
        try:
            result = self.run_query(query)
            return result[0]["labels"] if result else {}
        except:
            # Fallback if APOC not installed
            labels = ["Document", "Chunk", "Concept", "Person", "Domain", "Tag"]
            stats = {}
            for label in labels:
                result = self.run_query(f"MATCH (n:{label}) RETURN count(n) as count")
                stats[label] = result[0]["count"] if result else 0
            return stats


# Singleton instance for easy import
_client: Optional[Neo4jClient] = None

def get_client(config_path: str = "./config.yaml") -> Neo4jClient:
    """Get or create the Neo4j client singleton"""
    global _client
    if _client is None:
        _client = Neo4jClient(config_path)
    return _client
