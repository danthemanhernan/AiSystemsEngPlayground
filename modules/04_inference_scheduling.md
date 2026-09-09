# Module 4: Batching, continuous batching, and queueing

## Learning goals

Understand serving throughput, latency, request interleaving, token budgets, backpressure, and SLO tradeoffs.

## Core vocabulary

- **Batch:** requests processed together in one runtime step.
- **Continuous batching:** add and remove requests between decode steps.
- **Queueing delay:** time waiting before service begins.
- **Backpressure:** a signal that admission must slow because capacity is full.
- **p95 latency and SLO:** tail response time and the promised service target.

## Operations analogy: a variable-length production line

Each request is a job with an unknown number of workpieces (output tokens). Static batching waits for every job in a batch to finish, leaving empty stations when short jobs finish early. Continuous batching admits new jobs into open stations at each cycle. Backpressure is the line stop that prevents an infinite queue from hiding the capacity limit.

## Required lab: continuous batching simulator

1. Run `uv run python labs/06_batching_sim/continuous_batching_sim.py`.
2. Inspect `Request`: arrival time, remaining tokens, start, and end.
3. Find `MAX_BATCH = 8`; run again with `MAX_BATCH = 4` and `16`.
4. Compare average and p95 latency, not just total completion time.
5. Change the random seed and note that a different arrival/service mix changes tail latency.
6. Add a `max_queue` limit; count rejected or deferred requests once the limit is reached.
7. Write a one-sentence policy: “Protect p95 latency by …” or “Maximize throughput by …”.

## Checkpoint questions

1. Why can a larger batch improve throughput but worsen latency?
2. Why is p95 more useful than average for an interactive SLO?
3. What admission policy would protect urgent operator requests?
4. What signal should trigger backpressure?

## Stretch project

Implement shortest-remaining-processing-time and FIFO policies, then chart throughput, average latency, p95 latency, and rejection rate for the same request trace.
