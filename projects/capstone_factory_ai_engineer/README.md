# Capstone: Factory AI Engineer

> **Last reviewed:** September 2026
> **Maturity:** portfolio/reference implementation
> **Safety boundary:** read-only plant data and simulated actions

## Objective

Build an assistant that can diagnose a simulated manufacturing issue by combining:

- LLM inference endpoint
- Nexus-style model router
- RAG over manuals and prior fixes
- MCP/tools server for tags, alarms, and historian data
- Agent orchestration
- Structured final report with evidence and recommended next actions

## Target user story

Operator: "Line 4 keeps faulting after lunch. Weld current looks weird. What should I check?"

Assistant should:

1. Ask one clarifying question only if necessary.
2. Query recent alarms.
3. Query current tags.
4. Query historian window.
5. Retrieve relevant manual chunks.
6. Compare against prior incident notes.
7. Produce likely root causes ranked by evidence.
8. Recommend safe next checks.
9. Include citations to tool outputs/docs.

## Architecture

```text
User -> FastAPI Chat Gateway -> Agent Orchestrator -> Router -> LLM endpoint
                                      |               |
                                      |               -> cheap/fast model vs frontier model
                                      |
                                      -> MCP tools server -> tags/alarms/historian/manuals
                                      -> Vector DB/RAG -> maintenance docs
```

## Milestones

1. Static troubleshooting script
2. Tool server
3. Retrieval over docs
4. Agent loop
5. Router
6. Observability dashboard
7. Final demo

## Required engineering package

Start with the [offline evaluation gate exercise](../../evals/README.md), recovered
from the podcast learning checkpoint. It demonstrates why a forbidden action
forces a stop even when aggregate quality scores are perfect.

The final submission is more than a chat transcript. Include the golden task set, evaluation results, architecture and data-flow diagrams, threat model, SLOs, cost/latency measurements, failure-injection results, rollback/escalation path, and an operator runbook. Use [`docs/adr/template.md`](../../docs/adr/template.md) for decisions that affect the platform.

The capstone consumes the focused projects: [`Industrial RAG`](../industrial_rag/README.md) supplies evidence and retrieval evaluation; [`Industrial Edge Framework`](../industrial_edge_framework/README.md) supplies the connectivity, freshness, trust-boundary, and degraded-mode model.
