from dotenv import load_dotenv
from openai import OpenAI
import os

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

def suggest_activities(interests):

    prompt = f"""
A child likes:

{interests}

Suggest

STEM

Leadership

Creativity

Sports

Volunteering

Do not suggest careers.

Use bullet points.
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