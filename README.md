# Multi-Agent Decision Assistant

A polished local decision-support prototype built with Ollama and Python. The system decomposes a business question into specialized agents and produces a structured recommendation.

## Summary

- Market analysis
- Financial evaluation
- Risk assessment
- Final recommendation
- Streamlit visualization
- Local Ollama model execution

## Features

- Local LLM pipeline with Ollama
- Structured JSON agent outputs
- Sequential orchestration of specialized agents
- Simple Streamlit UI for results
- Benchmark scripts for model comparison

## Getting Started

1. Install Python 3.
2. Install dependencies:
   ```bash
   python3 -m pip install -r requirements.txt
   ```
3. Install Ollama and start the server:
   ```bash
   ollama serve
   ```
4. Run the UI:
   ```bash
   python3 -m streamlit run app.py
   ```

## Repository Layout

- `app.py` — Streamlit user interface
- `src/core/ollama_client.py` — Ollama API client
- `src/core/orchestrator.py` — multi-agent coordination
- `src/agents/` — specialized agent prompts
- `benchmark/` — model benchmark scripts
- `docs/` — supporting documentation
- `RUN.md` — command guide
- `requirements.txt` — Python dependencies
- `tests/` — example scripts for execution

## Documentation

- `RUN.md` — execution and workflow guide
- `docs/README.md` — documentation index
- `docs/architecture.md` — design and flow
- `docs/benchmark_results.md` — benchmark outcomes

## Recommended Workflow

1. Start Ollama.
2. Verify connectivity.
3. Run the orchestrator.
4. Launch the Streamlit app.

## Notes

- Keep Ollama running while using the UI.
- Run commands from the repository root.
- Use `RUN.md` for exact commands.
