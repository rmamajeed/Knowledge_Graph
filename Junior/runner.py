"""
Junior Assistant - Runner Configuration

This module provides the Runner with session and memory services
for programmatic usage outside of `adk web`.

For adk web usage, run:
    adk web --session_service_uri="sqlite:///data/sessions.db" Junior/
"""
import os
from google.adk.runners import Runner
from google.adk.sessions import DatabaseSessionService, InMemorySessionService
from google.adk.memory import InMemoryMemoryService

from .agent import root_agent

# Configuration
APP_NAME = "JuniorAssistant"
DATA_DIR = os.path.join(os.path.dirname(__file__), '..', 'data')
DB_PATH = os.path.join(DATA_DIR, 'sessions.db')

# Ensure data directory exists
os.makedirs(DATA_DIR, exist_ok=True)

def create_runner(use_persistent_sessions: bool = True) -> Runner:
    """
    Create a Runner with configured session and memory services.
    
    Args:
        use_persistent_sessions: If True, use SQLite for session persistence
                                 If False, use in-memory (for testing)
    
    Returns:
        Configured Runner instance
    """
    # Choose session service
    if use_persistent_sessions:
        db_url = f"sqlite:///{DB_PATH}"
        session_service = DatabaseSessionService(db_url=db_url)
    else:
        session_service = InMemorySessionService()
    
    # Memory service (InMemory for dev, VertexAI for production)
    memory_service = InMemoryMemoryService()
    
    # Create and return runner
    return Runner(
        agent=root_agent,
        app_name=APP_NAME,
        session_service=session_service,
        memory_service=memory_service,
    )

# Default runner instance
runner = create_runner(use_persistent_sessions=True)
