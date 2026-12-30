import sys
from pathlib import Path

# Add the main project folder to Python's import path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.aws import answer, embed

# Test 1: Gemini Embeddings
print("Testing Gemini Embeddings...")

vector = embed("Hello Gemini")

print("Embedding Dimension:", len(vector))
print("Embedding Test: PASSED")

# Test 2: Gemini Chat
print("\nTesting Gemini Chat...")

response = answer(
    "Explain RAG in one sentence.",
    "RAG retrieves relevant documents and uses them to generate grounded answers."
)

print("Gemini Response:", response)
print("Chat Test: PASSED")

print("\nAll Gemini tests completed successfully!")
