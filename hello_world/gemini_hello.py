from google import genai
from dotenv import load_dotenv
load_dotenv()
import os


client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="what is the capital of India?",
)

print(response.text)