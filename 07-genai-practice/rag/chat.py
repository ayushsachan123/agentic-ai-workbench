import os
from dotenv import load_dotenv
load_dotenv()
from langchain_ollama import OllamaEmbeddings
from langchain_qdrant import QdrantVectorStore
from openai import OpenAI

client = OpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/"
)

# Create embeddings for the chunks
embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
    )

vector_db = QdrantVectorStore.from_existing_collection(
    embedding=embeddings,
    url="http://localhost:6333",
    collection_name="learning_rag"
)

# Take user query as input
query = input("Enter your query: ")

# Search for relevant chunks in the vector store
results = vector_db.similarity_search(query=query, k=3)

context = "\n\n\n".join([f"Page Content: {result.page_content}\nPage Number: {result.metadata['page_label']}\nFile Location: {result.metadata['source']}" for result in results])

SYSTEM_PROMPT = f"""
You are a helpful assistant for answering questions related to NodeJS. 
Use the following retrieved chunks from the document to answer the question. 
If you don't know the answer, say you don't know. 
Always use all the retrieved chunks to answer the question. 
Never ignore any chunk.

Context: {context}
"""

response = client.chat.completions.create(
    model="gemini-2.5-flash",
    messages=[
        { "role": "system", "content": SYSTEM_PROMPT },
        { "role": "user", "content": query }
    ])

print(response.choices[0].message.content)