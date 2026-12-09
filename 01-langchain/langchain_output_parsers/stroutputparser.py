from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate

# Load environment variables from .env file
load_dotenv()

model = ChatOpenAI(model="gpt-4o")

# 1st prompt -> detailed report
template1 = PromptTemplate(
    template="Write a detailed report on {topic}",
    input_variables=["topic"]
)

# 2nd prompt -> summary of the report
template2 = PromptTemplate(
    template = "Write a 5 line summary on the following text. \n {text}",
    input_variables=["text"]
)

prompt1 = template1.invoke({'topic': 'black hole'})
result = model.invoke(prompt1)

prompt2 = template2.invoke({'text': result.content})
summary = model.invoke(prompt2)
print("Detailed Report:\n", result.content)
print("\nSummary:\n", summary.content)