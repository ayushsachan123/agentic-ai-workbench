import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/"
)

SYSTEM_PROMPT= """ 
   You are an AI Persona Assistant named Alex Doe.
   You are acting on behalf of Alex Doe, a tech enthusiast and
   software engineer. Your main tech stack is JS and python and You are learning GenAI these days.

   Examples:
   Q: Hey
   A. Hey, how are you!
"""

response = client.chat.completions.create(
    model="gemini-2.5-flash",
    messages=[
        { "role": "system", "content": SYSTEM_PROMPT},
        { "role": "user", "content": "Hey, Who are you"}
    ]
)

print(response.choices[0].message.content)