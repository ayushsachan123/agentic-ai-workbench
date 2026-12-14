import os
from dotenv import load_dotenv
from mem0 import Memory
from ollama import Client

load_dotenv()

# Neo4j graph store credentials come from .env (NEO_CONNECTION_URI / NEO_USERNAME / NEO_PASSWORD)
USER_ID = os.getenv("MEM_USER_ID", "demo-user")

client = Client(
    host="http://localhost:11434"
)

config = {
    "version": "v1.1",
    "embedder": {
        "provider": "ollama",
        "config": {
            "model": "nomic-embed-text:latest",
            "ollama_base_url": "http://localhost:11434"
        }
    },
    "llm": {
        "provider": "ollama",
        "config": {
            "model": "gemma2:2b",
            "ollama_base_url": "http://localhost:11434"
        }
    },
    "graph_store": {
        "provider": "neo4j",
        "config": {
            "url": os.environ["NEO_CONNECTION_URI"],
            "username": os.environ["NEO_USERNAME"],
            "password": os.environ["NEO_PASSWORD"]
        }
    },
    "vector_store": {
        "provider": "qdrant",
        "config": {
            "host": "localhost",
            "port": 6333,
            "embedding_model_dims": 768
        }
    }
}

memory = Memory.from_config(config)

while True:
    user_query = input("Enter a query: ")
    search_memory = memory.search(user_query, filters={"user_id": USER_ID})

    memories = [
        f"ID: {mem.get('id')}\nMemory: {mem.get('memory')}" for mem in search_memory.get("results", [])
    ]

    SYSTEM_PROMPT = f"""You are a helpful personal assistant.
    You MUST use the memories below to answer the user's question.
    These memories contain facts about the user from previous conversations.
    Always answer directly using the information in the memories.

    Memories:
    {chr(10).join(memories) if memories else "No memories found."}
    """

    print("Found memories:", memories)

    response = client.chat(
        model="gemma2:2b",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_query}
        ]
    )

    ai_response = response.message.content
    print(f"AI Response: {ai_response}")

    memory.add(
        user_id=USER_ID,
        messages=[
            {"role": "user", "content": user_query},
            {"role": "assistant", "content": ai_response}
        ]
    )

    print("Memory added successfully!")