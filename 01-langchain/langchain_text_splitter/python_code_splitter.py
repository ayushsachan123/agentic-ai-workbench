from langchain_text_splitters import RecursiveCharacterTextSplitter, Language

text = """
import os
from dotenv import load_dotenv

load_dotenv()

class DataProcessor:
    def __init__(self, filepath):
        self.filepath = filepath
        self.data = []

    def load_data(self):
        with open(self.filepath, 'r') as f:
            self.data = f.readlines()
        return self.data

    def clean_data(self):
        self.data = [line.strip() for line in self.data if line.strip()]
        return self.data

    def save_data(self, output_path):
        with open(output_path, 'w') as f:
            f.writelines(self.data)

def calculate_statistics(numbers):
    total = sum(numbers)
    count = len(numbers)
    mean = total / count if count > 0 else 0
    sorted_nums = sorted(numbers)
    mid = count // 2
    median = sorted_nums[mid] if count % 2 != 0 else (sorted_nums[mid - 1] + sorted_nums[mid]) / 2
    return {'total': total, 'mean': mean, 'median': median, 'count': count}

def fetch_data_from_api(url, params=None):
    import requests
    response = requests.get(url, params=params)
    if response.status_code == 200:
        return response.json()
    else:
        raise Exception(f"API call failed with status {response.status_code}")

if __name__ == '__main__':
    processor = DataProcessor('data.txt')
    processor.load_data()
    processor.clean_data()
    processor.save_data('output.txt')
    stats = calculate_statistics([10, 20, 30, 40, 50])
    print(stats)
"""

splitter = RecursiveCharacterTextSplitter.from_language(
    language=Language.PYTHON,
    chunk_size=300,
    chunk_overlap=0
)

chunks = splitter.split_text(text)

for i, chunk in enumerate(chunks):
    print(f"Chunk {i+1}:\n{chunk}\n{'='*50}")
