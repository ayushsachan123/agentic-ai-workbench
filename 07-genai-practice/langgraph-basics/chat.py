from typing_extensions import TypedDict, Annotated
from langgraph.graph.message import add_messages
from langgraph.graph import StateGraph, START, END
from langchain_ollama import ChatOllama

llm = ChatOllama(model="gemma2:latest")

class State(TypedDict):
    messages: Annotated[list, add_messages]


def chatbot(state: State):
    response = llm.invoke(state["messages"])
    return {"messages": [response]}

def sample_chat(state: State):
    return {"messages": ["This is a sample chat."]}

graph_builder = StateGraph(State)
graph_builder.add_node("chatbot", chatbot)
graph_builder.add_node("sample_chat", sample_chat)

graph_builder.add_edge(START, "chatbot")
graph_builder.add_edge("chatbot", "sample_chat")
graph_builder.add_edge("sample_chat", END)

graph = graph_builder.compile()

updated_state = graph.invoke(State({"messages": ["Hello, how are you?"]}))

print(updated_state)