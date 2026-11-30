"""Offline NumPy comparison of K/V recomputation, growing arrays, and preallocation.

Run: python labs/05_kv_cache/toy_kv_cache.py --prompt-tokens 800 --generated-tokens 80
"""
import argparse
import statistics
import time

import numpy as np


def recompute_history(x, wk, wv, prompt_tokens):
    k, v = x[:prompt_tokens] @ wk, x[:prompt_tokens] @ wv
    for end in range(prompt_tokens + 1, len(x) + 1):
        k, v = x[:end] @ wk, x[:end] @ wv
    return k, v


def grow_cache(x, wk, wv, prompt_tokens):
    k, v = x[:prompt_tokens] @ wk, x[:prompt_tokens] @ wv
    for row in range(prompt_tokens, len(x)):
        # vstack allocates a new array and copies existing rows each time.
        k = np.vstack([k, x[row:row + 1] @ wk])
        v = np.vstack([v, x[row:row + 1] @ wv])
    return k, v


def preallocate_cache(x, wk, wv, prompt_tokens):
    # Reserve capacity once, then write without moving earlier rows.
    k = np.empty((len(x), wk.shape[1]), dtype=x.dtype)
    v = np.empty((len(x), wv.shape[1]), dtype=x.dtype)
    k[:prompt_tokens], v[:prompt_tokens] = x[:prompt_tokens] @ wk, x[:prompt_tokens] @ wv
    for row in range(prompt_tokens, len(x)):
        k[row:row + 1] = x[row:row + 1] @ wk
        v[row:row + 1] = x[row:row + 1] @ wv
    return k, v


def positive_int(value):
    number = int(value)
    if number <= 0:
        raise argparse.ArgumentTypeError('must be positive')
    return number


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--prompt-tokens', type=positive_int, default=800)
    parser.add_argument('--generated-tokens', type=positive_int, default=80)
    parser.add_argument('--dimensions', type=positive_int, default=128)
    parser.add_argument('--repeats', type=positive_int, default=5)
    args = parser.parse_args()
    p, g, d = args.prompt_tokens, args.generated_tokens, args.dimensions
    rng = np.random.default_rng(0)
    # Identical inputs and weights for every path, prepared outside timing.
    x = rng.normal(size=(p + g, d))
    wk, wv = rng.normal(size=(d, d)), rng.normal(size=(d, d))
    paths = {'Recompute history': recompute_history, 'Growing cache': grow_cache,
             'Preallocated cache': preallocate_cache}
    reference = (x @ wk, x @ wv)
    for fn in paths.values():
        result = fn(x, wk, wv, p)
        for actual, expected in zip(result, reference):
            np.testing.assert_allclose(actual, expected, rtol=1e-10, atol=1e-10)
    times = {name: [] for name in paths}
    names = list(paths)
    for repeat in range(args.repeats):
        # Rotate order after warmup to reduce fixed ordering bias.
        for name in names[repeat % len(names):] + names[:repeat % len(names)]:
            start = time.perf_counter()
            result = paths[name](x, wk, wv, p)
            times[name].append(time.perf_counter() - start)
            del result
    medians = {name: statistics.median(samples) for name, samples in times.items()}
    print(f'Prompt={p}; appended tokens={g}; dimensions={d}; trials={args.repeats}')
    for name, elapsed in medians.items():
        print(f'{name:20s}: {elapsed * 1000:9.3f} ms (median)')
    print(f"Recompute / preallocated time: {medians['Recompute history'] / medians['Preallocated cache']:.2f}x")
    print(f"Growing / preallocated time:   {medians['Growing cache'] / medians['Preallocated cache']:.2f}x")
    print(f'Final shape of EACH K/V array: {(p + g, d)}')
    print(f'Final K+V storage: {2 * (p + g) * d * x.itemsize:,} bytes')
    copied_bytes = 2 * d * x.itemsize * (g * p + g * (g - 1) // 2)
    print(f'Growing cache: {copied_bytes:,} bytes of old K/V rows copied during appends')
    print('Preallocated cache: 0 bytes of old rows copied during appends; full capacity reserved upfront')
    print('Verified: all three final caches match the same full-projection reference')
    print('Limit: no attention, logits, sampling, GPU, or real TTFT/ITL is measured.')
    print('Each appended vector is processed and cached; final output-token boundary is not modeled.')


if __name__ == '__main__':
    main()
