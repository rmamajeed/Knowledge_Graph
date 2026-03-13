# LLM Model Configuration Guide

## Overview
All LLM models used by the agents can now be configured from a single location: `config.yaml`. This allows you to easily switch between different models without modifying any agent code.

## Configuration Location
Edit the `config.yaml` file in the root directory of the project.

## Available Models (Google AI)

### Fast & Efficient
- **`gemini-2.0-flash`** (Default)
  - Best for: Quick responses, high throughput
  - Use case: General queries, document search
  - Cost: Lowest

### Balanced Performance
- **`gemini-1.5-flash`**
  - Best for: Balance between speed and quality
  - Use case: More complex reasoning tasks
  - Cost: Moderate

### High Quality
- **`gemini-1.5-pro`**
  - Best for: Complex analysis, detailed responses
  - Use case: In-depth document analysis, complex queries
  - Cost: Higher
  - Note: Slower response times

### Legacy
- **`gemini-1.0-pro`**
  - Legacy model, not recommended for new deployments

## Configuration Structure

```yaml
llm_config:
  # Main orchestrator agent
  junior_agent_model: "gemini-2.0-flash"
  
  # PDF RAG agent
  pdf_agent_model: "gemini-2.0-flash"
  
  # Global default (used if agent-specific not found)
  default_model: "gemini-2.0-flash"
  
  # Additional parameters (future use)
  temperature: 0.7  # 0.0-1.0 (lower=focused, higher=creative)
  max_output_tokens: 4096
```

## How to Change Models

### Example 1: Upgrade PDF Agent for Better Analysis
If you want more detailed document analysis:

```yaml
llm_config:
  junior_agent_model: "gemini-2.0-flash"  # Keep fast for routing
  pdf_agent_model: "gemini-1.5-pro"       # Upgrade for better analysis
```

### Example 2: Use Same Model for All Agents
For consistent behavior across all agents:

```yaml
llm_config:
  default_model: "gemini-1.5-flash"
  junior_agent_model: "gemini-1.5-flash"
  pdf_agent_model: "gemini-1.5-flash"
```

### Example 3: Testing Different Models
Quick A/B testing setup:

```yaml
llm_config:
  junior_agent_model: "gemini-1.5-flash"   # Test newer model
  pdf_agent_model: "gemini-2.0-flash"      # Keep current for comparison
```

## Temperature Settings

The `temperature` parameter controls randomness in responses:
- **0.0**: Very focused, deterministic (best for factual retrieval)
- **0.3-0.5**: Balanced (good for most use cases)
- **0.7**: Default, slightly creative
- **1.0**: Maximum creativity (may reduce accuracy)

For RAG systems, lower temperatures (0.3-0.5) are often better.

## Best Practices

### For Document Search & RAG
- **Recommended**: `gemini-2.0-flash` or `gemini-1.5-flash`
- **Temperature**: 0.3-0.5
- **Reason**: Fast, accurate retrieval without unnecessary creativity

### For Complex Analysis
- **Recommended**: `gemini-1.5-pro`
- **Temperature**: 0.5-0.7
- **Reason**: Better reasoning capabilities for complex documents

### For Production
- **Recommended**: Start with `gemini-2.0-flash`
- **Temperature**: 0.5
- **Reason**: Best balance of speed, cost, and quality

## Applying Changes

1. Edit `config.yaml` with your desired model settings
2. Restart the ADK web server:
   ```bash
   # Stop current server (Ctrl+C)
   # Restart
   source venv/bin/activate && adk web
   ```
3. The new model will be loaded automatically

## Monitoring

Check the terminal logs to confirm which models are loaded:
```
INFO - Junior Agent using model: gemini-2.0-flash
INFO - PDF Agent using model: gemini-2.0-flash
```

## Fallback Behavior

If the configuration file cannot be read:
- Agents will fall back to `gemini-2.0-flash`
- A warning will be logged
- The system will continue to function

## Cost Considerations

Approximate relative costs:
- `gemini-2.0-flash`: 1x (baseline)
- `gemini-1.5-flash`: ~2x
- `gemini-1.5-pro`: ~10x

Choose models based on your quality requirements and budget.

## Future Enhancements

The configuration system is designed to support:
- Per-agent temperature settings
- Token limit configuration
- Model-specific parameters
- Multiple model providers (OpenAI, Anthropic, etc.)
- Dynamic model switching based on query type 