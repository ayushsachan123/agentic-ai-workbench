from langchain_openai import ChatOpenAI
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel

load_dotenv()

# Model 1 -> OpenAI
model1 = ChatOpenAI(model="gpt-4o")

# Model 2 -> HuggingFace (hosted Inference API)
llm = HuggingFaceEndpoint(
    repo_id="meta-llama/Llama-3.1-8B-Instruct",
    task="text-generation",
)
model2 = ChatHuggingFace(llm=llm)

parser = StrOutputParser()

prompt1 = PromptTemplate(
    template="Generate short and simple notes from the following text:\n{text}",
    input_variables=["text"],
)

prompt2 = PromptTemplate(
    template="Generate 5 short question-answers from the following text:\n{text}",
    input_variables=["text"],
)

prompt3 = PromptTemplate(
    template="Merge the provided notes and quiz into a single document.\nNotes:\n{notes}\nQuiz:\n{quiz}",
    input_variables=["notes", "quiz"],
)

# Run the two chains in parallel, then merge their outputs
parallel_chain = RunnableParallel(
    {
        "notes": prompt1 | model1 | parser,
        "quiz": prompt2 | model2 | parser,
    }
)

merge_chain = prompt3 | model1 | parser

chain = parallel_chain | merge_chain

text = """
A black hole is a region of spacetime where gravity is so strong that nothing,
not even light, can escape from it. The boundary of no escape is called the
event horizon. Black holes form when massive stars collapse at the end of their
life cycle. Supermassive black holes sit at the centers of most galaxies.
"""

result = chain.invoke({"text": text})

print(result)

chain.get_graph().print_ascii()
