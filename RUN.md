# Run Guide

## Requirements

- Ollama installed and running locally
- Python 3 installed
- Python packages installed from `requirements.txt`
- Run commands from the repository root

## Quick Start

Change into the project folder:
```bash
cd "path/to/multi-agent-decision-assistant-professional"
```

Install dependencies:
```bash
python3 -m pip install -r requirements.txt
```

Start Ollama:
```bash
ollama serve
```

Open a second terminal and run the app:
```bash
python3 -m streamlit run app.py
```

## Recommended Workflow

Verify connectivity:
```bash
python3 tests/test_ollama.py
python3 tests/test_llama3.py
```

Run the full pipeline:
```bash
python3 tests/test_orchestrator.py
```

## Run Individual Agents

Market agent:
```bash
python3 tests/test_market.py
```

Finance agent:
```bash
python3 tests/test_finance.py
```

Risk agent:
```bash
python3 tests/test_risk.py
```

Recommendation agent:
```bash
python3 tests/test_recommendation.py
```

## Run Benchmarks

Market benchmark:
```bash
python3 benchmark/benchmark_market.py
```

Finance benchmark:
```bash
python3 benchmark/benchmark_finance.py
```

Risk benchmark:
```bash
python3 benchmark/benchmark_risk.py
```

## Notes

- Keep Ollama running while using the Streamlit UI.
- Use `python3 -m streamlit run app.py` if `streamlit` is not on your shell path.
- Run commands from the repository root.
