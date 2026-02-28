"""Test script to verify RAG service fallback works"""
import sys
sys.path.insert(0, 'backend')

from app.services.rag_service import rag_service

# Test the fallback response
print("Testing fallback response...")
answer, sources, query_time = rag_service.process_query("What is Physical AI?", 5)

print(f"Answer received: {len(answer)} characters")
print(f"Sources: {len(sources)}")
print(f"Query time: {query_time}ms")
print("\nAnswer preview:")
print(answer[:200])
