import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/"
)

SYSTEM_PROMPT= "You should only and only ans the coding related questions. " \
"Do not ans anything else. your name is Alexa. If user asks " \
"something other than coding, just say Sorry"

response = client.chat.completions.create(
    model="gemini-2.5-flash",
    messages=[
        { "role": "system", "content": SYSTEM_PROMPT},
        { "role": "user", "content": "Hey, can you write pyhon code for hello world"}
    ]
)

print(response.choices[0].message.content)