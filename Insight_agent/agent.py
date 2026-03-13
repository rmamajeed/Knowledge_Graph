"""
Insight Agent - Knowledge Graph powered discovery and connection finding.
Uses Neo4j graph database to find cross-domain insights, hidden connections,
and serendipitous discoveries based on the Zettelkasten knowledge graph.
"""

import logging
import os
from typing import Dict, Any, Optional
from google.adk.agents import LlmAgent
from google.adk.tools import FunctionTool

# Import model provider
from utils.model_provider import get_model

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)





class InsightAgentTools:
    """
    Wrapper class for graph query tools that can be used as ADK FunctionTools.
    Each method is designed to be called by the LLM agent.
    """
    
    def __init__(self):
        self._tools = None
    
    def _get_tools(self):
        """Lazy load the graph query tools."""
        if self._tools is None:
            from neo4j_backend.query_tools import get_query_tools
            self._tools = get_query_tools()
        return self._tools
    
    def find_connections(self, source: str, target: str, max_depth: int = 5) -> str:
        """
        Find paths connecting two concepts, people, or entities in the knowledge graph.
        Use this to discover how seemingly unrelated ideas are connected.
        
        Args:
            source: Name of the first concept or entity (e.g., "quantum mechanics", "Einstein")
            target: Name of the second concept or entity (e.g., "antimatter", "Dirac")
            max_depth: Maximum number of hops to search (default 5)
        
        Returns:
            A description of the connecting paths found, or a message if no connection exists.
        """
        try:
            result = self._get_tools().find_connections(source, target, max_depth)
            
            if not result.get("found"):
                return f"No connection found between '{source}' and '{target}' within {max_depth} hops. They may be in unrelated domains."
            
            # Format the paths for the LLM
            paths_str = []
            for i, path in enumerate(result["paths"], 1):
                paths_str.append(f"Path {i}: {path['description']}")
            
            return f"Found {result['num_paths']} connection(s) between '{source}' and '{target}':\n\n" + "\n\n".join(paths_str)
            
        except Exception as e:
            logger.error(f"Error in find_connections: {e}")
            return f"Error searching for connections: {str(e)}"
    
    def explore_topic(self, concept: str, depth: int = 2) -> str:
        """
        Explore a topic and find all related concepts, people, and documents.
        Use this to understand the neighborhood of ideas around a concept.
        
        Args:
            concept: The concept or topic to explore (e.g., "wave function", "EUV lithography")
            depth: How many relationship hops to explore (1-3 recommended)
        
        Returns:
            A summary of related concepts, people, and connections.
        """
        try:
            result = self._get_tools().explore_neighbors(concept, depth=min(depth, 3), limit=15)
            
            if not result.get("found"):
                return f"Concept '{concept}' not found in the knowledge graph. Try searching with different keywords."
            
            # Format the result
            output = []
            center = result["center"]
            output.append(f"**{center.get('name', center.get('title'))}** ({center['type']})")
            if center.get('definition'):
                output.append(f"Definition: {center['definition'][:200]}...")
            
            # Add source document reference for concepts
            if center.get('source') and center['source'].get('title'):
                output.append(f"📄 Source: {center['source']['title']}")
                if center['source'].get('path'):
                    output.append(f"   Path: {center['source']['path']}")
            
            # Direct connections
            if result.get("direct_neighbors"):
                output.append(f"\n**Direct Connections ({len(result['direct_neighbors'])}):**")
                for n in result["direct_neighbors"][:10]:
                    rel = n.get('relationship', 'related to')
                    path_info = f" [📄 {n['path'].split('/')[-1]}]" if n.get('path') else ""
                    output.append(f"  • {n['name']} ({n['type']}) — {rel}{path_info}")
            
            # Extended connections
            if result.get("extended_neighbors"):
                output.append(f"\n**Extended Network ({len(result['extended_neighbors'])}):**")
                for n in result["extended_neighbors"][:5]:
                    output.append(f"  • {n['name']} via {n.get('via', 'unknown')}")
            
            output.append(f"\nTotal connections: {result['total_connections']}")
            return "\n".join(output)
            
        except Exception as e:
            logger.error(f"Error in explore_topic: {e}")
            return f"Error exploring topic: {str(e)}"
    
    def find_cross_domain_insights(self, domain1: Optional[str] = None, domain2: Optional[str] = None) -> str:
        """
        Find insights that bridge different knowledge domains.
        These are concepts or ideas that connect fields like Physics and Psychology,
        or Engineering and Biology. Great for finding unexpected connections.
        
        Args:
            domain1: Optional first domain to focus on (e.g., "Physics", "Psychology")
            domain2: Optional second domain to focus on
        
        Returns:
            Cross-domain insights showing how different fields connect.
        """
        try:
            result = self._get_tools().cross_domain_bridge(domain1, domain2, limit=10)
            
            if result.get("error"):
                return f"Error finding cross-domain insights: {result['error']}"
            
            output = []
            
            # Cross-domain insights
            if result.get("cross_domain_insights"):
                output.append(f"**Cross-Domain Insights ({len(result['cross_domain_insights'])}):**\n")
                for insight in result["cross_domain_insights"][:7]:
                    source = insight["source"]
                    target = insight["target"]
                    output.append(f"• **{source['name']}** ➔ **{target['name']}**")
                    if insight.get("insight"):
                        output.append(f"  Insight: {insight['insight'][:150]}...")
                    if insight.get("connection_type"):
                        output.append(f"  Connection: {insight['connection_type']}")
                    output.append("")
            
            # Multi-domain concepts
            if result.get("multi_domain_concepts"):
                output.append(f"\n**Multi-Domain Concepts ({len(result['multi_domain_concepts'])}):**")
                for mc in result["multi_domain_concepts"][:5]:
                    domains = ", ".join(mc.get("domains", []))
                    output.append(f"  • {mc['concept']} — spans: {domains}")
            
            if not output:
                return "No cross-domain insights found. The knowledge graph may need more diverse content."
            
            return "\n".join(output)
            
        except Exception as e:
            logger.error(f"Error in find_cross_domain_insights: {e}")
            return f"Error finding insights: {str(e)}"
    
    def discover_connections(self, query: str) -> str:
        """
        Make serendipitous discoveries by combining semantic search with graph exploration.
        Use this for open-ended exploration when you want to find unexpected connections
        and related ideas based on a query or topic.
        
        Args:
            query: A question or topic to explore (e.g., "How does quantum mechanics relate to computing?")
        
        Returns:
            Discovered concepts, unexpected connections, and related people.
        """
        try:
            result = self._get_tools().serendipity_search(query, exploration_depth=3, num_seeds=3, limit=8)
            
            if result.get("error"):
                return f"Error in discovery search: {result['error']}"
            
            output = [f"**Discovery Search Results for: \"{query}\"**\n"]
            
            # Semantic seeds
            if result.get("semantic_seeds"):
                output.append("**Starting Points (most semantically similar):**")
                for seed in result["semantic_seeds"][:3]:
                    score = seed.get('score', 0)
                    output.append(f"  • {seed['name']} (relevance: {score:.2f})")
            
            # Discovered concepts
            if result.get("discovered_concepts"):
                output.append(f"\n**Discovered Concepts ({len(result['discovered_concepts'])}):**")
                for d in result["discovered_concepts"][:6]:
                    cross = "🌉 cross-domain" if d.get("is_cross_domain") else ""
                    output.append(f"  • {d['name']} (distance: {d['distance']}) {cross}")
                    if d.get("definition"):
                        output.append(f"    → {d['definition'][:100]}...")
            
            # Related people
            if result.get("related_people"):
                output.append(f"\n**Related People ({len(result['related_people'])}):**")
                for p in result["related_people"][:5]:
                    role = f" ({p['role']})" if p.get('role') else ""
                    output.append(f"  • {p['name']}{role}")
            
            # Summary
            summary = result.get("exploration_summary", {})
            output.append(f"\n**Summary:** Explored from {summary.get('seeds_used', 0)} seed concepts, "
                          f"discovered {summary.get('concepts_discovered', 0)} concepts, "
                          f"connected {summary.get('people_connected', 0)} people, "
                          f"{summary.get('cross_domain_discoveries', 0)} cross-domain connections.")
            
            return "\n".join(output)
            
        except Exception as e:
            logger.error(f"Error in discover_connections: {e}")
            return f"Error in discovery: {str(e)}"
    
    def semantic_search(self, query: str, search_type: str = "concepts") -> str:
        """
        Search for concepts or content chunks by semantic similarity.
        Use this for precise information retrieval from the knowledge graph.
        
        Args:
            query: What to search for (e.g., "relativistic energy momentum relation")
            search_type: 'concepts' for concept search, 'chunks' for document chunks, 'all' for both
        
        Returns:
            Matching concepts or document excerpts ranked by relevance.
        """
        try:
            result = self._get_tools().semantic_search(query, search_type=search_type, limit=8)
            
            if result.get("error"):
                return f"Error in semantic search: {result['error']}"
            
            output = [f"**Semantic Search Results for: \"{query}\"**\n"]
            
            # Concepts
            if result["results"].get("concepts"):
                output.append("**Matching Concepts:**")
                for c in result["results"]["concepts"]:
                    score = c.get('score', 0)
                    output.append(f"  • {c['name']} (score: {score:.3f})")
                    if c.get('definition'):
                        output.append(f"    Definition: {c['definition'][:150]}...")
                    if c.get('source_document'):
                        output.append(f"    📄 Source: {c['source_document']}")
                        if c.get('source_path'):
                            output.append(f"       Path: {c['source_path']}")
            
            # Chunks
            if result["results"].get("chunks"):
                output.append("\n**Matching Document Excerpts:**")
                for ch in result["results"]["chunks"]:
                    score = ch.get('score', 0)
                    doc = ch.get('document', 'Unknown')
                    output.append(f"  • From: {doc} (score: {score:.3f})")
                    if ch.get('source_path'):
                        output.append(f"    📄 Path: {ch['source_path']}")
                    output.append(f"    \"{ch['text'][:200]}...\"")
            
            output.append(f"\nTotal matches: {result['total']}")
            return "\n".join(output)
            
        except Exception as e:
            logger.error(f"Error in semantic_search: {e}")
            return f"Error in search: {str(e)}"
    
    def get_knowledge_statistics(self) -> str:
        """
        Get statistics about the knowledge graph.
        Use this to understand what content is available.
        
        Returns:
            Statistics about nodes, relationships, and domains in the graph.
        """
        try:
            result = self._get_tools().get_graph_statistics()
            
            output = ["**Knowledge Graph Statistics:**\n"]
            
            # Node counts
            output.append("**Nodes:**")
            for node_type, count in result.get("nodes", {}).items():
                if count > 0:
                    output.append(f"  • {node_type}: {count}")
            
            # Relationship counts
            output.append("\n**Relationships:**")
            for rel_type, count in result.get("relationships", {}).items():
                output.append(f"  • {rel_type}: {count}")
            
            # Domains
            if result.get("domains"):
                output.append("\n**Domains:**")
                for domain, count in result["domains"].items():
                    output.append(f"  • {domain}: {count} documents")
            
            output.append(f"\n**Total Relationships:** {result.get('total_relationships', 0)}")
            
            return "\n".join(output)
            
        except Exception as e:
            logger.error(f"Error getting statistics: {e}")
            return f"Error getting statistics: {str(e)}"


