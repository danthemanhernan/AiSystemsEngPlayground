# AI Systems Engineering Course

A hands-on roadmap for understanding how modern AI systems are trained, served, routed, optimized, and used in production. Built for a controls/data engineer who already knows basic ML/DL and wants practical systems-level mastery.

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

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python labs/01_tokenization/token_inspector.py
python labs/02_attention_numpy/self_attention.py
python labs/05_kv_cache/toy_kv_cache.py
python labs/06_batching_sim/continuous_batching_sim.py
```

## Roadmap

| Phase | Module | Build output |
|---|---|---|
| 0 | Environment + mental model | Repo, Python env, GPU/cloud notes |
| 1 | Transformer internals | NumPy attention + tiny transformer |
| 2 | LLM inference | Token/prefill/decode/KV/cache visualizations |
| 3 | Inference scheduling | Continuous batching + queueing simulator |
| 4 | Production serving | Local OpenAI-compatible inference endpoint |
| 5 | Model routing | Nexus-style router with cost/latency/quality policy |
| 6 | RAG + embeddings | Factory-doc Q&A over manuals/logs |
| 7 | MCP + tools | Your own MCP server for historian/tags/docs |
| 8 | Agents | Troubleshooting agent with tools and memory |
| 9 | RL for reasoning | Verifier/reward loop and toy RL fine-tuning concepts |
| 10 | Multimodal + robotics | Gauge/HMI screenshot reasoning + robot policy overview |
| 11 | Capstone | Factory AI Engineer |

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
