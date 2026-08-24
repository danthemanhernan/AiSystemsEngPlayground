"""Toy next-token sampler: temperature, top-k, top-p.
Run: python labs/03_sampling/toy_sampler.py
"""
import numpy as np

vocab = np.array(["motor", "alarm", "normal", "fault", "current", "temperature", "."])
logits = np.array([1.5, 2.2, 0.7, 2.0, 1.8, 1.1, 0.2])

def sample(logits, temperature=1.0, top_k=None):
    z = logits / temperature
    if top_k:
        keep = np.argsort(z)[-top_k:]
        mask = np.full_like(z, -np.inf, dtype=float)
        mask[keep] = z[keep]
        z = mask
    probs = np.exp(z - np.nanmax(z))
    probs = probs / probs.sum()
    return np.random.choice(vocab, p=probs), probs

for temp in [0.2, 0.7, 1.2]:
    token, probs = sample(logits, temperature=temp, top_k=3)
    print(f"temperature={temp}: picked={token}; probs={dict(zip(vocab, np.round(probs,3)))}")
