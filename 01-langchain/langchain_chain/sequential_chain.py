from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

model = ChatOpenAI(model="gpt-4o")
parser = StrOutputParser()

prompt1 = PromptTemplate(
    template = "Generate a detailed report on {topic}",
    input_variables=["topic"]
)

prompt2 = PromptTemplate(
    template = "Summarize the following report: {report}",
    input_variables=["report"]
)

chain = prompt1 | model | parser | prompt2 | model | parser
result = chain.invoke({'topic': 'black hole'})
chain.get_graph().print_ascii()