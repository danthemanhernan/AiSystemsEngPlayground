# Module 1: Embeddings, attention, and transformer blocks

## Learning goals

Understand tokens, embeddings, Q/K/V attention, residual streams, layer norm, MLP blocks, positional information, and why transformers scale.

## Core vocabulary

- **Embedding:** a learned vector representation for a token.
- **Query, key, value (Q/K/V):** projections used to ask for relevant information, advertise relevance, and carry content.
- **Attention weights:** normalized relevance scores used to mix value vectors.
- **Residual stream:** the running representation passed through a stack of updates.
- **Layer norm and MLP:** stabilization and per-position feature transformation.

## Systems analogy: a maintenance meeting

Imagine every token is an engineer in a maintenance meeting. A token’s **query** is the question it brings, its **key** is the label describing what it knows, and its **value** is the evidence it can contribute. Attention is the round where each engineer decides whom to listen to. The residual stream is the shared whiteboard: each round adds a useful annotation instead of erasing the whole board. The MLP is the private analysis each engineer performs after the discussion.

This analogy explains roles, not consciousness. The computation is still matrix multiplication and normalization.

## Required lab: NumPy self-attention

1. Run `uv run python labs/02_attention_numpy/self_attention.py`.
2. Match the code to `softmax(QKᵀ / √dₖ)V`: find `Q`, `K`, `V`, `scores`, `weights`, and `out`.
3. Read one row of `weights`; verify it sums to approximately 1.
4. Treat the four rows as `motor`, `current`, `alarm`, and `tripped`; ask which token each row appears to listen to most.
5. Change the random seed from `7` to `8`; observe that the projections change the weights while tensor shapes remain the same.
6. Replace one input row with zeros; inspect how the attention pattern and output change.
7. Add an assertion that `np.allclose(weights.sum(axis=-1), 1.0)`.

## Checkpoint questions

1. Why does the dot product compare a query with every key?
2. Why divide by `√dₖ` before softmax?
3. What information is mixed by attention, and what is transformed by the MLP?
4. What role do residual connections play in a deep stack?

## Stretch project

Add a causal mask so a token cannot attend to future tokens, then print the masked weight matrix. Compare the unmasked and causal outputs and explain the difference.
