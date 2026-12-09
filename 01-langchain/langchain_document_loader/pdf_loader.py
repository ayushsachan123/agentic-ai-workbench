from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader(str(Path(__file__).parent / 'ai_guide.pdf'))

docs = loader.load()

print(docs)