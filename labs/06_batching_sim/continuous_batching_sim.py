"""Continuous batching simulator.
Run: python labs/06_batching_sim/continuous_batching_sim.py
"""
from dataclasses import dataclass
from random import Random

@dataclass
class Request:
    id: int
    arrival: int
    remaining_tokens: int
    start: int | None = None
    end: int | None = None

rng = Random(4)
requests = [Request(i, rng.randint(0, 30), rng.randint(5, 35)) for i in range(40)]
requests.sort(key=lambda r: r.arrival)
total_requests = len(requests)

MAX_BATCH = 8
time = 0
pending = []
active = []
finished = []

while len(finished) < total_requests:
    while requests and requests[0].arrival <= time:
        pending.append(requests.pop(0))
    while pending and len(active) < MAX_BATCH:
        r = pending.pop(0)
        r.start = time
        active.append(r)
    # One decode step: every active request gets one output token.
    for r in list(active):
        r.remaining_tokens -= 1
        if r.remaining_tokens == 0:
            r.end = time + 1
            active.remove(r)
            finished.append(r)
    time += 1

latencies = [r.end - r.arrival for r in finished]
print(f"Finished {len(finished)} requests in {time} ticks")
print(f"Average latency: {sum(latencies)/len(latencies):.1f} ticks")
print(f"p95 latency: {sorted(latencies)[int(0.95*len(latencies))-1]} ticks")
print("Concept: continuous batching keeps GPU work dense by adding/removing requests every decode step.")
