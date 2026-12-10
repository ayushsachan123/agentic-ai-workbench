from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embedding = OpenAIEmbeddings(model = "text-embedding-3-small", dimensions = 100)
result = embedding.embed_query("What is the capital of India?")
print(str(result))
print(len(result))