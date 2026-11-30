"""Synthetic FIFO or preemptive SRPT batching with bounded admission.

Run: python labs/06_batching_sim/continuous_batching_sim.py --max-queue 8
Ticks are synthetic: no prefill, variable GPU step cost, priority, or retry model.
"""
import argparse
from collections import deque
from dataclasses import dataclass, replace
from math import ceil
from random import Random


@dataclass
class Request:
    id: int
    arrival: int
    remaining_tokens: int
    start: int | None = None
    end: int | None = None


def make_trace(seed=4):
    rng = Random(seed)
    return [Request(i, rng.randint(0, 30), rng.randint(5, 35)) for i in range(40)]


def simulate(trace, max_batch=8, max_queue=None, policy='fifo'):
    if policy not in ('fifo', 'srpt'):
        raise ValueError('policy must be fifo or srpt')
    if max_batch < 1 or (max_queue is not None and max_queue < 0):
        raise ValueError('batch must be positive; queue limit must be nonnegative')
    if any(r.arrival < 0 or r.remaining_tokens < 1 for r in trace):
        raise ValueError('arrival must be nonnegative; token count must be positive')
    if len({r.id for r in trace}) != len(trace):
        raise ValueError('request IDs must be unique')
    incoming = deque(sorted((replace(r, start=None, end=None) for r in trace), key=lambda r: r.arrival))
    pending, active, finished, rejected = deque(), [], [], []
    time = peak_queue = oldest_queue_age = 0
    while incoming or pending or active:
        # Previously admitted FIFO work takes available slots first.
        while pending and len(active) < max_batch:
            r = pending.popleft()
            oldest_queue_age = max(oldest_queue_age, time - r.arrival)
            active.append(r)
        while incoming and incoming[0].arrival <= time:
            r = incoming.popleft()
            if len(active) < max_batch:
                active.append(r)
            elif max_queue is None or len(pending) < max_queue:
                pending.append(r)
            else:
                # Immediate rejection, not silent dropping or automatic retry.
                rejected.append(r)
        if policy == 'srpt':
            # Reconsider EVERY admitted request each tick, including running work.
            # Ties use arrival then ID for deterministic behavior.
            candidates = sorted(active + list(pending), key=lambda r: (r.remaining_tokens, r.arrival, r.id))
            active = candidates[:max_batch]
            pending = deque(candidates[max_batch:])
        peak_queue = max(peak_queue, len(pending))
        if pending:
            oldest_queue_age = max(oldest_queue_age, max(time - r.arrival for r in pending))
        # One synthetic token per active request per tick.
        for r in list(active):
            if r.start is None:
                r.start = time
            r.remaining_tokens -= 1
            if r.remaining_tokens == 0:
                r.end = time + 1
                active.remove(r)
                finished.append(r)
        time += 1
    latencies = sorted(r.end - r.arrival for r in finished)
    waits = [r.start - r.arrival for r in finished]
    return {
        'completed': len(finished), 'rejected': len(rejected), 'ticks': time,
        'mean_latency': sum(latencies) / len(latencies) if latencies else None,
        'p95_latency': latencies[ceil(0.95 * len(latencies)) - 1] if latencies else None,
        'max_latency': max(latencies, default=None),
        'max_queue_wait': max(waits, default=None),
        'peak_queue': peak_queue, 'oldest_queue_age': oldest_queue_age,
        'rejection_rate': len(rejected) / len(trace) if trace else 0,
        'throughput': len(finished) / time if time else 0,
        'finished_ids': [r.id for r in finished], 'rejected_ids': [r.id for r in rejected],
        'completion_times': {r.id: r.end for r in finished},
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--max-batch', type=int, default=8)
    parser.add_argument('--max-queue', type=int, default=None, help='waiting requests only; omit for unlimited, 0 for no waiting')
    parser.add_argument('--seed', type=int, default=4)
    parser.add_argument('--policy', choices=['fifo', 'srpt'], default='fifo')
    args = parser.parse_args()
    try:
        result = simulate(make_trace(args.seed), args.max_batch, args.max_queue, args.policy)
    except ValueError as exc:
        parser.error(str(exc))
    print(f'Policy={args.policy}; batch capacity={args.max_batch}; queue limit={args.max_queue}; seed={args.seed}')
    print(f"Completed {result['completed']}; rejected {result['rejected']}; duration {result['ticks']} ticks")
    print(f"Completed-only latency: mean={result['mean_latency']:.1f}, p95={result['p95_latency']}, max={result['max_latency']} ticks")
    print(f"Peak waiting queue: {result['peak_queue']}; maximum observed oldest waiting age: {result['oldest_queue_age']} ticks")
    print(f"Maximum wait before FIRST service: {result['max_queue_wait']} ticks")
    print(f"Rejection rate: {result['rejection_rate']:.1%}; completion throughput: {result['throughput']:.3f} requests/tick")
    print(f"Rejected request IDs: {result['rejected_ids']}")
    print('Limits: fixed-cost decode ticks; no urgent-request priority or deadline guarantees.')


if __name__ == '__main__':
    main()
