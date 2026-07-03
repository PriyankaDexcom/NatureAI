from dotenv import load_dotenv
from openai import OpenAI
import os

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

def create_plan(profile,curriculum,activities):

    prompt=f"""
Student

{profile}

Curriculum

{curriculum}

Activities

{activities}

Create a one month plan.

Week 1

Week 2

Week 3

Week 4

Keep it practical.
"""

    response=client.chat.completions.create(

        model="gpt-4.1-mini",

        messages=[

            {
                "role":"user",
                "content":prompt
            }

        ]

    )

    return response.choices[0].message.content