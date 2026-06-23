from typing import TypedDict

from langgraph.graph import StateGraph, END

from src.core.orchestrator import extract_json
from src.agents.market_agent import market_agent
from src.agents.finance_agent import finance_agent
from src.agents.risk_agent import risk_agent
from src.agents.recommendation_agent import recommendation_agent


class AgentState(TypedDict):
    question: str
    route: str

    market: dict
    finance: dict
    risk: dict
    recommendation: dict

    market_latency: float
    finance_latency: float
    risk_latency: float
    recommendation_latency: float

    market_tokens: int
    finance_tokens: int
    risk_tokens: int
    recommendation_tokens: int


def router_node(state):

    question = state["question"].lower()

    business_keywords = [
        "should",
        "deploy",
        "implement",
        "invest",
        "expand",
        "buy",
        "launch",
        "adopt"
    ]

    if any(keyword in question for keyword in business_keywords):
        state["route"] = "business"
    else:
        state["route"] = "general"

    return state


def route_decision(state):
    return state["route"]


def market_node(state):

    result = market_agent(
        state["question"]
    )

    state["market"] = extract_json(
        result["response"]
    )

    state["market_latency"] = result["latency"]

    state["market_tokens"] = result.get(
        "total_tokens",
        0
    )

    return state


def finance_node(state):

    result = finance_agent(
        state["question"]
    )

    state["finance"] = extract_json(
        result["response"]
    )

    state["finance_latency"] = result["latency"]

    state["finance_tokens"] = result.get(
        "total_tokens",
        0
    )

    return state


def risk_node(state):

    result = risk_agent(
        state["question"]
    )

    state["risk"] = extract_json(
        result["response"]
    )

    state["risk_latency"] = result["latency"]

    state["risk_tokens"] = result.get(
        "total_tokens",
        0
    )

    return state


def recommendation_node(state):

    market_score = state["market"].get(
        "market_score",
        0
    )

    finance_score = state["finance"].get(
        "finance_score",
        0
    )

    risk_score = state["risk"].get(
        "risk_score",
        0
    )

    result = recommendation_agent(
        market_score,
        finance_score,
        risk_score
    )

    state["recommendation"] = extract_json(
        result["response"]
    )

    state["recommendation_latency"] = result["latency"]

    state["recommendation_tokens"] = result.get(
        "total_tokens",
        0
    )

    return state


graph = StateGraph(AgentState)

graph.add_node("router", router_node)
graph.add_node("market", market_node)
graph.add_node("finance", finance_node)
graph.add_node("risk", risk_node)
graph.add_node("recommendation", recommendation_node)

graph.set_entry_point("router")

graph.add_conditional_edges(
    "router",
    route_decision,
    {
        "business": "market",
        "general": END
    }
)

graph.add_edge("market", "finance")
graph.add_edge("finance", "risk")
graph.add_edge("risk", "recommendation")
graph.add_edge("recommendation", END)

langgraph_app = graph.compile()


def langgraph_orchestrator(question):

    result = langgraph_app.invoke(
        {
            "question": question
        }
    )

    total_tokens = (
        result.get("market_tokens", 0)
        + result.get("finance_tokens", 0)
        + result.get("risk_tokens", 0)
        + result.get("recommendation_tokens", 0)
    )

    return {
        "question": question,

        "route": result.get(
            "route",
            "unknown"
        ),

        "market": result.get(
            "market",
            {}
        ),

        "finance": result.get(
            "finance",
            {}
        ),

        "risk": result.get(
            "risk",
            {}
        ),

        "recommendation": result.get(
            "recommendation",
            {}
        ),

        "market_latency": result.get(
            "market_latency",
            0
        ),

        "finance_latency": result.get(
            "finance_latency",
            0
        ),

        "risk_latency": result.get(
            "risk_latency",
            0
        ),

        "recommendation_latency": result.get(
            "recommendation_latency",
            0
        ),

        "total_tokens": total_tokens
    }