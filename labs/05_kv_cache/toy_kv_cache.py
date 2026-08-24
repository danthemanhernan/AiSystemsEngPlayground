"""Toy KV cache lab.
Run: python labs/05_kv_cache/toy_kv_cache.py
"""
import time
import numpy as np

rng = np.random.default_rng(0)
D = 128
Wk = rng.normal(size=(D, D))
Wv = rng.normal(size=(D, D))

def compute_kv(tokens):
    X = rng.normal(size=(tokens, D))
    return X @ Wk, X @ Wv

prompt_tokens = 800
generated_tokens = 80

# Recompute entire history every token: bad serving design.
t0 = time.time()
for t in range(generated_tokens):
    compute_kv(prompt_tokens + t)
recompute = time.time() - t0

# Cache prompt once; only compute new token KV.
t0 = time.time()
K_cache, V_cache = compute_kv(prompt_tokens)
for t in range(generated_tokens):
    k_new, v_new = compute_kv(1)
    K_cache = np.vstack([K_cache, k_new])
    V_cache = np.vstack([V_cache, v_new])
cached = time.time() - t0

print(f"Recompute path: {recompute:.3f}s")
print(f"Cached path:    {cached:.3f}s")
print(f"Speedup:        {recompute/cached:.1f}x")
print("Concept: real KV cache stores attention keys/values so decode doesn't reread the full conversation.")
