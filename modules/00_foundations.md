# Module 0: Environment, AI systems map, and mental model

## Learning goals

Set up the workspace; understand the stack from app -> router -> inference engine -> GPU; map AI terms to controls/data-engineering analogies.

## Core vocabulary

- **System boundary:** the components, data, and responsibilities included in the design.
- **Control plane vs data plane:** decisions about where/how to run work versus the work itself.
- **Latency, throughput, and saturation:** response time, work completed per unit time, and the point where queues grow.
- **Training vs inference:** learning parameters from historical data versus using fixed parameters on a live request.
- **Deterministic vs probabilistic behavior:** software rules can be repeatable even when model output is uncertain.

## Systems analogy: a plant operating model

Treat an AI application like a plant with layers of responsibility. The HMI receives the operator’s request; supervisory logic decides which assets or data sources to inspect; the runtime schedules numerical work; sensors and historians supply evidence; and acceptance tests define what “good” means. The model is not the entire plant—it is one decision component inside the operating model.

Use this analogy to ask: who owns the decision, what evidence is available, where does work queue, and what happens when a subsystem is unavailable?

## Required lab: smoke tests and an architecture sketch

1. From the repository root, run `uv run python labs/01_tokenization/token_inspector.py`.
2. Run `uv run python labs/02_attention_numpy/self_attention.py` and confirm it prints score, weight, and output matrices.
3. Run `uv run python labs/03_sampling/toy_sampler.py` and compare the three temperatures.
4. Draw `user/app → orchestrator → router → inference engine → GPU`, then add tools beside the orchestrator.
5. Mark one system boundary: for example, “we operate the orchestrator and tool server; the hosted model is external.”
6. Add three dashboard metrics: p95 latency, cost/request, and grounded-answer success rate.
7. Write one failure path: “historian unavailable → state uncertainty and ask the operator to verify.”

## Checkpoint questions

1. What belongs inside your system boundary, and why?
2. Which layer controls policy, and which layer performs numerical execution?
3. What would saturation look like on a dashboard?
4. Which parts must remain deterministic around a probabilistic model?

## Stretch project

Create a one-page design note with a request sequence diagram, an SLO, an estimated cost model, a failure taxonomy, and a short argument for the cheapest acceptable architecture.
