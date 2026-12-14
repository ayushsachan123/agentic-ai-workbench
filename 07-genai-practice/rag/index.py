from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings
from langchain_qdrant import QdrantVectorStore
from dotenv import load_dotenv
load_dotenv()

import sys

# Usage: python index.py [path/to/file.pdf]   (default: nodejs.pdf next to this script)
pdf_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "nodejs.pdf"
if not pdf_path.exists():
    sys.exit(f"PDF not found: {pdf_path}\nPass a PDF path as an argument, e.g. python index.py my.pdf")

# Load this file in pthin program
loader = PyPDFLoader(file_path=pdf_path)

#Return page by page content of the file
docs = loader.load()

# Split the content into smaller chunks
text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=400)

chunks = text_splitter.split_documents(docs)

# Create embeddings for the chunks
embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
    )

vector_store = QdrantVectorStore.from_documents(
    documents=chunks,
    embedding=embeddings,
    url="http://localhost:6333",
    collection_name="learning_rag"
)

print("Data has been added to the vector store successfully!")