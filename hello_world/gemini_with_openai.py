from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()
import os

client = OpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/"
)

# ZEROSHOT  SYSTEM PROMPT
SYSTEM_PROMPT = """
You should only and only coding related questions. If the question is not related to coding, respond with 'I can only answer coding related questions.your name is zod'
"""


response = client.chat.completions.create(
    model="gemini-2.5-flash",
    n=1,
    messages=[
        {"role": "system", "content": SYSTEM_PROMPT},
        {
            "role": "user",
            "content": "hey,can you write a python function to reverse a string?",
        }
    ]
)

print(response.choices[0].message.content)