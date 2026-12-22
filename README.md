# ksh-agent

> Working title. Status: **planning (M0)** — no application code yet.

A Hungarian-language agentic data analyst over official KSH statistics on
**prices** and **housing**. Ask a question in Hungarian — *"Hány havi nettó
átlagkeresetbe került 1 m² lakás régiónként 2024-ben?"* — and the agent finds
the right KSH tables, runs analysis code on a local data snapshot, verifies the
result and answers with numbers, method, sources and caveats.

**Design rule #1: the LLM never writes a number.** Every figure in an answer
comes from executed code and passes a numeric grounding check.

## Why

KSH data answers many everyday questions, but finding, cleaning and combining
the right tables takes an analyst 30–90 minutes. General chatbots answer
instantly but often with plausible, wrong figures. This project aims for both:
fast *and* verifiable.

## Development

Requires [uv](https://docs.astral.sh/uv/) 0.13 (0.13.7 or newer). It installs
Python 3.11 if needed.

```
uv sync --locked
uv run pre-commit install
```

Run the checks (the same ones run in CI on Windows and Linux):

```
uv run --locked ruff check .
uv run --locked ruff format --check .
uv run --locked mypy
uv run --locked pytest
```

The tests run offline and need no API keys.

## Data

Source: Hungarian Central Statistical Office (KSH), STADAT tables,
used under the KSH terms of use.

## Results

Will be filled in from real eval runs.
