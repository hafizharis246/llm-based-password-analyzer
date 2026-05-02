import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def evaluate_password_llm(password):
    prompt = f"""
    Evaluate the strength of this password: {password}

    Provide:
    1. Strength (Weak, Medium, Strong)
    2. Reason
    3. Suggestions to improve
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content


