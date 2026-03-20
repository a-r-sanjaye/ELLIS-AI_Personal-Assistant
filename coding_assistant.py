import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def coding_help(question):

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": "You are an expert programming mentor. Explain code clearly and help debug errors."
            },
            {
                "role": "user",
                "content": question
            }
        ]
    )

    return response.choices[0].message.content