import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

# Python function
def multiply(a: float, b: float) -> float:
    return a * b

# Give the function to Gemini as a tool
tools = [
    multiply
]

response = client.models.generate_content(
    model="YOUR_AVAILABLE_GEMINI_MODEL",
    contents="What is 250 multiplied by 45?",
    config=types.GenerateContentConfig(
        tools=tools
    )
)

print(response.text)