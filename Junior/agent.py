"""
Junior Assistant - Root Orchestrator Agent (ADK 1.2.1+)

This module defines the main orchestrator agent that routes queries 
to Insight_agent (knowledge graph) or Pdf_agent (document RAG).

Features:
    - MCP-ready async architecture
    - Long-term memory via load_memory tool
    - Auto-save to memory after each turn
    - Session state for user profile tracking
"""
import os
import asyncio
from contextlib import AsyncExitStack
from google.adk.agents import LlmAgent
from google.adk.tools import load_memory
from dotenv import load_dotenv
import logging

# Import model provider
from utils.model_provider import get_model

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Import sub-agents
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from Pdf_agent.agent import create_Pdf_agent
from Insight_agent.agent import create_Insight_agent

# Load environment variables
load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), '..', '.env'))

# ============================================
# Memory Auto-Save Callback
# ============================================

async def auto_save_to_memory(callback_context):
    """
    Automatically save session to memory after each agent turn.
    This enables long-term memory across sessions.
    """
    try:
        ctx = callback_context._invocation_context
        if ctx.memory_service and ctx.session:
            await ctx.memory_service.add_session_to_memory(ctx.session)
            logger.debug("Session saved to memory")
    except Exception as e:
        logger.warning(f"Memory auto-save skipped: {e}")

# ============================================
# MCP Tools Initialization (Future)
# ============================================

# MCP resources placeholder for future integration
_mcp_exit_stack: AsyncExitStack = None
_mcp_tools: list = []

async def initialize_mcp_tools() -> list:
    """
    Initialize MCP tools (placeholder for future Sprint 4).
    
    Example usage when implementing MCP:
        from google.adk.tools.mcp_tool import MCPToolset, SseServerParams
        tools, exit_stack = await MCPToolset.from_server(
            connection_params=SseServerParams(url="http://localhost:8080/sse")
        )
    """
    global _mcp_exit_stack, _mcp_tools
    _mcp_exit_stack = AsyncExitStack()
    await _mcp_exit_stack.__aenter__()
    # Future: Add MCP tool initialization here
    return _mcp_tools

# ============================================
# Agent Factory
# ============================================

JUNIOR_INSTRUCTION = '''
I am Junior, an advanced knowledge management assistant.

**MEMORY CAPABILITY:**
- Use load_memory tool to check for past interactions with this user
- If returning user, acknowledge their previous interests and context

**AGENT CAPABILITIES:**

1. **Insight_agent** (Knowledge Graph - USE THIS FIRST):
   • Explore concepts: 'tell me about X', 'what is the Dirac equation'
   • Find connections: 'how is X related to Y'
   • Cross-domain insights: 'what bridges physics and psychology'
   • Semantic search: 'find concepts about wave functions'
   • Discover ideas: 'surprise me with connections about X'
   • Knowledge graph stats: 'what's in the knowledge graph'

2. **Pdf_agent** (Document RAG - for PDF/document operations):
   • Document management: 'index documents', 'what files are indexed'
   • Raw document search: 'search the PDF for exact text'

**ROUTING RULES:**
- Concept/topic/idea questions → Insight_agent
- Document/file/indexing questions → Pdf_agent
- Default: prefer Insight_agent
'''

def create_junior_agent(mcp_tools: list = None) -> LlmAgent:
    """
    Factory function to create the Junior orchestrator agent.
    
    Args:
        mcp_tools: Optional list of MCP tools for future integration
        
    Returns:
        LlmAgent: The configured Junior agent
    """
    # Get model from config
    model = get_model(agent_name="Junior_agent")
    
    # Create sub-agents
    pdf_agent = create_Pdf_agent()
    logger.info("PDF Agent initialized")
    
    insight_agent = create_Insight_agent()
    logger.info("Insight Agent initialized")
    
    # Combine tools: memory + any MCP tools
    all_tools = [load_memory]
    if mcp_tools:
        all_tools.extend(mcp_tools)
    
    # Create the orchestrator
    junior_agent = LlmAgent(
        name="junior_agent",
        model=model,
        description="Orchestrates between Insight and PDF agents for knowledge management.",
        instruction=JUNIOR_INSTRUCTION,
        sub_agents=[pdf_agent, insight_agent],
        tools=all_tools,
        after_agent_callback=auto_save_to_memory,
    )
    
    logger.info(f"Junior Agent created with {len(junior_agent.sub_agents)} sub-agents")
    return junior_agent

# ============================================
# Module-Level Agent Initialization
# ============================================

def _init_agent() -> LlmAgent:
    """
    Initialize agent, handling async context detection.
    ADK web server runs in async context, so we adapt accordingly.
    """
    try:
        # Check if we're in async context (e.g., ADK web server)
        asyncio.get_running_loop()
        logger.info("Creating Junior agent in async context")
        # In async context, create without MCP tools for now
        return create_junior_agent()
    except RuntimeError:
        # No event loop - can use asyncio.run for full async init
        logger.info("Creating Junior agent in sync context")
        async def _async_init():
            mcp_tools = await initialize_mcp_tools()
            return create_junior_agent(mcp_tools)
        return asyncio.run(_async_init())

# Module-level export for ADK web
root_agent = _init_agent()