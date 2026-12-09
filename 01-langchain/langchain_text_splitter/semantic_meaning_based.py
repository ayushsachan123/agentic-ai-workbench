from langchain_experimental.text_splitter import SemanticChunker
from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

text = """
Artificial Intelligence (AI) is the simulation of human intelligence in machines. It enables computers
to perform tasks that typically require human intelligence such as learning, reasoning, and problem-solving.

Machine learning is a subset of AI that allows systems to learn automatically from data and improve
from experience without being explicitly programmed. It focuses on developing computer programs that
can access data and use it to learn for themselves.

Deep learning is a subset of machine learning that uses neural networks with many layers. These deep
neural networks are able to learn representations of data with multiple levels of abstraction, making
them very powerful for tasks like image and speech recognition.

Natural Language Processing enables machines to understand and interpret human language. It powers
applications like chatbots, translation services, and sentiment analysis tools used across industries.

Computer Vision is a field of AI that trains computers to interpret and understand the visual world.
Using digital images and deep learning models, machines can accurately identify and classify objects,
and then react to what they see.

Robotics combined with AI allows machines to perform complex physical tasks autonomously. From
manufacturing assembly lines to surgical robots, AI-powered robotics is transforming how physical
work gets done in the real world.
"""

embeddings = OpenAIEmbeddings()

splitter = SemanticChunker(
    embeddings=embeddings,
    breakpoint_threshold_type='percentile',
    breakpoint_threshold_amount=70
)

chunks = splitter.split_text(text)

for i, chunk in enumerate(chunks):
    print(f"Chunk {i+1}:\n{chunk}\n{'='*50}")
