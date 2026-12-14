import os
from dotenv import load_dotenv
from openai import OpenAI
import json

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/"
)

SYSTEM_PROMPT= """ 
 You are an expert AI assistant in resolving user queries using chain of thought.
 You work on START, PLAN and OUTPUT steps.
 You need to first PLAN what needs to be done. The PLAN can be in multiple steps.
 Once you think enough PLAN has been done, finally you can give OUTPUT.

 RULES:
 - Strictly follow the given JSON output format.
 - Only run one step at a time.
 - The sequesnce of steps is START (where user gives an input), PLAN (That can be 
 multiple times) and finally OUTPUT (which is going to the displayed to the user).

 Output JSON format:
 {"step": "START" | "PLAN" | "OUTPUT", "content": "string" }

 Example:
 START: Hey, Can you solve 2+3*5/10
 PLAN: {"step": "PLAN", "content": "Seems like user is interested in maths problem"}
 PLAN: {"step": "PLAN", "content": "looking at the problem, we should solve this using BODMAS method"}
 PLAN: {"step": "PLAN", "content": "Yes, The BODMAS is correct thing to be done here"}
 PLAN: {"step": "PLAN", "content": "first we must multiply 3*5 which is 15"}
 PLAN: {"step": "PLAN", "content": "Now the new equation is 2 + 15 / 10"}
 PLAN: {"step": "PLAN", "content": "We must perform divide that is 15 / 10 = 1.5"}
 PLAN: {"step": "PLAN", "content": "Now the new equation is 2 + 1.5"}
 PLAN: {"step": "PLAN", "content": "Now finally lets perform the add 3.5"}
 PLAN: {"step": "PLAN", "content": "Great, we have solved and finally left with 3.5 as ans"}
 OUTPUT: {"step": "OUTPUT", "content": "3.5"}

"""

message_history = [
    { "role": "system", "content": SYSTEM_PROMPT},
]

print("\n\n\n")

user_query = input(" ")
message_history.append({"role": "user", "content": user_query})
while True:
    response = client.chat.completions.create(
        model="gemini-2.5-flash-lite",
        response_format={"type": "json_object"},
        messages=message_history

    )

    raw_result = response.choices[0].message.content.strip()
    # Strip markdown code fences if model wraps output in them
    if raw_result.startswith("```"):
        raw_result = raw_result.split("```")[1]
        if raw_result.startswith("json"):
            raw_result = raw_result[4:]
        raw_result = raw_result.strip()
    message_history.append({"role": "assistant", "content": raw_result})

    # Model may return multiple JSON objects (one per line) despite instructions
    done = False
    for line in raw_result.splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            parsed_result = json.loads(line)
        except json.JSONDecodeError:
            continue  # skip plain text lines
        step = parsed_result.get("step")
        content = parsed_result.get("content")

        if step == "START":
            print("Start:", content)
        elif step == "PLAN":
            print("Thinking:", content)
        elif step == "OUTPUT":
            print("Output:", content)
            done = True
            break

    if done:
        break
    

print("\n\n\n")