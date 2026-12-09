from pathlib import Path
from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader

loader = DirectoryLoader(
    path=str(Path(__file__).parent),  # loads every *.pdf in this folder
    glob= '*.pdf',
    loader=PyPDFLoader
)

docs = loader.load()
print(docs)