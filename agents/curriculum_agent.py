from dotenv import load_dotenv
from openai import OpenAI
import os

load_dotenv()

print("Current Directory:", os.getcwd())
print("API Key:", os.getenv("OPENAI_API_KEY"))

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

def get_curriculum(grade):

    prompt = f"""
You are an elementary school curriculum expert.

Explain the curriculum for Grade {grade}.

Use simple bullet points.

Keep it short.
"""

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {
                "role":"user",
                "content":prompt
            }
        ]

    )

    return response.choices[0].message.content