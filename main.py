import requests
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# ---- Setup ----
OLLAMA_URL = "http://localhost:11434/api/generate"
model = SentenceTransformer("all-MiniLM-L6-v2")

# ---- Persistent memory (can evolve later) ----
memory = [
    "User likes Italian food",
    "User often eats pizza on weekends",
    "User prefers quick meals",
    "User goes to the gym regularly",
    "User enjoys watching movies"
]

print("AI Agent started. Type 'exit' to quit.\n")

while True:
    # ---- User input ----
    query = input("You: ")

    if query.lower() == "exit":
        print("Goodbye!")
        break

    # ---- Retrieve relevant memory ----
    memory_embeddings = model.encode(memory)
    query_embedding = model.encode([query])

    scores = cosine_similarity(query_embedding, memory_embeddings)[0]

    top_k = 2
    top_indices = scores.argsort()[-top_k:][::-1]
    relevant_memory = [memory[i] for i in top_indices]

    # ---- Build context ----
    context = "\n".join(relevant_memory)

    # ---- Build prompt ----
    prompt = f"""
You are a helpful AI assistant.

Context:
{context}

User question:
{query}

Answer:
"""

    # ---- Call LLM ----
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": "llama3",
            "prompt": prompt,
            "stream": False
        }
    )

    result = response.json()

    # ---- Output ----
    print("\nAgent:", result["response"])
    print()