#!/usr/bin/env python3
"""
Test script to verify LLM model configuration is working
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from Junior.agent import load_llm_config as junior_config
from Pdf_agent.agent import load_llm_config as pdf_config

print("\n" + "="*60)
print("LLM Model Configuration Test")
print("="*60 + "\n")

# Test Junior Agent config
print("Testing Junior Agent configuration:")
junior_model, junior_llm_config = junior_config()
print(f"  ✓ Junior Agent model: {junior_model}")
print(f"    Default model: {junior_llm_config.get('default_model', 'not set')}")
print(f"    Temperature: {junior_llm_config.get('temperature', 'not set')}")

print("\nTesting PDF Agent configuration:")
pdf_model, pdf_llm_config = pdf_config()
print(f"  ✓ PDF Agent model: {pdf_model}")
print(f"    Default model: {pdf_llm_config.get('default_model', 'not set')}")
print(f"    Temperature: {pdf_llm_config.get('temperature', 'not set')}")

print("\n" + "-"*40)
print("Configuration Summary:")
print("-"*40)

if junior_model == pdf_model:
    print(f"  Both agents using same model: {junior_model}")
else:
    print(f"  Junior Agent: {junior_model}")
    print(f"  PDF Agent: {pdf_model}")
    print("  ✓ Different models configured successfully!")

print("\n" + "="*60)
print("Test Complete - Configuration is working!")
print("="*60 + "\n") 