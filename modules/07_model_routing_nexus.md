# Module 7: Nexus-style model routing

## Learning goals

Understand why enterprises route across many models; cost/latency/quality policies; caching; fallback; eval-driven routing.

## Core vocabulary

- Task classifier: labels a request by intent, difficulty, risk, or context length.
- Routing policy: explicit rules that map request attributes to a model.
- Quality floor: minimum acceptable result quality for a task.
- Fallback chain: ordered alternatives when a model fails or misses an SLO.
- Cost-aware cache: reuse a valid prior result when the request and freshness policy allow it.

## Supply-chain analogy: choose the right subcontractor

A routing layer is a procurement desk with a service catalog. A fast local model handles routine paperwork, a coding model handles software work, and a frontier reasoner handles exceptional cases. The desk must enforce quality floors, latency budgets, and fallback rules; “always choose the premium vendor” is not a policy, it is an expensive default.

## Required lab: mock-model router

1. Run uv run python labs/07_model_router/router.py.
2. Read the Model records: quality, latency, cost, and skills are the available contract terms.
3. Trace route("summarize", 1) and route("debug", 4) by hand.
4. Change max_latency_ms to 500; observe which candidate disappears.
5. Raise the min_quality formula; record cost and quality changes.
6. Add a route log showing whether the chosen model met the quality floor or was simply the best remaining candidate.
7. Add a route for a safety-critical task that refuses the cheapest model unless a human review flag is set.

## Checkpoint questions

1. Which request attributes should influence routing?
2. What is the difference between a fallback and a second opinion?
3. How would you detect routing drift as models change?
4. When is caching unsafe?

## Stretch project

Build a replay harness with labeled tasks and compare three policies: cheapest acceptable, lowest latency above a quality floor, and fixed premium model. Report cost, latency, and task success.
