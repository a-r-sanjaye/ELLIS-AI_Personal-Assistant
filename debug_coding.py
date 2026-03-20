import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

model = "llama3-70b-8192"

print(f"Testing model: {model}")

try:
    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "user", "content": "Write a hello world in python"}
        ]
    )
    print("Success!")
    print(response.choices[0].message.content)
except Exception as e:
    print(f"Error: {e}")
