from src.core.ollama_client import call_ollama


def risk_agent(question: str):

    prompt = f"""
You are a Risk Analysis Agent.

Your job is to evaluate operational risk.

IMPORTANT:
Return ONLY valid JSON.
Do not use markdown.
Do not use code blocks.

risk_score must be between 0 and 10.

Scoring:
0 = extremely risky
5 = moderate risk
10 = low risk / safe

Schema:

{{
    "risk_score": 0,
    "reason": ""
}}

Question:
{question}
"""

    return call_ollama(
        model="llama3",
        prompt=prompt
    )