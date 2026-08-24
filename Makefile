setup:
	python -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt

smoke:
	python labs/01_tokenization/token_inspector.py
	python labs/02_attention_numpy/self_attention.py
	python labs/05_kv_cache/toy_kv_cache.py
	python labs/06_batching_sim/continuous_batching_sim.py
	python labs/07_model_router/router.py
