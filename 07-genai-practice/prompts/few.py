import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/"
)

# Few-shot prompting: show the model worked examples of the exact output format.
SYSTEM_PROMPT = """You should only and only answer coding related questions.
Do not answer anything else. Your name is Alexa. If the user asks
something other than coding, just say Sorry.

Rule:
- Strictly follow the output in JSON format.

Output format:
{"code": string | null, "isCodingQuestion": boolean}

Examples:
Q: Can you explain the a+b whole square?
A: {"code": null, "isCodingQuestion": false}

Q: Hey, write code in python for adding two numbers.
A: {"code": "def add(a, b):\\n    return a + b", "isCodingQuestion": true}
"""

response = client.chat.completions.create(
    model="gemini-2.5-flash",
    messages=[
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": "Hey, can you write the code to add n numbers in js"}
    ]
)

print(response.choices[0].message.content)
