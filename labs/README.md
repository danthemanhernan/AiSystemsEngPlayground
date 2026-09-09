# Labs

Run from repo root after installing requirements. Prefer `uv sync` and `uv run`; the examples below also work in a conventional virtualenv.

```bash
python labs/01_tokenization/token_inspector.py
python labs/02_attention_numpy/self_attention.py
python labs/03_sampling/toy_sampler.py
python labs/05_kv_cache/toy_kv_cache.py
python labs/06_batching_sim/continuous_batching_sim.py
python labs/07_model_router/router.py
```

The MCP-like server lab requires FastAPI:

```bash
uvicorn labs.mcp_like_server.server:app --reload
```

Every new lab should document its inputs, expected output, failure mode, test command, and one measurement. Labs are intentionally small; production concerns belong in the associated project or module design review.
