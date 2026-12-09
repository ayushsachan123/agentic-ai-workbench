from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser

# Load environment variables from .env file
load_dotenv()

model = ChatOpenAI(model="gpt-4o")
parser = JsonOutputParser()

# 1st prompt -> detailed report
template = PromptTemplate(
    template="Give me the name, age and city of the fictional person \n {format_instructions}",
    input_variables=[],
    partial_variables={'format_instructions': parser.get_format_instructions()}
)

chain = template | model | parser
result = chain.invoke({})
print(result)
