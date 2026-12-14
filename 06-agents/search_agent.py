from langchain_openai import ChatOpenAI
from langchain_community.tools import DuckDuckGoSearchRun
from langchain.agents import create_agent
from dotenv import load_dotenv

load_dotenv()

search_tool = DuckDuckGoSearchRun()
llm = ChatOpenAI(model="gpt-4o-mini")

agent_executor = create_agent(
    model=llm,
    tools=[search_tool],
)

for chunk in agent_executor.stream(
    {"messages": [{"role": "user", "content": "3 Ways to reach goa from delhi"}]},
    stream_mode="updates"
):
    for node, update in chunk.items():
        for msg in update["messages"]:
            if hasattr(msg, "tool_calls") and msg.tool_calls:
                for tc in msg.tool_calls:
                    print(f"[Calling Tool] {tc['name']} -> {tc['args']}")
            elif hasattr(msg, "tool_call_id"):
                print(f"[Tool Result] {msg.content[:150]}...")
            elif msg.content:
                print(f"\n[Final Answer]\n{msg.content}")
