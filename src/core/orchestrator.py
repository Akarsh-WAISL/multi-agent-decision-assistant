import json

from src.agents.market_agent import market_agent
from src.agents.finance_agent import finance_agent
from src.agents.risk_agent import risk_agent
from src.agents.recommendation_agent import recommendation_agent


def extract_json(response_text):

    response_text = response_text.replace("```json", "")
    response_text = response_text.replace("```", "")
    response_text = response_text.strip()

    try:
        return json.loads(response_text)

    except Exception:

        return {
            "error": "Failed to parse JSON",
            "raw_response": response_text
        }


def orchestrator(question: str):

    print("\nRunning Market Agent...")
    market_result = market_agent(question)

    print("Running Finance Agent...")
    finance_result = finance_agent(question)

    print("Running Risk Agent...")
    risk_result = risk_agent(question)

    market_json = extract_json(
        market_result["response"]
    )

    finance_json = extract_json(
        finance_result["response"]
    )

    risk_json = extract_json(
        risk_result["response"]
    )

    market_score = market_json.get(
        "market_score",
        0
    )

    finance_score = finance_json.get(
        "finance_score",
        0
    )

    risk_score = risk_json.get(
        "risk_score",
        0
    )

    print("Running Recommendation Agent...")

    recommendation_result = recommendation_agent(
        market_score,
        finance_score,
        risk_score
    )

    recommendation_json = extract_json(
        recommendation_result["response"]
    )

    total_tokens = (
        market_result["total_tokens"]
        + finance_result["total_tokens"]
        + risk_result["total_tokens"]
        + recommendation_result["total_tokens"]
    )

    return {

        "question": question.strip(),

        "market": market_json,

        "finance": finance_json,

        "risk": risk_json,

        "recommendation": recommendation_json,

        "market_latency":
            market_result["latency"],

        "finance_latency":
            finance_result["latency"],

        "risk_latency":
            risk_result["latency"],

        "recommendation_latency":
            recommendation_result["latency"],

        "total_tokens":
            total_tokens
    }

    print("Running Recommendation Agent...")

    recommendation_result = recommendation_agent(
        market_score,
        finance_score,
        risk_score
    )

    recommendation_json = extract_json(
        recommendation_result["response"]
    )

    return {

        "question": question.strip(),

        "market": market_json,

        "finance": finance_json,

        "risk": risk_json,

        "recommendation": recommendation_json,

        "market_latency":
            market_result["latency"],

        "finance_latency":
            finance_result["latency"],

        "risk_latency":
            risk_result["latency"],

        "recommendation_latency":
            recommendation_result["latency"]

    }
