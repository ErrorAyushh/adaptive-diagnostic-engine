import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def generate_study_plan(topics_missed, difficulty, accuracy):

    prompt = f"""
A student completed an adaptive GRE diagnostic test.

Topics missed: {topics_missed}

Highest difficulty reached: {difficulty}

Accuracy per topic: {accuracy}

Generate a structured 3-step study plan to help the student improve.
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.7
    )

    return response.choices[0].message.content