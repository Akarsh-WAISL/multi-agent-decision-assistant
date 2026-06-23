from src.core.ollama_client import call_ollama


def market_agent(question: str):

    prompt = f"""
You are a Market Analysis Agent.

Your job is to evaluate market demand and adoption.

IMPORTANT:
Return ONLY valid JSON.
Do not use markdown.
Do not use code blocks.

market_score must be between 0 and 10.

Scoring:
0 = no market demand
5 = uncertain
10 = very strong demand

Schema:

{{
    "market_score": 0,
    "reason": ""
}}

Question:
{question}
"""

    return call_ollama(
        model="phi3",
        prompt=prompt
    )
