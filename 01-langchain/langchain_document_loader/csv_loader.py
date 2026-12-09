from pathlib import Path
from langchain_community.document_loaders import CSVLoader

loader = CSVLoader(file_path=str(Path(__file__).parent / 'employees.csv'))

docs = loader.load()

for doc in docs:
    print(doc)
    print('---')
