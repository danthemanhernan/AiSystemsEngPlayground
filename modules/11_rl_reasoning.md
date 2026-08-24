# Module 11: RLHF, DPO, GRPO, verifiers, and rollouts

## Learning goals

Understand how models are optimized beyond pretraining; reward models; verifiers; rollouts; test-time compute; why inference matters during RL.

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

Create a toy verifier loop for math/code tasks and compare policies.

## Checkpoint questions

1. What problem does this layer solve?
2. What breaks when request volume increases 10x?
3. What metric would you put on a dashboard?
4. What is the cheapest acceptable solution, not just the most accurate one?

## Stretch project

Add observability: latency, cost estimate, success/failure classification, and a short design note explaining tradeoffs.
