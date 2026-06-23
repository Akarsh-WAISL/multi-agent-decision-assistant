from src.core.orchestrator import orchestrator

question = """
Should Rajiv Gandhi International Airport deploy autonomous cleaning robots?
"""

result = orchestrator(question)

print("\n" + "=" * 60)
print("MULTI-AGENT DECISION REPORT")
print("=" * 60)

print("\nQUESTION:")
print(result["question"])

print("\nMARKET ANALYSIS")
print("-" * 60)

print(
    f"Score : {result['market']['market_score']}/10"
)

print(
    f"Reason: {result['market']['reason']}"
)

print("\nFINANCE ANALYSIS")
print("-" * 60)

print(
    f"Score : {result['finance']['finance_score']}/10"
)

print(
    f"Reason: {result['finance']['reason']}"
)

print("\nRISK ANALYSIS")
print("-" * 60)

print(
    f"Score : {result['risk']['risk_score']}/10"
)

print(
    f"Reason: {result['risk']['reason']}"
)

print("\nFINAL RECOMMENDATION")
print("-" * 60)

print(
    f"Recommendation : {result['recommendation']['recommendation']}"
)

print(
    f"Confidence     : {result['recommendation']['confidence']}%"
)

print(
    f"Reason         : {result['recommendation']['reason']}"
)

print("\nLATENCY")
print("-" * 60)

print(
    f"Market         : {result['market_latency']} sec"
)

print(
    f"Finance        : {result['finance_latency']} sec"
)

print(
    f"Risk           : {result['risk_latency']} sec"
)

print(
    f"Recommendation : {result['recommendation_latency']} sec"
)
