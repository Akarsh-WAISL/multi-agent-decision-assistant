from src.core.ollama_client import call_ollama


def finance_agent(question: str):

    prompt = f"""
You are a Finance Analysis Agent.

Your job is to evaluate financial viability.

IMPORTANT:
Return ONLY valid JSON.
Do not use markdown.
Do not use code blocks.

finance_score must be between 0 and 10.

Scoring:
0 = financially not viable
5 = uncertain
10 = highly beneficial

Schema:

{{
    "finance_score": 0,
    "reason": ""
}}

Question:
{question}
"""

    return call_ollama(
        model="phi3",
        prompt=prompt
    )
