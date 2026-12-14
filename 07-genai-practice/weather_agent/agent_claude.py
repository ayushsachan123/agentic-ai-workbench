from dotenv import load_dotenv
import anthropic
import requests
import json

load_dotenv()

client = anthropic.Anthropic()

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
    You're an expert AI Assistant in resolving user queries using chain of thought.
    You work on START, PLAN and OUTPUT steps.
    You need to first PLAN what needs to be done. The PLAN can be multiple steps.
    Once you think enough PLAN has been done, finally you can give an OUTPUT.
    You can also call a tool if required from the list of available tools.
    For every tool call wait for the OBSERVE step which is the output from the called tool.

    Rules:
    - Strictly follow the given JSON output format.
    - Only run one step at a time.
    - The sequence of steps is START, PLAN (multiple times), TOOL, OBSERVE, and finally OUTPUT.

    Output JSON Format:
    { "step": "START" | "PLAN" | "OUTPUT" | "TOOL", "content": "string", "tool": "string", "input": "string" }

    Available Tools:
    - get_weather(city: str): Takes city name as input and returns weather info about the city.

    Example:
    START: What is the weather of Delhi?
    PLAN: {"step": "PLAN", "content": "User wants weather of Delhi"}
    PLAN: {"step": "PLAN", "content": "I have get_weather tool available"}
    TOOL: {"step": "TOOL", "tool": "get_weather", "input": "delhi"}
    OBSERVE: {"step": "OBSERVE", "tool": "get_weather", "output": "The weather in delhi is Cloudy 20°C"}
    PLAN: {"step": "PLAN", "content": "Got the weather info, will now give output"}
    OUTPUT: {"step": "OUTPUT", "content": "The current weather in Delhi is 20°C with cloudy skies."}
"""

message_history = []

while True:
    user_query = input("👉🏻 ")
    message_history.append({"role": "user", "content": user_query})

    while True:
        response = client.messages.create(
            model="claude-haiku-4-5-20251001",
            max_tokens=1024,
            system=SYSTEM_PROMPT,
            messages=message_history
        )

        raw_result = response.content[0].text
        message_history.append({"role": "assistant", "content": raw_result})

        # Parse each JSON line from the response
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
            # Only PLAN steps so far: the history must end on a user turn
            message_history.append({"role": "user", "content": "Continue."})
