# AI Systems Engineering Playground

A living engineering textbook, lab manual, reference implementation, and portfolio for understanding how modern AI systems are designed, built, operated, and improved in production. Built for a controls/data engineer who already knows basic ML/DL and wants practical systems-level mastery.

The repository teaches stable engineering principles first, then implements them with practices and tools current at the time each lesson is reviewed. It is intentionally designed to evolve rather than become a frozen tutorial.

## End-state capabilities

By the end, you should be able to:

1. Explain transformer internals from embeddings through attention and generation.
2. Profile and optimize LLM inference: tokenization, prefill, decode, KV cache, batching, speculative decoding, MoE routing.
3. Deploy a local OpenAI-compatible inference endpoint with vLLM or Ollama-compatible tooling.
4. Build agentic workflows using tools, RAG, MCP servers, and an orchestration layer.
5. Understand RLHF/DPO/GRPO/rollouts/verifiers well enough to read current reasoning-model discussions.
6. Build a capstone Factory AI Engineer that can query logs, docs, simulated PLC tags, and historian-style time series.

## Course format

Each module has:

- Learning goals
- Core concepts
- Controls/data-engineering analogies
- Functional labs
- Checkpoints
- Stretch projects

The full lesson contract is in [`docs/lesson-template.md`](docs/lesson-template.md). New or substantially revised lessons must separate **Stable Concepts** from **Current State of the Industry**, include review metadata, and end with a design review and runnable evidence.

## Quick start

Returning after a break? See the [learning progress and resume point](docs/learning-progress.md).

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python labs/01_tokenization/token_inspector.py
python labs/02_attention_numpy/self_attention.py
python labs/05_kv_cache/toy_kv_cache.py
python labs/06_batching_sim/continuous_batching_sim.py
```

With the checked-in `uv` project configuration, the preferred workflow is `uv sync` followed by `uv run ...`. The older virtualenv and `requirements.txt` path remains available for portability.

## Roadmap

| Phase | Module | Build output |
|---|---|---|
| 00 | Foundations | System map, boundaries, environments, and measurements |
| 01–02 | Transformer foundations | Attention, tokenization, and generation mechanisms |
| 03–07 | Runtime systems | Inference pipeline, scheduling, serving, and routing |
| 08–10 | Context and action | RAG, MCP/tools, and bounded agent workflows |
| 11–12 | Reliability and modalities | Reasoning optimization, multimodal systems, and robotics interfaces |
| 13 | Capstone | Factory AI Engineer |

The canonical curriculum, dependencies, and sequencing live in [`docs/roadmap.md`](docs/roadmap.md). The numbered files in `modules/` are the current lesson set; the roadmap is the source of truth for what each module must produce.

## Suggested cadence

- 1–1.5 hours/day
- 5 days/week
- 16 weeks
- Weekend optional: project integration and reading

## Deliverables included

- `modules/`: detailed roadmap by module
- `labs/`: runnable exercises
- `lessons/html/`: visual lesson pages
- `slides/`: visual overview deck
- `projects/`: final project scaffolds

## Projects

- [`Industrial RAG`](projects/industrial_rag/README.md): evidence-grounded retrieval over manuals, logs, and historian-style events.
- [`Industrial Edge Framework`](projects/industrial_edge_framework/README.md): a safety-conscious edge architecture for plant connectivity, local inference, buffering, observability, and cloud synchronization.
- [`Factory AI Engineer`](projects/capstone_factory_ai_engineer/README.md): the integrated capstone.

## Governance

- [`docs/architecture.md`](docs/architecture.md): target platform and curriculum architecture.
- [`docs/lesson-template.md`](docs/lesson-template.md): required lesson and lab standard.
- [`docs/research-policy.md`](docs/research-policy.md): source priority, claims, and review rules.
- [`docs/adr/README.md`](docs/adr/README.md): architecture decision record process.
- [`docs/weekly-cadence.md`](docs/weekly-cadence.md): the repeatable learning and shipping loop.

## Current review baseline

**Last reviewed:** September 2026
**Technology snapshot:** current implementation guidance is reviewed separately from timeless concepts.
**Maturity:** curriculum and labs are active; production deployment claims require project-specific validation.
