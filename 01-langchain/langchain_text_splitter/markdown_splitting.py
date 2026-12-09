from langchain_text_splitters import RecursiveCharacterTextSplitter, Language

text = """
# Artificial Intelligence Guide

## Introduction
Artificial Intelligence (AI) is the simulation of human intelligence in machines.
It enables computers to perform tasks that typically require human intelligence such as
learning, reasoning, problem-solving, and understanding language.

## Types of AI

### Narrow AI
Narrow AI, also called Weak AI, is designed to perform a specific task.
Examples include voice assistants like Siri, recommendation systems on Netflix,
and image recognition software.

### General AI
General AI refers to machines that can perform any intellectual task that a human can do.
This type of AI does not yet exist but is the long-term goal of many researchers.

### Super AI
Super AI surpasses human intelligence across all domains. It remains theoretical
and raises significant ethical and existential concerns.

## Machine Learning

Machine learning is a subset of AI that allows systems to learn from data.

### Supervised Learning
The model is trained on labeled data. Examples include spam detection and image classification.

### Unsupervised Learning
The model finds patterns in unlabeled data. Examples include clustering and dimensionality reduction.

### Reinforcement Learning
The model learns by interacting with an environment and receiving rewards or penalties.

## Applications of AI

- **Healthcare**: Disease detection, drug discovery, personalized medicine
- **Finance**: Fraud detection, algorithmic trading, credit scoring
- **Transportation**: Self-driving cars, route optimization, traffic management
- **Education**: Personalized tutoring, automated grading, adaptive learning

## Conclusion
AI is rapidly evolving and has the potential to revolutionize every industry.
Responsible and ethical development is crucial to ensure AI benefits humanity.
"""

splitter = RecursiveCharacterTextSplitter.from_language(
    language=Language.MARKDOWN,
    chunk_size=300,
    chunk_overlap=30
)

chunks = splitter.split_text(text)

for i, chunk in enumerate(chunks):
    print(f"Chunk {i+1}:\n{chunk}\n{'='*50}")
