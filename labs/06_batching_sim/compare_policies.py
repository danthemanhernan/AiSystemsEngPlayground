"""Reproduce FIFO/SRPT charts and machine-readable results on one saved trace."""
import argparse
from dataclasses import asdict
import json
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

from continuous_batching_sim import make_trace, simulate


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--seed', type=int, default=4)
    parser.add_argument('--output-dir', type=Path, default=Path('lessons/results/module_4_scheduling'))
    args = parser.parse_args()
    trace = make_trace(args.seed)
    results = []
    for queue in (None, 8):
        for policy in ('fifo', 'srpt'):
            results.append({'policy': policy, 'max_queue': queue,
                            **simulate(trace, max_batch=8, max_queue=queue, policy=policy)})
    args.output_dir.mkdir(parents=True, exist_ok=True)
    payload = {'seed': args.seed, 'max_batch': 8, 'trace': [asdict(r) for r in trace], 'results': results}
    (args.output_dir / 'results.json').write_text(json.dumps(payload, indent=2) + '\n')
    fig, axes = plt.subplots(2, 2, figsize=(10, 7), layout='constrained')
    metrics = [('throughput', 'Completion throughput', 'Requests / tick'),
               ('mean_latency', 'Average latency (completed only)', 'Ticks'),
               ('p95_latency', 'p95 latency (completed only)', 'Ticks'),
               ('rejection_rate', 'Rejection rate', 'Percent of arrivals')]
    x = np.arange(2)
    for ax, (key, title, unit) in zip(axes.flat, metrics):
        for offset, policy, color in [(-0.19, 'fifo', '#2563eb'), (0.19, 'srpt', '#d97706')]:
            rows = [r for r in results if r['policy'] == policy]
            values = [r[key] * (100 if key == 'rejection_rate' else 1) for r in rows]
            bars = ax.bar(x + offset, values, width=0.36, color=color, label=policy.upper())
            ax.bar_label(bars, labels=[f'{v:.3f}' if key == 'throughput' else f'{v:.1f}' for v in values], padding=3)
        ax.set_xticks(x, ['Unlimited queue', '8 waiting slots'])
        ax.set_title(title)
        ax.set_ylabel(unit)
        ax.set_ylim(0, max(0.01, max(p.get_height() for p in ax.patches)) * 1.22)
        ax.spines[['top', 'right']].set_visible(False)
    axes[0, 0].legend()
    fig.suptitle(f'FIFO vs preemptive SRPT — identical 40-request trace, seed {args.seed}, 8 active slots')
    fig.supxlabel('Synthetic fixed-cost ticks; SRPT knows exact remaining lengths and preempts for free.')
    fig.savefig(args.output_dir / 'comparison.png', dpi=180)
    fig.savefig(args.output_dir / 'comparison.svg')
    plt.close(fig)
    for r in results:
        print(f"{r['policy']:4s} queue={str(r['max_queue']):4s}: completed={r['completed']}, rejected={r['rejected']}, throughput={r['throughput']:.3f}, mean={r['mean_latency']:.1f}, p95={r['p95_latency']}, rejection={r['rejection_rate']:.1%}")
    print(f'Artifacts: {args.output_dir}')


if __name__ == '__main__':
    main()
