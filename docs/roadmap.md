# Curriculum roadmap

## Mission

Build production judgment by constructing a complete AI platform in progressively harder slices. Every module answers: why does this exist, how does it work, how do we build it, how is it operated, and what tradeoffs does it create?

## Learning sequence

| Phase | Modules | Durable outcome |
|---|---|---|
| 1. Foundations | 00–02 | Explain the stack, tensors, tokenization, attention, and generation; prove the ideas with small deterministic programs. |
| 2. Runtime systems | 03–07 | Trace prefill/decode, KV cache, batching, parallel serving, and routing; measure latency, throughput, and cost. |
| 3. Context and action | 08–10 | Build retrieval, MCP/tool boundaries, and bounded agent workflows with evidence and permissions. |
| 4. Reliability and modalities | 11–12 | Understand reasoning optimization, multimodal inputs, robotics interfaces, evaluation, and failure containment. |
| 5. Integration | 13 | Ship the Factory AI Engineer capstone with a golden task set, runbook, threat model, and operational evidence. |

## Definition of done

Each module must leave behind:

- a lesson using [`lesson-template.md`](lesson-template.md);
- at least one runnable lab and tests for the important behavior;
- a small benchmark or measured comparison;
- an architecture sketch and failure analysis;
- a short reflection describing what changed in the learner's mental model;
- links to primary sources and a dated current-practice note.

## Project thread

The modules are not isolated. RAG, tools, routing, and observability progressively feed the capstone. The two focused projects make that integration concrete:

1. Start with [`projects/industrial_rag`](../projects/industrial_rag/README.md) during Module 8.
2. Add the edge constraints and connectivity model from [`projects/industrial_edge_framework`](../projects/industrial_edge_framework/README.md) during Modules 9–12.
3. Integrate both into [`projects/capstone_factory_ai_engineer`](../projects/capstone_factory_ai_engineer/README.md) in Module 13.

## Review metadata

Every lesson should state `Last reviewed`, `Technology snapshot`, `Maturity`, `Recommended for`, and `Core principle`. A tool name can age; the protocol, boundary, measurement, and failure reasoning should remain understandable after the tool changes.
