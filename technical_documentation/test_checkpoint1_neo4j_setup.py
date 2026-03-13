#!/usr/bin/env python3
"""
Checkpoint 1: Neo4j Environment Setup Test
Tests that Neo4j client can connect and schema can be created.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from dotenv import load_dotenv
load_dotenv()


def test_neo4j_client_import():
    """Test 1: Import check"""
    print("Test 1: Importing Neo4j client...")
    try:
        from neo4j_backend.client import Neo4jClient, get_client
        print("✅ Import successful")
        return True
    except ImportError as e:
        print(f"❌ Import failed: {e}")
        return False


def test_neo4j_connection():
    """Test 2: Connection to Neo4j"""
    print("\nTest 2: Connecting to Neo4j...")
    try:
        from neo4j_backend.client import Neo4jClient
        client = Neo4jClient()
        if client.verify_connection():
            print("✅ Connection verified")
            client.close()
            return True
        else:
            print("❌ Connection verification failed")
            return False
    except Exception as e:
        print(f"❌ Connection failed: {e}")
        print("\n💡 Hint: Make sure Neo4j is running!")
        print("   Option 1 (Docker): docker run -d --name neo4j -p 7474:7474 -p 7687:7687 -e NEO4J_AUTH=neo4j/password neo4j:latest")
        print("   Option 2 (Desktop): Download from https://neo4j.com/download/")
        return False


def test_schema_setup():
    """Test 3: Schema creation"""
    print("\nTest 3: Setting up schema...")
    try:
        from neo4j_backend.client import Neo4jClient
        client = Neo4jClient()
        if client.setup_schema():
            print("✅ Schema setup successful")
            
            # Show statistics
            stats = client.get_statistics()
            print(f"   Database stats: {stats}")
            
            client.close()
            return True
        else:
            print("❌ Schema setup failed")
            return False
    except Exception as e:
        print(f"❌ Schema setup failed: {e}")
        return False


def main():
    print("=" * 60)
    print("🔍 CHECKPOINT 1: Neo4j Environment Setup")
    print("=" * 60)
    
    results = []
    
    # Run tests
    results.append(("Import", test_neo4j_client_import()))
    
    if results[-1][1]:  # Only continue if import worked
        results.append(("Connection", test_neo4j_connection()))
        
        if results[-1][1]:  # Only continue if connection worked
            results.append(("Schema", test_schema_setup()))
    
    # Summary
    print("\n" + "=" * 60)
    print("📊 CHECKPOINT SUMMARY")
    print("=" * 60)
    
    passed = sum(1 for _, r in results if r)
    total = len(results)
    
    for name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"  {name}: {status}")
    
    print(f"\nTotal: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 Checkpoint 1 PASSED! Ready for next step.")
        return 0
    else:
        print("\n⚠️ Checkpoint 1 FAILED. Please fix issues before continuing.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
