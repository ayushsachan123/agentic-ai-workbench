from pathlib import Path
from langchain_text_splitters import CharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader(str(Path(__file__).parent / 'ai_guide.pdf'))
docs = loader.load()

splitter = CharacterTextSplitter(
    chunk_size=200,
    chunk_overlap=50,
    separator=''
)

result = splitter.split_documents(docs)

print(result)
