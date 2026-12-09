import os
from langchain_community.document_loaders import WebBaseLoader

os.environ['USER_AGENT'] = 'langchain-learning/0.1'

url = 'https://en.wikipedia.org/wiki/Black_hole'
loader = WebBaseLoader(url)

docs = loader.load()

print(docs)