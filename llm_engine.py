import ollama
from prompts import SYSTEM_PROMPT

MODEL = "llama3.1"

def ask_llm(profile: dict) -> str:
    prompt = f"""
{SYSTEM_PROMPT}

DATASET PROFILE:
{profile}
"""
    response = ollama.chat(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}]
    )
    return response["message"]["content"]