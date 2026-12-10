from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embedding = OpenAIEmbeddings(model = "text-embedding-3-small", dimensions = 100)
result = embedding.embed_documents([
                                  "What is the capital of India?", 
                                  "What is the capital of France?", 
                                  "What is the capital of Germany?",
                                  "What is the capital of Italy?",
                                  ])
print(str(result))
print(len(result))