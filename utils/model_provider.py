"""
Model Provider Helper
Provides flexible model selection between Gemini and OpenRouter (via LiteLLM)
"""

import os
import logging
import yaml

logger = logging.getLogger(__name__)


def load_llm_config(config_path: str = None) -> dict:
    """Load LLM configuration from config.yaml"""
    if config_path is None:
        config_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'config.yaml')
    
    try:
        with open(config_path, 'r') as f:
            config = yaml.safe_load(f)
            return config.get('llm_config', {})
    except Exception as e:
        logger.warning(f"Could not load LLM config: {e}")
        return {}


def get_model(agent_name: str = None, config_path: str = None):
    """
    Get the appropriate model based on configuration.
    
    Args:
        agent_name: Optional agent name for agent-specific model override
        config_path: Optional path to config file
    
    Returns:
        Either a string (for Gemini) or LiteLlm instance (for OpenRouter)
    """
    llm_config = load_llm_config(config_path)
    provider = llm_config.get('provider', 'gemini')
    
    # Check for agent-specific model override
    if agent_name:
        agent_model_key = f"{agent_name.lower()}_model"
        if agent_model_key in llm_config:
            model_name = llm_config[agent_model_key]
            logger.info(f"{agent_name} using specific model: {model_name}")
            # If it's an OpenRouter model, wrap with LiteLlm
            if model_name.startswith("openrouter/"):
                return _get_litellm_model(model_name)
            return model_name
    
    if provider == "openrouter":
        model_name = llm_config.get('openrouter_model', 'meta-llama/llama-3.3-70b-instruct:free')
        full_model = f"openrouter/{model_name}"
        logger.info(f"Using OpenRouter model: {model_name}")
        return _get_litellm_model(full_model)
    else:
        # Default to Gemini
        model_name = llm_config.get('gemini_model', llm_config.get('default_model', 'gemini-2.5-flash'))
        logger.info(f"Using Gemini model: {model_name}")
        return model_name


def _get_litellm_model(model_name: str):
    """Create a LiteLLM model wrapper for ADK"""
    try:
        from google.adk.models.lite_llm import LiteLlm
        return LiteLlm(model=model_name)
    except ImportError as e:
        logger.error(f"LiteLLM not available: {e}")
        raise ImportError("LiteLLM is required for OpenRouter. Install with: uv pip install litellm")


def get_available_providers() -> dict:
    """Get information about available model providers"""
    return {
        "gemini": {
            "description": "Google Gemini models (default)",
            "env_var": "GOOGLE_API_KEY",
            "example_models": ["gemini-2.5-flash", "gemini-1.5-flash", "gemini-1.5-pro"]
        },
        "openrouter": {
            "description": "OpenRouter models via LiteLLM",
            "env_var": "OPENROUTER_API_KEY",
            "example_models": [
                "meta-llama/llama-3.3-70b-instruct:free",
                "mistralai/mistral-7b-instruct:free",
                "qwen/qwen3-4b:free"
            ]
        }
    }
