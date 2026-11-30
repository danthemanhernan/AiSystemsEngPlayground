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
3. Run with `--max-batch 4`, `8`, and `16` on the same seed.
4. Compare average and p95 latency, not just total completion time.
5. Change `--seed` and note that a different arrival/service mix changes tail latency.
6. Compare the unlimited default with `--max-queue 8`. Report rejections alongside completed-only latency. `--max-queue 0` admits requests only if an active slot is free; the limit counts waiting requests, not active ones.
7. Write a one-sentence policy: “Protect p95 latency by …” or “Maximize throughput by …”.

The lab now implements immediate rejection when its FIFO queue is full. It prints
queue depth, maximum observed oldest waiting age, latency, and rejected IDs. It
does not model caller retries, priorities, deadlines, prefill, or changing GPU step
cost. The oldest-age measurement is the maximum observed during this completed
simulation, not a live pending-request gauge. Four deterministic tests verify
baseline preservation, zero-queue admission, FIFO boundaries, and capacity validation:

```bash
.venv/bin/python -m unittest discover -s labs/06_batching_sim -p 'test_*.py' -v
```

### Recorded experiment — 2026-11-08

Same 40-request trace, seed 4. Latencies are synthetic ticks for completed requests.

| Batch slots | Waiting limit | Completed | Rejected | Mean latency | p95 latency | Maximum wait |
|---|---|---|---|---|---|---|
| 8 | Unlimited | 40 | 0 | 44.8 | 85 | 63 |
| 8 | 8 | 25 | 15 | 29.2 | 53 | 23 |
| 4 | 8 | 15 | 25 | 36.6 | 66 | 37 |
| 16 | 8 | 36 | 4 | 22.6 | 38 | 10 |

Bounded admission improves latency here by refusing some work. Compare rejection
rate as well as latency; the completed populations differ. Increasing batch capacity
is artificially inexpensive in this fixed-tick model and does not establish that
larger batches always reduce real-world latency.

## Checkpoint questions

1. Why can a larger batch improve throughput but worsen latency?
2. Why is p95 more useful than average for an interactive SLO?
3. What admission policy would protect urgent operator requests?
4. What signal should trigger backpressure?

## Stretch project

Implement shortest-remaining-processing-time and FIFO policies, then chart throughput, average latency, p95 latency, and rejection rate for the same request trace.

Implemented: `--policy fifo` and preemptive `--policy srpt`. Run
`python labs/06_batching_sim/compare_policies.py` to reproduce the four-metric
chart, saved trace, and results. See the [stretch-project report](../lessons/module_4_scheduling_report.md)
for observed tradeoffs, definitions, assumptions, and verification.
