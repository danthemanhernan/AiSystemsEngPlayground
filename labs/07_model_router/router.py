"""Nexus-style model router simulation.
Run: python labs/07_model_router/router.py
"""
from dataclasses import dataclass

@dataclass
class Model:
    name: str
    quality: int       # 1-100
    latency_ms: int
    cost_per_1k: float
    skills: set[str]

models = [
    Model("small-open", 72, 180, 0.02, {"summarize", "simple_code", "classify"}),
    Model("coding-open", 84, 420, 0.08, {"code", "debug", "simple_code"}),
    Model("frontier-reasoner", 96, 1200, 1.00, {"hard_reasoning", "code", "debug", "long_context"}),
]

def route(task: str, difficulty: int, max_latency_ms: int = 1500):
    candidates = [m for m in models if task in m.skills and m.latency_ms <= max_latency_ms]
    if not candidates:
        return max(models, key=lambda m: m.quality)
    # Require higher quality as task gets harder, then minimize cost.
    min_quality = 65 + difficulty * 5
    good_enough = [m for m in candidates if m.quality >= min_quality]
    if not good_enough:
        return max(candidates, key=lambda m: m.quality)
    return min(good_enough, key=lambda m: m.cost_per_1k)

for task, diff in [("summarize",1),("simple_code",2),("debug",4),("hard_reasoning",6)]:
    m = route(task, diff)
    print(f"task={task:15} difficulty={diff} -> {m.name} cost=${m.cost_per_1k}/1k latency={m.latency_ms}ms")
