from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, ToolMessage

load_dotenv()

@tool
def multiply(a: int,b: int) -> int:
    """Given 2 numbers a and b this tool returns their product"""
    return a*b

llm = ChatOpenAI(model="gpt-4o-mini")

llm_with_tools = llm.bind_tools([multiply])

query = HumanMessage('Can you multiply 3 with 1000')
messages = [query]

result = llm_with_tools.invoke(messages)
messages.append(result)

tool_result = multiply.invoke(result.tool_calls[0]['args'])
messages.append(ToolMessage(content=str(tool_result), tool_call_id=result.tool_calls[0]['id']))

result = llm_with_tools.invoke(messages)

print(result.content)