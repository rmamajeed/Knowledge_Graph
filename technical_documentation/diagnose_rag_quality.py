#!/usr/bin/env python3
"""
Diagnostic script to identify RAG system quality issues
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from Pdf_agent.rag_tools import PDFRAGTool
import logging

# Setup detailed logging
logging.basicConfig(level=logging.DEBUG, format='%(levelname)s: %(message)s')

print("\n" + "="*60)
print("RAG System Quality Diagnostic")
print("="*60 + "\n")

# Initialize RAG tool
rag_tool = PDFRAGTool()

# Test queries with different complexity levels
test_queries = [
    ("What is Ford's revenue?", "Specific financial query"),
    ("Tell me about RAG systems", "General knowledge query"),
    ("What are the benefits of retrieval augmented generation?", "Detailed explanation query"),
    ("How does Ford compare to competitors?", "Analytical query"),
    ("What is the future outlook?", "Predictive query")
]

print("Testing search quality for different query types:\n")
print("-"*60)

for query, query_type in test_queries:
    print(f"\n📝 Query Type: {query_type}")
    print(f"   Question: '{query}'")
    
    # Search with current settings
    results = rag_tool.search_documents(query, k=5)
    
    # Analyze results
    if "No relevant information found" in results or "No documents indexed" in results:
        print(f"   ❌ No results found")
    else:
        # Count how many chunks were returned
        result_count = results.count("Result")
        print(f"   ✓ Found {result_count} chunks")
        
        # Check relevance scores
        if "Relevance Score:" in results:
            scores = []
            for line in results.split('\n'):
                if "Relevance Score:" in line:
                    try:
                        score = float(line.split("Relevance Score:")[1].split(")")[0].strip())
                        scores.append(score)
                    except:
                        pass
            
            if scores:
                avg_score = sum(scores) / len(scores)
                min_score = min(scores)
                max_score = max(scores)
                print(f"   📊 Relevance scores: Min={min_score:.2f}, Avg={avg_score:.2f}, Max={max_score:.2f}")
                
                if avg_score < 0.5:
                    print(f"   ⚠️  Low average relevance score!")
                if min_score < 0.3:
                    print(f"   ⚠️  Very low minimum score - consider filtering")

print("\n" + "="*60)
print("Configuration Analysis")
print("="*60 + "\n")

import yaml

# Load config
with open('config.yaml', 'r') as f:
    config = yaml.safe_load(f)

# Analyze settings
issues = []
recommendations = []

# Check chunk size
if config['rag_config']['chunk_size'] < 1500:
    issues.append("Chunk size is too small (< 1500 chars)")
    recommendations.append("Increase chunk_size to 1500-2000 for better context")

# Check overlap
if config['rag_config']['chunk_overlap'] < 100:
    issues.append("Chunk overlap is too small")
    recommendations.append("Increase chunk_overlap to 200-400 for better continuity")

# Check search settings
if config['search_config']['max_results'] < 8:
    issues.append("Too few search results returned")
    recommendations.append("Increase max_results to 8-10 for more context")

if not config['search_config']['rerank']:
    issues.append("Reranking is disabled")
    recommendations.append("Enable reranking for better relevance")

# Check model temperature
if config['llm_config']['temperature'] > 0.5:
    issues.append("Temperature might be too high for factual retrieval")
    recommendations.append("Lower temperature to 0.3-0.4 for more focused responses")

print("🔍 Issues Found:")
for issue in issues:
    print(f"   ❌ {issue}")

print("\n💡 Recommendations:")
for rec in recommendations:
    print(f"   → {rec}")

print("\n" + "="*60)
print("Document Statistics")
print("="*60 + "\n")

stats = rag_tool.get_statistics()
print(f"Total chunks in database: {stats.get('total_chunks', 0)}")
print(f"Documents in folder: {stats.get('documents_in_folder', 0)}")

# Check chunk distribution
if stats.get('total_chunks', 0) > 0:
    avg_chunks_per_doc = stats['total_chunks'] / max(stats['documents_in_folder'], 1)
    print(f"Average chunks per document: {avg_chunks_per_doc:.1f}")
    
    if avg_chunks_per_doc < 20:
        print("⚠️  Very few chunks per document - might be losing information")
    elif avg_chunks_per_doc > 100:
        print("⚠️  Too many chunks per document - might be over-fragmenting")

print("\n" + "="*60)
print("Summary")
print("="*60 + "\n")

severity_score = len(issues)
if severity_score == 0:
    print("✅ RAG system configuration looks good!")
elif severity_score <= 2:
    print("⚠️  Minor issues detected - quality could be improved")
elif severity_score <= 4:
    print("⚠️  Several issues detected - responses may be suboptimal")
else:
    print("❌ Multiple issues detected - significant quality problems likely")

print(f"\nNext steps: Apply the recommended changes to config.yaml")
print("Then restart the ADK web server to test improvements.\n") 