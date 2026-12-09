from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_core.runnables import RunnableSequence, RunnableParallel, RunnablePassthrough, RunnableLambda

load_dotenv()

def word_counter(text):
    return len(text.split())

prompt = PromptTemplate(
    template= 'Write a joke about {topic}',
    input_variables=['topic']
)

model = ChatOpenAI(model="gpt-4o-mini")
parser = StrOutputParser()

chain_gen_joke = RunnableSequence(prompt, model, parser)

parallel_chain = RunnableParallel({
    'joke': RunnablePassthrough(),
    'word_count': RunnableLambda(word_counter)
})

final_chain = RunnableSequence(chain_gen_joke, parallel_chain)

result = final_chain.invoke({'topic': 'AI'})
print(result)