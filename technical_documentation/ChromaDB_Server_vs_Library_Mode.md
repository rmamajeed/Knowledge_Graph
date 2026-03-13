# ChromaDB: Server Mode vs Library Mode Explained

## Overview

ChromaDB can operate in two distinct modes that fundamentally change how your application interacts with the vector database. Understanding these modes is crucial for making the right architectural decisions.

---

## 1. Library Mode (Current Implementation)

### What is Library Mode?

Library mode means ChromaDB runs **embedded within your Python application process**. It's like having a database that lives inside your application rather than being a separate service.

### How It Works:

```python
# Current implementation - Library Mode
import chromadb

# ChromaDB runs INSIDE your Python process
client = chromadb.PersistentClient(path="./chroma_db")
collection = client.get_or_create_collection("documents")

# Direct function calls - no network involved
collection.add(documents=docs, embeddings=embeddings)
results = collection.query(query_embeddings=query)
```

### Architecture:

```
┌─────────────────────────────────┐
│  Your Python Application        │
│                                 │
│  ┌──────────────────────────┐  │
│  │   PDF Agent Code          │  │
│  │                           │  │
│  │  ┌────────────────────┐  │  │
│  │  │  ChromaDB Library   │  │  │  ← ChromaDB runs HERE
│  │  │  (In-Process)       │  │  │    inside your app
│  │  └────────┬───────────┘  │  │
│  └───────────┼──────────────┘  │
│              │                  │
│              ▼                  │
│  ┌────────────────────────┐    │
│  │  SQLite File           │    │
│  │  (./chroma_db/)        │    │
│  └────────────────────────┘    │
└─────────────────────────────────┘
```

### Characteristics:

| Aspect | Details |
|--------|---------|
| **Performance** | Fast for single user (no network overhead) |
| **Scalability** | Limited to single process |
| **Resource Usage** | Uses application's memory and CPU |
| **Persistence** | SQLite file on local disk |
| **Concurrent Access** | Single application instance only |
| **Deployment** | Simple - just run your Python script |
| **Crash Recovery** | If app crashes, database access stops |

### Pros ✅:
- **Simple setup** - No separate service to manage
- **Zero latency** - Direct memory access
- **Easy development** - Just import and use
- **No network configuration** - Everything is local
- **Portable** - Single folder contains everything

### Cons ❌:
- **Not scalable** - Can't handle multiple clients
- **Resource competition** - Shares RAM/CPU with your app
- **No remote access** - Must be on same machine
- **Single point of failure** - App crash = database unavailable
- **Limited concurrent operations** - Single-threaded access

---

## 2. Server Mode (Phase 2 Proposal)

### What is Server Mode?

Server mode runs ChromaDB as a **separate standalone service**, similar to PostgreSQL or MongoDB. Your application connects to it over the network.

### How It Works:

```python
# Phase 2 implementation - Server Mode
import chromadb

# ChromaDB runs as SEPARATE service on port 8000
client = chromadb.HttpClient(
    host="localhost",  # Can be remote server
    port=8000
)
collection = client.get_or_create_collection("documents")

# Network calls via HTTP/gRPC
collection.add(documents=docs, embeddings=embeddings)
results = collection.query(query_embeddings=query)
```

### Architecture:

```
┌─────────────────────────┐     ┌─────────────────────────┐
│  Python App Instance 1  │     │  Python App Instance 2  │
│  ┌──────────────────┐   │     │  ┌──────────────────┐   │
│  │  PDF Agent       │   │     │  │  PDF Agent       │   │
│  │  (Client Only)   │   │     │  │  (Client Only)   │   │
│  └────────┬─────────┘   │     │  └────────┬─────────┘   │
└───────────┼─────────────┘     └───────────┼─────────────┘
            │                                 │
            │         HTTP/gRPC               │
            └────────────┬────────────────────┘
                         │
                    Port 8000
                         │
        ┌────────────────▼────────────────┐
        │   ChromaDB Server (Separate)    │
        │                                  │
        │   ┌─────────────────────────┐   │
        │   │  Connection Pool        │   │  ← Handles multiple
        │   │  Thread Pool            │   │    connections
        │   │  Request Handler        │   │
        │   └───────────┬─────────────┘   │
        │               │                  │
        │   ┌───────────▼─────────────┐   │
        │   │  Vector Index Engine    │   │
        │   │  (HNSW Algorithm)       │   │
        │   └───────────┬─────────────┘   │
        │               │                  │
        │   ┌───────────▼─────────────┐   │
        │   │  Persistent Storage     │   │
        │   │  (DuckDB/PostgreSQL)    │   │
        │   └─────────────────────────┘   │
        └──────────────────────────────────┘
```

### Characteristics:

| Aspect | Details |
|--------|---------|
| **Performance** | Optimized for concurrent requests |
| **Scalability** | Multiple clients can connect |
| **Resource Usage** | Dedicated resources, isolated from app |
| **Persistence** | Professional database backend |
| **Concurrent Access** | Handles 100+ simultaneous connections |
| **Deployment** | Requires service management |
| **Crash Recovery** | Database stays up if app crashes |

### Pros ✅:
- **Highly scalable** - Multiple apps can connect
- **Better performance** - Dedicated resources
- **Remote access** - Connect from anywhere
- **High availability** - Can setup replicas
- **Connection pooling** - Efficient resource usage
- **Independent scaling** - Scale DB separately from app
- **Professional monitoring** - Built-in metrics

### Cons ❌:
- **Complex setup** - Separate service to manage
- **Network latency** - ~1-5ms per request
- **Security concerns** - Need authentication/TLS
- **Infrastructure cost** - Separate server/container
- **Operational overhead** - Monitoring, backups, updates

---

## 3. Side-by-Side Comparison

