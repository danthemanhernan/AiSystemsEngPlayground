# Module 4 — FIFO versus shortest remaining processing time

Executed 2026-11-08. This is a deterministic simulation, not a GPU benchmark.

## What was built

The simulator accepts `--policy fifo` (default) or `--policy srpt`.
FIFO retains active requests and admits waiting requests in arrival order.
SRPT is genuinely preemptive: at each tick it ranks all admitted requests by
remaining output tokens, then arrival time and request ID, and serves the shortest
ones. A paused request keeps its remaining work. It is not rejected on preemption.

Both policies use the identical immutable input trace: 40 requests, seed 4, arrivals
between ticks 0 and 30, lengths between 5 and 35 tokens, eight active slots.
Results compare unlimited admission and eight waiting slots. Admission rejects the
new arrival when all active and waiting capacity is occupied; SRPT reorders admitted
work but does not evict requests to admit a new shorter job. Prior waiting work fills
free slots before new arrivals; SRPT then reselects active work at the tick boundary.

## Reproduce

```bash
MPLCONFIGDIR=/tmp/ai-systems-matplotlib .venv/bin/python labs/06_batching_sim/compare_policies.py
.venv/bin/python -m unittest discover -s labs/06_batching_sim -p 'test_*.py' -v
.venv/bin/python labs/06_batching_sim/continuous_batching_sim.py --policy srpt --max-queue 8
```

The comparison writes the exact input trace and results to
[`results.json`](results/module_4_scheduling/results.json), plus PNG and SVG charts.
Use `--seed` and `--output-dir` on `compare_policies.py` to explore another trace
without replacing this recorded result.

![FIFO versus SRPT across four metrics](results/module_4_scheduling/comparison.png)

## Results

| Waiting limit | Policy | Completed | Rejected | Throughput, requests/tick | Mean latency, ticks | p95 latency, ticks | Rejection rate |
|---|---|---|---|---|---|---|---|
| Unlimited | FIFO | 40 | 0 | 0.325 | 44.8 | 85 | 0% |
| Unlimited | SRPT | 40 | 0 | 0.320 | 40.6 | 88 | 0% |
| 8 | FIFO | 25 | 15 | 0.294 | 29.2 | 53 | 37.5% |
| 8 | SRPT | 26 | 14 | 0.338 | 27.5 | 60 | 35% |

Throughput is completed requests divided by elapsed ticks from tick zero through
completion of all admitted work, including final drain time. It is a finite-trace
measure, not steady-state GPU capacity. Latency includes waiting, processing, and
SRPT pauses. p95 uses the nearest-rank definition on completed requests only.
Rejection rate is rejected arrivals divided by all arrivals.

## What this teaches

FIFO resembles the checkout line: predictable arrival order, but a large shopping
cart can hold up small purchases. SRPT resembles repeatedly letting the customers
with the least shopping left go first, even pausing a larger order.

On this trace, SRPT improves average latency but worsens p95 in both queue scenarios.
Long jobs can be postponed while short jobs finish. Improving the mean therefore
does not prove an interactive tail-latency target is protected. Under a continuing
stream of short arrivals, long jobs may starve without an additional policy.

SRPT does not universally improve completion throughput: it is slightly lower in
the unlimited run, where every request completes, but higher in the bounded run.
Scheduling changes the final drain and when capacity becomes available for arrivals.
With bounded admission, the policies can complete different populations, so the
latency and throughput differences are not a same-completed-jobs comparison.

A shorter queue limits waiting by rejecting work. Pair latency with rejection rate
and maximum pending age so dropping hard work cannot masquerade as better service.

Short does not mean urgent. Neither policy encodes operator criticality or deadlines.
The user's preferred urgent/background displacement policy remains a separate next
extension; these results do not implement it or prove deadline guarantees.

## Assumptions and verification

The simulator knows exact remaining lengths, gives each active request one token
per fixed-cost tick, and makes preemption free. Real output lengths are generally
unknown, and pausing/resuming may require additional cache management and memory.
Pending preempted requests retain state conceptually; no KV-memory budget is modeled.
Prefill, network delay, retries, and variable GPU step cost are omitted.

Six tests pass. They preserve the FIFO baseline, check bounded and zero-queue
admission, validate capacity, account for every request under SRPT, and prove actual
preemption: a one-token job arriving at tick 1 completes at tick 2 under SRPT rather
than tick 11 under FIFO, while the paused ten-token job still completes correctly.
The chart was rendered and visually inspected. One trace cannot establish universal
policy superiority; use multiple workloads before drawing broader conclusions.
