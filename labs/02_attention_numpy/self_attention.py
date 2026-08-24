"""Self-attention from scratch in NumPy.
Run:
    python labs/02_attention_numpy/self_attention.py
"""
import numpy as np
np.set_printoptions(precision=3, suppress=True)

def softmax(x):
    x = x - np.max(x, axis=-1, keepdims=True)
    e = np.exp(x)
    return e / e.sum(axis=-1, keepdims=True)

# 4 tokens, 3-dimensional embeddings. Pretend these are learned vectors.
X = np.array([
    [1.0, 0.0, 0.2],  # "motor"
    [0.9, 0.1, 0.3],  # "current"
    [0.0, 1.0, 0.1],  # "alarm"
    [0.2, 0.8, 0.0],  # "tripped"
])

rng = np.random.default_rng(7)
Wq = rng.normal(size=(3, 3))
Wk = rng.normal(size=(3, 3))
Wv = rng.normal(size=(3, 3))

Q = X @ Wq
K = X @ Wk
V = X @ Wv
scores = Q @ K.T / np.sqrt(K.shape[-1])
weights = softmax(scores)
out = weights @ V

print("Attention scores:\n", scores)
print("\nAttention weights; each row shows who a token listens to:\n", weights)
print("\nOutput vectors:\n", out)
