from typing_extensions import TypedDict, Annotated
from langgraph.graph.message import add_messages
from langgraph.graph import StateGraph, START, END
from langchain_ollama import ChatOllama
from langgraph.checkpoint.mongodb import MongoDBSaver

llm = ChatOllama(model="gemma2:2b")

class State(TypedDict):
    messages: Annotated[list, add_messages]


def chatbot(state: State):
    response = llm.invoke(state["messages"])
    return {"messages": [response]}


graph_builder = StateGraph(State)
graph_builder.add_node("chatbot", chatbot)

graph_builder.add_edge(START, "chatbot")
graph_builder.add_edge("chatbot", END)

# graph = graph_builder.compile()

MONGODB_URI = "mongodb://localhost:27017"
DB_NAME = "chatbot_db"

def compile_graph_with_checkpoint(checkpointer):
    return graph_builder.compile(checkpointer=checkpointer)

with MongoDBSaver.from_conn_string(MONGODB_URI, DB_NAME) as checkpointer:
     graph_with_checkpointer = compile_graph_with_checkpoint(checkpointer)
     config = {"configurable": {"thread_id": "demo-user"}}
     for chunk in graph_with_checkpointer.stream(State({"messages": ["What am I learning?"]}), config=config, stream_mode="values"):
         chunk["messages"][-1].pretty_print()
