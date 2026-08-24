# Module 13: Factory AI Engineer capstone

## Learning goals

Integrate inference, routing, RAG, tools, MCP, and agents into a single production-style assistant.

## Core vocabulary

- System boundary
- Latency vs throughput
- Compute-bound vs memory-bound
- Offline training vs online inference
- Deterministic control flow vs probabilistic model behavior

## Controls/data-engineering analogy

Treat the AI stack like a plant-wide control system:

- The LLM is a complex controller with learned parameters.
- The orchestrator is similar to supervisory control/MES logic.
- Tools are external subsystems: historian, docs, alarms, APIs.
- The inference engine is the runtime executing the controller efficiently.
- Evals are your acceptance tests, FAT/SAT, and SPC charts.

## Required lab

End-to-end assistant: asks clarifying questions, queries simulated plant systems, diagnoses faults, cites evidence, and recommends next actions.

## Checkpoint questions

1. What problem does this layer solve?
2. What breaks when request volume increases 10x?
3. What metric would you put on a dashboard?
4. What is the cheapest acceptable solution, not just the most accurate one?

## Stretch project

Add observability: latency, cost estimate, success/failure classification, and a short design note explaining tradeoffs.
