import sys
import os

sys.path.append(
    os.path.abspath(
        os.path.join(
            os.path.dirname(__file__),
            ".."
        )
    )
)

from src.core.ollama_client import call_ollama

PROMPT = """
You are a Finance Analysis Agent.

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

{
    "finance_score": 0,
    "reason": ""
}

Question:
Should Rajiv Gandhi International Airport deploy autonomous cleaning robots?
"""


def benchmark():

    print("\n" + "=" * 70)
    print("FINANCE AGENT BENCHMARK")
    print("=" * 70)

    for model in ["phi3", "llama3"]:

        result = call_ollama(
            model=model,
            prompt=PROMPT
        )

        print("\n")
        print("=" * 70)
        print(f"MODEL: {model.upper()}")
        print("=" * 70)

        print(f"\nLatency: {result['latency']} sec")

        print("\nResponse:")
        print(result["response"])


if __name__ == "__main__":
    benchmark()
