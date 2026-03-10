import os
from openai import OpenAI
from dotenv import load_dotenv
from prompts import SYSTEM_PROMPT

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def build_user_prompt(document_text: str) -> str:
    return f"""
Analiza el siguiente documento y entrega el resultado en español.

DOCUMENTO:
\"\"\"
{document_text}
\"\"\"
"""


def analyze_document(document_text: str, model: str = "gpt-4.1-mini") -> str:
    # Recorte simple para evitar enviar texto excesivo en el MVP
    max_chars = 30000
    safe_text = document_text[:max_chars]

    response = client.responses.create(
        model=model,
        instructions=SYSTEM_PROMPT,
        input=build_user_prompt(safe_text),
    )

    return response.output_text