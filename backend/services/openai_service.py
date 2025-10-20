# services/openai_service.py
# Realistic OpenAI integration (synchronous). Ensure you set OPENAI_API_KEY env var.
import os
from typing import Optional
try:
    import openai
except Exception as e:
    openai = None

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
if openai and OPENAI_API_KEY:
    openai.api_key = OPENAI_API_KEY

def summarize_financials(text: str, model: str = "gpt-4o-mini") -> str:
    """Return a short summary of financial text using OpenAI.
    This function will return a mock string if the openai package or API key is missing.
    """
    if not openai or not OPENAI_API_KEY:
        return "Mock summary (OpenAI not configured): " + (text[:200] + "...") if text else "No input"

    prompt = f"Summarize the following financial metrics and provide one-line insight and a recommended action:\n\n{text}"
    try:
        resp = openai.ChatCompletion.create(
            model=model,
            messages=[{"role":"user","content":prompt}],
            max_tokens=300,
            temperature=0.2,
        )
        # Extract assistant message
        choice = resp.choices[0].message.content if getattr(resp, 'choices', None) else str(resp)
        return choice.strip()
    except Exception as e:
        return f"OpenAI request failed: {e}"
