import os
import asyncio
from contextlib import AsyncExitStack
from google.adk.agents import Agent
from google.adk.agents import SequentialAgent
#from google.adk.models.lite_llm import LiteLlm
from dotenv import load_dotenv
import logging
import yaml

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Import the PDF agent properly
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from Pdf_agent.agent import create_Pdf_agent

# Load environment variables (for GOOGLE_API_KEY)
load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), '..', '.env'))

def load_llm_config():
    """Load LLM configuration from config.yaml"""
    config_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'config.yaml')
    try:
        with open(config_path, 'r') as file:
            config = yaml.safe_load(file)
            llm_config = config.get('llm_config', {})
            # Get Junior agent specific model or fall back to default
            model = llm_config.get('junior_agent_model', llm_config.get('default_model', 'gemini-2.0-flash'))
            logger.info(f"Junior Agent using model: {model}")
            return model, llm_config
    except Exception as e:
        logger.warning(f"Could not load LLM config: {e}. Using default model.")
        return 'gemini-2.0-flash', {}

async def create_Junior_agent_async():
    """
    Asynchronously creates the Junior Assistant agent that manages subagents.
    This async structure allows for future integration with MCP tools and other async operations.
    """
    
    # Initialize async exit stack for resource management
    # This will be useful when we add MCP tools or other async resources
    exit_stack = AsyncExitStack()
    await exit_stack.__aenter__()
    
    try:
        # Load model configuration
        model_name, llm_config = load_llm_config()
        
        # Instantiate PDF Agent for document queries
        # In future phases, this could be async-initialized
        pdf_agent = create_Pdf_agent()
        logger.info("PDF Agent initialized successfully")
        
        # Future: Initialize MCP tools here (Phase 3/4)
        # mcp_tools = await initialize_mcp_tools()
        
        # Create the Orchestrator agent with configurable model
        junior_agent = Agent(
            name="Junior_agent",
            description="Orchestrates between multiple agents based on user queries with async capabilities.",
            model=model_name,  # Now configurable from config.yaml
            instruction=(
                "I am Junior, an advanced assistant designed to route user queries to the appropriate agent.\n\n"
                "Current capabilities:\n"
                "- Pdf_agent: Specializes in PDF and document-related queries using RAG\n"
                "  • Search documents for specific information\n"
                "  • Index new documents from the Documents folder\n"
                "  • Provide statistics about indexed documents\n"
                "  • Answer questions based on document content\n\n"
                "Routing logic:\n"
                "- For questions about documents, PDFs, or searching through indexed content → Use Pdf_agent\n"
                "- For other questions → Answer directly using my general knowledge\n\n"
                "Future capabilities (Phase 3/4):\n"
                "- MCP tools for enhanced context management\n"
                "- Async operations for improved performance\n"
                "- Multi-modal document processing\n\n"
                "I will engage professionally, providing context-aware responses and routing queries efficiently."
            ),
            sub_agents=[pdf_agent],
            # Future: tools parameter will include MCP tools
            # tools=mcp_tools
        )
        
        logger.info(f"Junior Agent created successfully with {len(junior_agent.sub_agents)} sub-agents")
        
        # Return both agent and exit_stack for proper resource management
        # The exit_stack will be useful when we add MCP connections
        return junior_agent, exit_stack
        
    except Exception as e:
        logger.error(f"Error creating Junior Agent: {e}")
        await exit_stack.__aexit__(None, None, None)
        raise

def create_Junior_agent():
    """
    Synchronous wrapper for the async agent creation.
    This handles both cases: when called from sync context and from async context.
    """
    try:
        # Check if there's already a running event loop
        loop = asyncio.get_running_loop()
        # If we're here, we're in an async context (like ADK web server)
        # For ADK compatibility, we'll create the agent synchronously for now
        logger.info("Creating Junior agent in async context (ADK web server)")
        
        # Load model configuration
        model_name, llm_config = load_llm_config()
        
        pdf_agent = create_Pdf_agent()
        
        junior_agent = Agent(
            name="Junior_agent",
            description="Orchestrates between multiple agents based on user queries with async capabilities.",
            model=model_name,  # Now configurable from config.yaml
            instruction=(
                "I am Junior, an advanced assistant designed to route user queries to the appropriate agent.\n\n"
                "Current capabilities:\n"
                "- Pdf_agent: Specializes in PDF and document-related queries using RAG\n"
                "  • Search documents for specific information\n"
                "  • Index new documents from the Documents folder\n"
                "  • Provide statistics about indexed documents\n"
                "  • Answer questions based on document content\n\n"
                "Routing logic:\n"
                "- For questions about documents, PDFs, or searching through indexed content → Use Pdf_agent\n"
                "- For other questions → Answer directly using my general knowledge\n\n"
                "Future capabilities (Phase 3/4):\n"
                "- MCP tools for enhanced context management\n"
                "- Async operations for improved performance\n"
                "- Multi-modal document processing\n\n"
                "I will engage professionally, providing context-aware responses and routing queries efficiently."
            ),
            sub_agents=[pdf_agent]
        )
        
        return junior_agent
        
    except RuntimeError:
        # No event loop is running, we can use asyncio.run()
        logger.info("Creating Junior agent in sync context")
        agent, exit_stack = asyncio.run(create_Junior_agent_async())
        return agent

# Create the root agent at module level for ADK
# This now handles both sync and async contexts
root_agent = create_Junior_agent()

# Store the agent reference for potential async operations
# This will be useful when implementing MCP tools
_junior_agent_instance = root_agent

async def get_junior_agent_async():
    """
    Async helper to get the Junior agent instance.
    Useful for future async operations with MCP tools.
    """
    global _junior_agent_instance
    if _junior_agent_instance is None:
        agent, _ = await create_Junior_agent_async()
        _junior_agent_instance = agent
    return _junior_agent_instance

# Future MCP tool initialization (Phase 3/4)
"""
async def initialize_mcp_tools():
    '''Initialize MCP tools for enhanced context management.'''
    # This will be implemented in Phase 3/4
    # Example structure:
    # mcp_client = await MCPClient.create()
    # tools = await mcp_client.get_tools()
    # return tools
    pass
"""