| Feature | Library Mode (Current) | Server Mode (Phase 2) | Winner |
|---------|----------------------|---------------------|---------|
| **Setup Complexity** | Simple - pip install | Moderate - service setup | Library ✅ |
| **Performance (1 user)** | Faster (0ms latency) | Slower (1-5ms network) | Library ✅ |
| **Performance (10+ users)** | Degrades quickly | Scales linearly | Server ✅ |
| **Resource Isolation** | Shares app resources | Dedicated resources | Server ✅ |
| **Multi-client Support** | No | Yes | Server ✅ |
| **Remote Access** | No | Yes | Server ✅ |
| **High Availability** | No | Yes (with replicas) | Server ✅ |
| **Monitoring** | Basic | Professional | Server ✅ |
| **Cost** | Free | Server infrastructure | Library ✅ |
| **Development Speed** | Fast | Slower | Library ✅ |
| **Production Ready** | For small scale | Enterprise grade | Server ✅ |

---

## 4. When to Use Each Mode

### Use Library Mode When:
- 🧪 **Developing/Testing** - Quick iteration
- 👤 **Single User** - Personal projects
- 💻 **Local Processing** - Desktop applications
- 💰 **Budget Constraints** - No server costs
- 🎯 **Simple Requirements** - Basic RAG needs
- 🚀 **Quick POC** - Rapid prototyping

### Use Server Mode When:
- 🏭 **Production Deployment** - Real users
- 👥 **Multiple Users** - Team/organization use
- 🌍 **Distributed System** - Microservices
- 📈 **Scaling Needs** - Growing user base
- 🔍 **Monitoring Required** - Operational visibility
- 🔒 **Security Important** - Access control needed
- ⚡ **High Performance** - Sub-second SLA

---

## 5. Migration Path: Library → Server

### Step 1: Install ChromaDB Server
```bash
# Install server components
pip install chromadb-server

# Or use Docker
docker pull chromadb/chroma
docker run -p 8000:8000 chromadb/chroma
```

### Step 2: Start Server
```bash
# Run as standalone service
chroma run --path ./chroma_data --port 8000

# Or as systemd service (production)
sudo systemctl start chromadb
sudo systemctl enable chromadb
```

### Step 3: Update Client Code
```python
# Old (Library Mode)
client = chromadb.PersistentClient(path="./chroma_db")

# New (Server Mode)
client = chromadb.HttpClient(
    host="localhost",
    port=8000,
    ssl=False,  # Use True in production
    headers={"Authorization": "Bearer YOUR_TOKEN"}  # Optional auth
)
```

### Step 4: Configure Connection Pool
```python
# Advanced configuration for production
from chromadb.config import Settings

client = chromadb.HttpClient(
    host="chroma.your-domain.com",
    port=8000,
    settings=Settings(
        chroma_client_auth_provider="chromadb.auth.token.TokenAuthClientProvider",
        chroma_client_auth_credentials="your-token",
        chroma_connection_pool_size=10,
        chroma_request_timeout=30
    )
)
```

---

## 6. Real-World Scenario Comparison

### Scenario A: Development Machine
**Library Mode** ✅
```python
# Simple, direct, fast
client = chromadb.PersistentClient(path="./chroma_db")
# Start coding immediately
```

### Scenario B: Web Application with 100 Users
**Server Mode** ✅
```yaml
# docker-compose.yml
services:
  chromadb:
    image: chromadb/chroma
    ports:
      - "8000:8000"
    volumes:
      - chroma_data:/chroma/chroma
    environment:
      - CHROMA_SERVER_AUTH_PROVIDER=token
      - CHROMA_SERVER_AUTH_CREDENTIALS=secret-token
```

### Scenario C: Microservices Architecture
**Server Mode** ✅
```
┌─────────┐  ┌─────────┐  ┌─────────┐
│Service A│  │Service B│  │Service C│
└────┬────┘  └────┬────┘  └────┬────┘
     │            │            │
     └────────────┼────────────┘
                  │
            ChromaDB Server
```

---

## 7. Performance Metrics

### Library Mode Performance:
```
Single User Query: ~50-200ms
Memory Usage: 200-500MB (shared with app)
CPU: Single core usage
Max Concurrent: 1
Startup Time: <1 second
```

### Server Mode Performance:
```
Single User Query: ~51-205ms (includes network)
Memory Usage: 1-4GB (dedicated)
CPU: Multi-core support
Max Concurrent: 100+ 
Startup Time: 5-10 seconds
But handles multiple users:
- 10 users: 51-205ms each (parallel)
- 100 users: 51-205ms each (with proper resources)
```

---

## 8. Our Current Setup vs Proposed Phase 2

### Current (Library Mode):
```python
# In Pdf_agent/rag_tools.py
self.vectorstore = Chroma(
    persist_directory="./chroma_db",  # Local SQLite
    embedding_function=self.embeddings,
    collection_name="pdf_documents"
)
```

### Phase 2 (Server Mode):
```python
# Proposed change for Pdf_agent/rag_tools.py
import chromadb

# Connect to server instead of local file
chroma_client = chromadb.HttpClient(
    host=os.getenv("CHROMA_HOST", "localhost"),
    port=int(os.getenv("CHROMA_PORT", 8000))
)

# Use the client for operations
self.vectorstore = Chroma(
    client=chroma_client,
    embedding_function=self.embeddings,
    collection_name="pdf_documents"
)
```

---

## Summary

**Library Mode (Current)** is like having SQLite - perfect for development and small applications.

**Server Mode (Phase 2)** is like having PostgreSQL - necessary for production systems with multiple users.

The beauty of ChromaDB is that the code changes are minimal - mostly just changing how you initialize the client. The same operations work in both modes, making migration straightforward when you need to scale.

---

*Technical Reference Document - September 2024* 