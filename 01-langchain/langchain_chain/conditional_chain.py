from langchain_openai import ChatOpenAI
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser, StrOutputParser
from langchain_core.runnables import RunnableBranch, RunnableLambda
from pydantic import BaseModel, Field
from typing import Literal

load_dotenv()

# Model 1 -> OpenAI
model1 = ChatOpenAI(model="gpt-4o")

# Model 2 -> HuggingFace (hosted Inference API)
llm = HuggingFaceEndpoint(
    repo_id="meta-llama/Llama-3.1-8B-Instruct",
    task="text-generation",
)
model2 = ChatHuggingFace(llm=llm)

class Feedback(BaseModel):
    sentiment: Literal['positive', 'negative'] = Field(description = 'Give the sentiment of the feedback')

parser = PydanticOutputParser(pydantic_object=Feedback)
str_parser = StrOutputParser()

prompt1 = PromptTemplate(
    template= "Classify the sentiment of the following feedback text into positive, negative:\n{feedback} \n {format_instruction}",
    input_variables=["feedback"],
    partial_variables={'format_instruction': parser.get_format_instructions()}
)

classifyChain = prompt1 | model1 | parser

prompt2 = PromptTemplate(
    template = 'Write an appropriate response to this positive feedback \n {feedback}',
    input_variables=['feedback']
)

prompt3 = PromptTemplate(
    template = 'Write an appropriate response to this negative feedback \n {feedback}',
    input_variables=['feedback']
)

branch_chain = RunnableBranch(
    (lambda x: x.sentiment == 'positive', prompt2 | model2 | str_parser),
    (lambda x: x.sentiment == 'negative', prompt3 | model2 | str_parser),
    RunnableLambda(lambda x: "Could not find sentiment")
)

chain = classifyChain | branch_chain

print(chain.invoke({'feedback': 'This is a beautiful phone'}))