from pathlib import Path
from fpdf import FPDF
from fpdf.enums import XPos, YPos

content = {
    "History of Artificial Intelligence": """
Artificial Intelligence (AI) has a long and fascinating history that dates back to ancient times when philosophers
first contemplated the possibility of artificial beings with human-like intelligence. However, the formal field of
AI research began in the mid-20th century.

The term "Artificial Intelligence" was coined by John McCarthy in 1956 at the Dartmouth Conference, which is widely
considered the birthplace of AI as a discipline. McCarthy, along with Marvin Minsky, Nathaniel Rochester, and Claude
Shannon, proposed a two-month summer research project on the basis that "every aspect of learning or any other
feature of intelligence can in principle be so precisely described that a machine can be made to simulate it."

Early AI research in the 1950s and 1960s was marked by great optimism. Programs like the Logic Theorist (1955)
and the General Problem Solver (1957), created by Allen Newell and Herbert Simon, demonstrated that machines could
perform tasks previously thought to require human intelligence.

The 1960s saw the development of the first chatbot, ELIZA, created by Joseph Weizenbaum at MIT. ELIZA could simulate
conversation by pattern matching and substitution methodology, and it famously mimicked a Rogerian psychotherapist.
""",
    "Machine Learning and Neural Networks": """
Machine Learning (ML) is a subset of AI that gives systems the ability to automatically learn and improve from
experience without being explicitly programmed. The concept was introduced by Arthur Samuel in 1959.

Neural Networks are computing systems inspired by biological neural networks in animal brains. They consist of
layers of interconnected nodes or neurons that process information using connectionist approaches.

The Perceptron, invented by Frank Rosenblatt in 1957, was one of the earliest neural network models. It was a
single-layer neural network capable of binary classification.

Deep Learning, a subset of machine learning, uses neural networks with many layers (hence "deep") to learn
representations of data with multiple levels of abstraction. It has revolutionized fields such as computer vision,
natural language processing, and speech recognition.

Key milestones in deep learning include:
- 1986: Backpropagation algorithm popularized by Rumelhart, Hinton, and Williams
- 1998: LeNet-5 by Yann LeCun for handwritten digit recognition
- 2012: AlexNet wins ImageNet competition, marking the deep learning revolution
- 2014: Generative Adversarial Networks (GANs) introduced by Ian Goodfellow
- 2017: Transformer architecture introduced in "Attention is All You Need" paper
""",
    "Natural Language Processing": """
Natural Language Processing (NLP) is a branch of AI that helps computers understand, interpret, and manipulate
human language. It bridges the gap between human communication and computer understanding.

Early NLP systems relied on hand-crafted rules and linguistic knowledge. The Georgetown-IBM experiment in 1954
automatically translated more than sixty Russian sentences into English, demonstrating early NLP potential.

Statistical NLP emerged in the late 1980s, using statistical methods and large corpora of text to learn language
patterns. This approach was more scalable than rule-based systems.

Key NLP tasks include:
- Tokenization: Breaking text into individual words or sentences
- Part-of-speech tagging: Identifying grammatical roles of words
- Named Entity Recognition (NER): Identifying names of people, places, organizations
- Sentiment Analysis: Determining the emotional tone of text
- Machine Translation: Translating text between languages
- Text Summarization: Condensing large texts into shorter summaries
- Question Answering: Responding to questions based on a knowledge base

The introduction of Word2Vec in 2013 by Google researchers was a major breakthrough. It represented words as
dense vectors in a continuous vector space, capturing semantic relationships between words.

BERT (Bidirectional Encoder Representations from Transformers), introduced by Google in 2018, revolutionized NLP
by pre-training deep bidirectional representations from unlabeled text, achieving state-of-the-art results on many
NLP benchmarks.
""",
    "Large Language Models": """
Large Language Models (LLMs) are advanced AI models trained on vast amounts of text data. They can generate
human-like text, answer questions, write code, translate languages, and perform a wide range of language tasks.

GPT (Generative Pre-trained Transformer) series by OpenAI:
- GPT-1 (2018): 117 million parameters
- GPT-2 (2019): 1.5 billion parameters, initially withheld due to misuse concerns
- GPT-3 (2020): 175 billion parameters, demonstrated remarkable few-shot learning
- GPT-4 (2023): Multimodal capabilities, improved reasoning

Other notable LLMs:
- Google's PaLM and Gemini series
- Meta's LLaMA series (open source)
- Anthropic's Claude series
- Mistral AI's models

LLMs are trained using self-supervised learning on massive text corpora scraped from the internet, books, and
other sources. They learn to predict the next token in a sequence, which enables them to generate coherent text.

Instruction fine-tuning and Reinforcement Learning from Human Feedback (RLHF) are techniques used to align
LLMs with human preferences and make them more helpful, harmless, and honest.

The context window of an LLM determines how much text it can process at once. Early models had context windows
of a few thousand tokens, while modern models can handle hundreds of thousands or even millions of tokens.
""",
    "AI Applications in the Real World": """
Artificial Intelligence has permeated nearly every industry and aspect of modern life. Its applications range
from everyday consumer products to specialized professional tools.

Healthcare:
AI is revolutionizing healthcare through medical imaging analysis, drug discovery, personalized medicine, and
clinical decision support. Deep learning models can detect cancers, diabetic retinopathy, and other conditions
from medical images with accuracy comparable to or exceeding human specialists.

Finance:
AI is used in algorithmic trading, fraud detection, credit scoring, risk assessment, and customer service
chatbots. High-frequency trading firms use AI to execute thousands of trades per second.

Transportation:
Self-driving vehicles use a combination of computer vision, sensor fusion, and AI to navigate roads. Companies
like Waymo, Tesla, and Cruise are at the forefront of autonomous vehicle development.

Education:
AI-powered tutoring systems personalize learning experiences, identify student weaknesses, and provide targeted
feedback. Tools like Duolingo use AI to optimize language learning.

Entertainment:
Streaming services like Netflix and Spotify use AI for content recommendation. AI is also used in video game
development for creating intelligent non-player characters (NPCs).

Manufacturing:
Predictive maintenance uses AI to forecast equipment failures before they occur, reducing downtime and costs.
Computer vision systems inspect products for defects with superhuman accuracy.
""",
    "Ethics and Challenges in AI": """
As AI becomes more powerful and pervasive, ethical considerations and challenges become increasingly important.

Bias and Fairness:
AI systems can inherit and amplify biases present in training data. Facial recognition systems have shown
higher error rates for women and people of color. Hiring algorithms have demonstrated gender bias. Addressing
bias requires careful data curation, algorithm design, and ongoing monitoring.

Privacy and Surveillance:
AI-powered surveillance systems raise serious privacy concerns. Facial recognition in public spaces, predictive
policing, and social credit systems represent potential threats to civil liberties.

Job Displacement:
Automation driven by AI has the potential to displace millions of workers across various industries. While AI
creates new jobs, the transition may be difficult for many workers, particularly those in routine cognitive or
physical tasks.

Existential Risk:
Some AI researchers and philosophers worry about the long-term existential risks posed by advanced AI. The
concept of an "intelligence explosion" or technological singularity, where AI surpasses human intelligence and
improves itself recursively, raises concerns about humanity's ability to maintain control.

Regulation and Governance:
Governments around the world are grappling with how to regulate AI. The EU AI Act is one of the first
comprehensive AI regulatory frameworks, categorizing AI applications by risk level and imposing requirements
accordingly.

Environmental Impact:
Training large AI models requires enormous computational resources and energy. GPT-3's training was estimated
to emit as much carbon dioxide as five cars over their lifetimes. Sustainable AI development is an emerging concern.
""",
    "The Future of Artificial Intelligence": """
The future of AI is both exciting and uncertain. Several trends and developments are likely to shape the
trajectory of AI in the coming decades.

Artificial General Intelligence (AGI):
AGI refers to AI systems with general-purpose intelligence comparable to humans. While current AI systems excel
at specific tasks, they lack the broad adaptability of human intelligence. Achieving AGI remains one of the
grand challenges of AI research, with estimates ranging from decades to centuries - or never.

Multimodal AI:
Future AI systems will seamlessly process and generate text, images, audio, video, and other modalities. This
will enable more natural human-AI interaction and open new application possibilities.

AI and Scientific Discovery:
AlphaFold's breakthrough in protein structure prediction demonstrated AI's potential to accelerate scientific
discovery. AI is expected to play an increasingly important role in drug discovery, materials science, climate
research, and other scientific domains.

Human-AI Collaboration:
Rather than replacing humans, AI is likely to augment human capabilities in many domains. Tools that enhance
human creativity, decision-making, and productivity will become increasingly prevalent.

Democratization of AI:
As AI tools become more accessible and easier to use, they will empower individuals and small organizations to
leverage AI capabilities that were previously available only to large tech companies.

Neuromorphic Computing:
Inspired by the human brain, neuromorphic chips process information more efficiently than traditional computing
architectures, potentially enabling more powerful and energy-efficient AI systems.

The development of AI will require ongoing collaboration between technologists, policymakers, ethicists, and
the broader public to ensure that AI benefits humanity as a whole. The choices made today will shape the AI-powered
world of tomorrow.
"""
}

pdf = FPDF()
pdf.set_auto_page_break(auto=True, margin=15)

pdf.add_page()
pdf.set_font("Helvetica", style="B", size=24)
pdf.cell(0, 15, "Artificial Intelligence: A Comprehensive Guide", new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")
pdf.set_font("Helvetica", size=12)
pdf.cell(0, 10, "A complete overview of AI history, concepts, and future", new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")
pdf.ln(10)

for title, body in content.items():
    pdf.add_page()
    pdf.set_font("Helvetica", style="B", size=16)
    pdf.cell(0, 12, title, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(4)
    pdf.set_font("Helvetica", size=11)
    pdf.multi_cell(0, 7, body.strip())

out_path = Path(__file__).parent / "ai_guide.pdf"
pdf.output(str(out_path))
print("PDF generated: ai_guide.pdf")
