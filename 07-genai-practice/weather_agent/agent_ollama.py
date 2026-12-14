from openai import OpenAI
import requests
import json

client = OpenAI(
    api_key="ollama",
    base_url="http://localhost:11434/v1"
)

MODEL = "gemma2:2b"

def get_weather(city: str):
    url = f"https://wttr.in/{city.lower()}?format=%C+%t"
    response = requests.get(url, timeout=10)

    if response.status_code == 200:
        return f"The weather in {city} is {response.text}"

    return "Something went wrong"

available_tools = {
    "get_weather": get_weather
}

SYSTEM_PROMPT = """
    You are an expert AI Assistant that resolves user queries using chain of thought.
    You work on PLAN and OUTPUT steps.
    You need to first PLAN what needs to be done. The PLAN can be multiple steps.
    Once you think enough PLAN has been done, finally give an OUTPUT.
    You can also call a tool if required from the list of available tools.
    For every tool call, wait for the OBSERVE step which is the output from the called tool.

    Rules:
    - Strictly output one JSON object per response, nothing else.
    - Only run one step at a time.
    - Always output valid JSON.

    Output JSON Format:
    {"step": "PLAN", "content": "your reasoning here"}
    {"step": "TOOL", "tool": "tool_name", "input": "tool_input"}
    {"step": "OUTPUT", "content": "final answer here"}

    Available Tools:
    - get_weather(city: str): Takes a city name and returns current weather info.

    Example:
    User: What is the weather of Delhi?
    {"step": "PLAN", "content": "User wants weather of Delhi, I have get_weather tool"}
    {"step": "TOOL", "tool": "get_weather", "input": "delhi"}
    (after observing tool result)
    {"step": "PLAN", "content": "Got weather info, ready to give output"}
    {"step": "OUTPUT", "content": "The current weather in Delhi is 20C with cloudy skies."}
"""

message_history = [
    {"role": "system", "content": SYSTEM_PROMPT}
]

while True:
    user_query = input("👉🏻 ")
    message_history.append({"role": "user", "content": user_query})

    while True:
        response = client.chat.completions.create(
            model=MODEL,
            messages=message_history
        )

        raw_result = response.choices[0].message.content.strip()
        message_history.append({"role": "assistant", "content": raw_result})

        # Strip markdown code fences if present
        if raw_result.startswith("```"):
            raw_result = raw_result.split("```")[1]
            if raw_result.startswith("json"):
                raw_result = raw_result[4:]
            raw_result = raw_result.strip()

        done = False
        observed = False
        for line in raw_result.splitlines():
            line = line.strip()
            if not line:
                continue
            try:
                parsed = json.loads(line)
            except json.JSONDecodeError:
                continue

            step = parsed.get("step")

            if step == "PLAN":
                print("🧠", parsed.get("content"))

            elif step == "TOOL":
                tool_name = parsed.get("tool")
                tool_input = parsed.get("input")
                print(f"🛠️: {tool_name} ({tool_input})")

                tool_fn = available_tools.get(tool_name)
                tool_response = tool_fn(tool_input) if tool_fn else f"Unknown tool: {tool_name}"
                print(f"🛠️: {tool_name} ({tool_input}) = {tool_response}")

                observe = json.dumps({
                    "step": "OBSERVE",
                    "tool": tool_name,
                    "input": tool_input,
                    "output": tool_response
                })
                message_history.append({"role": "user", "content": observe})
                observed = True
                break  # one tool call per turn; resume with the observation

            elif step == "OUTPUT":
                print("🤖", parsed.get("content"))
                done = True
                break

        if done:
            break
        if not observed:
            # Only PLAN steps so far: nudge the model to keep going
            message_history.append({"role": "user", "content": "Continue."})
