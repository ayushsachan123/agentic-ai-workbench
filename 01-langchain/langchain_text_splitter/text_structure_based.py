from langchain_text_splitters import RecursiveCharacterTextSplitter

text = """
Artificial Intelligence (AI) is transforming the world at an unprecedented pace. From healthcare to finance,
education to entertainment, AI is reshaping industries and redefining what machines can do.

Machine learning, a subset of AI, enables computers to learn from data without being explicitly programmed.
Deep learning, a further subset, uses neural networks with many layers to recognize patterns in data such as
images, audio, and text.

Natural Language Processing (NLP) allows machines to understand and generate human language. Applications
include chatbots, translation services, sentiment analysis, and document summarization.

Large Language Models like GPT and Claude are trained on billions of text samples and can generate coherent,
contextually relevant text across a wide range of topics. They power modern AI assistants used by millions daily.

The future of AI holds enormous promise - from solving climate change to accelerating drug discovery.
However, it also raises critical ethical questions around bias, privacy, job displacement, and safety.
Responsible development and deployment of AI will be key to ensuring it benefits all of humanity.
"""

splitter = RecursiveCharacterTextSplitter(
    chunk_size=300,
    chunk_overlap=0
)

chunks = splitter.split_text(text)

for i, chunk in enumerate(chunks):
    print(f"Chunk {i+1}:\n{chunk}\n{'='*50}")
