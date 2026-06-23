from src.agents.recommendation_agent import recommendation_agent

result = recommendation_agent(
    market_score=7,
    finance_score=7,
    risk_score=4
)

print(result)
