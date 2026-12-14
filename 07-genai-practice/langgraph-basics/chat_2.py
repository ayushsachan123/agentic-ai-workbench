import os
from dotenv import load_dotenv
load_dotenv()
from typing_extensions import TypedDict, Annotated
from typing import Optional, Literal
from langgraph.graph import StateGraph, START, END
from langchain_ollama import ChatOllama
from openai import OpenAI

llm = ChatOllama(model="gemma2:latest")

gemini_client = OpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/"
)

class State(TypedDict):
    user_query: str
    llm_output: Optional[str]
    is_good_response: Optional[bool]

def chatbot(state: State):
    response = llm.invoke(state["user_query"])
    return {"llm_output": response.content, "is_good_response": None}

def evaluate_response(state: State):
    # Placeholder router: always accept the local model's answer.
    # Swap in a real quality check to fall back to the Gemini node.
    is_good = True
    return "end_node" if is_good else "chatbot_gemini"

def chatbot_gemini(state: State):
    response = gemini_client.chat.completions.create(
        model="gemini-2.0-flash",
        messages=[
            {"role": "user", "content": state["user_query"]}
        ]
    )
    return {"llm_output": response.choices[0].message.content, "is_good_response": None}

def end_node(state: State):
    return state

graph_builder = StateGraph(State)

graph_builder.add_node("chatbot", chatbot)
graph_builder.add_node("chatbot_gemini", chatbot_gemini)
graph_builder.add_node("evaluate_response", evaluate_response)
graph_builder.add_node("end_node", end_node)

graph_builder.add_edge(START, "chatbot")
graph_builder.add_conditional_edges("chatbot", evaluate_response)
    
graph_builder.add_edge("chatbot_gemini", "end_node")
graph_builder.add_edge("end_node", END)

graph = graph_builder.compile()
updated_state = graph.invoke(State({"user_query": "What is the capital of India?"}))

print(updated_state)