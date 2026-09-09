# ADR 0001: Keep the industrial assistant read-only by default

- **Status:** accepted
- **Date:** 2026-09-08
- **Owners:** AI Systems Engineering Playground
- **Review date:** 2027-03-08

## Context

The curriculum connects an AI assistant to plant-like tags, alarms, historian data, and maintenance documents. A model can produce useful troubleshooting suggestions, but model output is probabilistic and the lab does not establish the safety, authorization, or rollback guarantees required for direct control.

## Decision

All Industrial RAG, Industrial Edge Framework, and Factory AI Engineer work is read-only by default. The assistant may retrieve evidence and recommend a safe next check. Any future write-capable action must be a separately designed interface with explicit authorization, human confirmation, audit logging, safe-state behavior, and a tested rollback or escalation path.

## Alternatives considered

| Alternative | Benefits | Costs/risks | Why not / when to revisit |
|---|---|---|---|
| Permit model-initiated writes | More automation | High consequence of bad or stale output; unclear authority | Revisit only with a separate safety case and approved control boundary |
| No plant-shaped integration | Lower risk | Misses the core industrial systems-learning objective | Not chosen; simulation and read-only adapters provide useful realism |

## Consequences

The projects focus on evidence quality, freshness, permissions, degraded modes, and operator handoff. Demos may feel less autonomous, but the boundary is explicit and testable. A write path, if ever added, must produce a new ADR.

## Validation plan

Add tests for denied write operations, missing/stale data, conflicting signals, unavailable tools, and human escalation. Review the threat model and acceptance criteria before expanding scope.

## Links

- [Industrial Edge Framework](../../projects/industrial_edge_framework/README.md)
- [Factory AI Engineer](../../projects/capstone_factory_ai_engineer/README.md)
- [MCP security and tool guidance](https://modelcontextprotocol.io/specification/2025-11-25/server/tools)