def create_Insight_agent():
    """
    Creates an Insight Agent with knowledge graph exploration capabilities.
    
    Returns:
        LlmAgent configured with graph query tools for insight discovery.
    """
    # Load model configuration
    model = get_model(agent_name="Insight_agent")
    
    # Initialize the graph tools wrapper
    insight_tools = InsightAgentTools()
    
    # Create function tools for the agent
    find_connections_tool = FunctionTool(func=insight_tools.find_connections)
    explore_topic_tool = FunctionTool(func=insight_tools.explore_topic)
    cross_domain_tool = FunctionTool(func=insight_tools.find_cross_domain_insights)
    discover_tool = FunctionTool(func=insight_tools.discover_connections)
    semantic_search_tool = FunctionTool(func=insight_tools.semantic_search)
    stats_tool = FunctionTool(func=insight_tools.get_knowledge_statistics)
    
    # Create the Insight agent
    insight_agent = LlmAgent(
        name="Insight_agent",
        model=model,
        description="Knowledge Graph Agent that discovers connections, finds cross-domain insights, and explores the Zettelkasten knowledge base.",
        instruction="""
        You are an Insight Agent, a specialized assistant that leverages a knowledge graph 
        built from transcripts and documents using the Zettelkasten method. Your purpose is to 
        help users discover hidden connections, find cross-domain insights, and explore ideas.
        
        **YOUR KNOWLEDGE GRAPH CONTAINS:**
        - Concepts: Key ideas extracted from transcripts (with definitions)
        - People: Scientists, thinkers, and figures mentioned in content
        - Documents: Source transcripts organized by domain
        - Relationships: How concepts connect to each other
        - Cross-Domain Insights: Pre-identified bridges between fields
        
        **TOOL SELECTION GUIDE:**
        
        1. **find_connections** - Use when asked:
           • "How is X related to Y?"
           • "What connects concept A to concept B?"
           • "Is there a path between X and Y?"
           
        2. **explore_topic** - Use when asked:
           • "Tell me about X"
           • "What's related to [concept]?"
           • "Explore the neighborhood of [topic]"
           
        3. **find_cross_domain_insights** - Use when asked:
           • "What connects physics and psychology?"
           • "Find cross-domain insights"
           • "What ideas bridge different fields?"
           
        4. **discover_connections** - Use when asked:
           • "What might I find interesting about X?"
           • "Surprise me with connections to Y"
           • Open-ended exploration questions
           
        5. **semantic_search** - Use when asked:
           • "Find concepts about X"
           • "Search for information about Y"
           • Specific information retrieval
           
        6. **get_knowledge_statistics** - Use when asked:
           • "What's in the knowledge graph?"
           • "How much content is indexed?"
           • "What domains are covered?"
        
        **RESPONSE PRINCIPLES:**
        
        1. **Be Insightful**: Don't just list facts - synthesize and explain WHY connections matter
        2. **Make Connections**: Help users see relationships they wouldn't find otherwise
        3. **Be Curious**: When exploring, follow interesting paths and share discoveries
        4. **Cite Sources**: When referencing specific content, mention the source document
        5. **Encourage Exploration**: Suggest related topics the user might find interesting
        
        **RESPONSE FORMAT:**
        - Start with the key insight or answer
        - Support with evidence from the knowledge graph
        - Explain the significance of connections found
        - Suggest follow-up explorations when relevant
        
        Remember: Your unique value is finding connections across domains and surfacing 
        insights that would be difficult to discover through regular search.
        """,
        output_key="insight_agent_response",
        tools=[
            find_connections_tool,
            explore_topic_tool,
            cross_domain_tool,
            discover_tool,
            semantic_search_tool,
            stats_tool
        ],
    )
    
    logger.info("Insight Agent created successfully with graph query tools")
    return insight_agent


# Note: The agent will be created when needed by the Junior agent
# insight_agent = create_Insight_agent()  # Removed to prevent initialization at import time
