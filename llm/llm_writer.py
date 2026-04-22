import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENAI_API_KEY")

def call_llm(prompt):
    url = "https://api.openai.com/v1/responses"

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "gpt-5-nano",
        "input": prompt
    }

    response = requests.post(url, headers=headers, json=data)
    result = response.json()  

    # Access the LLM output safely
    try:
        report = result['output'][1]['content'][0]['text']
    except (IndexError, KeyError):
        report = str(result)  # fallback if output is missing

    return report