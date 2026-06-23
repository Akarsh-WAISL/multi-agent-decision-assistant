from src.core.ollama_client import call_ollama


def recommendation_agent(
    market_score,
    finance_score,
    risk_score
):

    prompt = f"""
You are a Senior Business Decision Advisor.

You have received analysis from three specialist agents.

Market Score: {market_score}/10
Finance Score: {finance_score}/10
Risk Score: {risk_score}/10

IMPORTANT:
Return ONLY valid JSON.
Do not use markdown.
Do not use code blocks.

Schema:

{{
    "recommendation": "",
    "confidence": 0,
    "reason": ""
}}

Guidelines:

confidence must be between 0 and 100

recommendation must be one of:

- Strongly Recommended
- Recommended
- Proceed With Caution
- Not Recommended

Use the three scores to make a final decision.
"""

    return call_ollama(
        model="phi3",
        prompt=prompt
    )
