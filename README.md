# ksh-agent

> Working title. Status: **planning (M0)** — no application code yet.

A Hungarian-language agentic data analyst over official KSH statistics on
**prices** and **housing**. Ask a question in Hungarian — *"Hány havi nettó
átlagkeresetbe került 1 m² lakás régiónként 2024-ben?"* — and the agent finds
the right KSH tables, runs analysis code on a local data snapshot, verifies the
result and answers with numbers, method, sources and caveats.

**Design rule #1: the LLM never writes a number.** Every figure in an answer
comes from executed code and passes a numeric grounding check
([ADR-0001](docs/adr/0001-numbers-come-from-code.md)).

## Why

KSH data answers many everyday questions, but finding, cleaning and combining
the right tables takes an analyst 30–90 minutes. General chatbots answer
instantly but often with plausible, wrong figures. This project aims for both:
fast *and* verifiable.

## Project documents

- Vision and scope: [docs/01-vision.md](docs/01-vision.md)
- Architecture: [docs/04-architecture.md](docs/04-architecture.md)
- Evaluation plan: [docs/05-evaluation.md](docs/05-evaluation.md)
- Roadmap: [docs/06-roadmap.md](docs/06-roadmap.md)

## Data

Source: Hungarian Central Statistical Office (KSH), STADAT tables. See
[docs/03-data-sources.md](docs/03-data-sources.md) and the KSH terms of use.

## Results

Will be filled in from real eval runs (see the evaluation plan).
