#!/bin/bash
# Junior Assistant - Start Script
# Starts Neo4j (if needed) and ADK web server

set -e

echo "🚀 Starting Junior Assistant..."
echo ""

# Navigate to script directory
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$SCRIPT_DIR"

# Colors
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0m'
NC='\033[0m'

echo "📦 Using uv for dependency management"

# ============================================
# Neo4j Docker Management
# ============================================
NEO4J_CONTAINER="junior-neo4j"
NEO4J_PORT=7687
NEO4J_HTTP_PORT=7474

check_neo4j() {
    nc -z localhost $NEO4J_PORT 2>/dev/null
}

start_neo4j_docker() {
    echo -e "${YELLOW}🗄️  Starting Neo4j via Docker...${NC}"
    
    # Check if container exists but stopped
    if docker ps -a --format '{{.Names}}' | grep -q "^${NEO4J_CONTAINER}$"; then
        echo "   Found existing container, starting..."
        docker start $NEO4J_CONTAINER
    else
        echo "   Creating new Neo4j container..."
        docker run -d \
            --name $NEO4J_CONTAINER \
            -p $NEO4J_HTTP_PORT:7474 -p $NEO4J_PORT:7687 \
            -e NEO4J_AUTH=neo4j/${NEO4J_PASSWORD:-password123} \
            -e NEO4J_PLUGINS='["apoc"]' \
            -v neo4j_junior_data:/data \
            neo4j:5.15.0
    fi
    
    # Wait for Neo4j to be ready
    echo "   Waiting for Neo4j to be ready..."
    for i in {1..30}; do
        if check_neo4j; then
            echo -e "   ${GREEN}✅ Neo4j is ready!${NC}"
            return 0
        fi
        sleep 2
        echo -n "."
    done
    echo ""
    echo -e "   ${YELLOW}⚠️  Neo4j took too long to start${NC}"
    return 1
}

# Check if Neo4j is running
if check_neo4j; then
    echo -e "${GREEN}✅ Neo4j already running on port $NEO4J_PORT${NC}"
else
    echo -e "${YELLOW}⚠️  Neo4j not detected on port $NEO4J_PORT${NC}"
    read -p "   Start Neo4j via Docker? (y/n): " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        start_neo4j_docker
    else
        echo "   Continuing without Neo4j (some features won't work)"
    fi
fi

# ============================================
# Create data directory
# ============================================
mkdir -p data

# ============================================
# Start ADK Web Server
# ============================================
echo ""
echo -e "${GREEN}🤖 Starting ADK Web Server...${NC}"
echo "   URL: http://localhost:8000"
echo "   Session DB: data/sessions.db"
echo ""

# Run with persistent sessions using uv
# Running from Junior_Assistant with "." discovers Junior, Insight_agent, Pdf_agent
uv run adk web --session_service_uri="sqlite:///data/sessions.db" .
