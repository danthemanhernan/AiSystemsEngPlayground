# Module 2: Tokenization and next-token generation

## Learning goals

Understand BPE/SentencePiece tokenization, logits, softmax, temperature, top-k/top-p sampling, greedy decoding, and hallucination mechanics.

## Core vocabulary

- **Tokenizer vocabulary:** the finite set of pieces the model can emit.
- **Subword token:** a reusable fragment such as a word, suffix, space, or punctuation mark.
- **Logit and probability:** an unnormalized score and its normalized likelihood.
- **Greedy decoding and sampling:** always taking the best candidate versus drawing from a controlled distribution.
- **Temperature, top-k, top-p:** controls that reshape or truncate the candidate distribution.

## Systems analogy: a parts catalog and dispatch policy

Tokenization is a parts catalog: long labels are decomposed into standard parts so the downstream machine can process them. Generation is a dispatch policy: the model scores possible next parts, then an operating mode decides whether to always select the top candidate or allow a bounded set of alternatives. Hallucination is a dispatch decision made without a reliable inventory record; grounding and tool calls provide the missing source of truth.

## Required lab: token inspector and toy sampler

1. Run `uv run python labs/01_tokenization/token_inspector.py`.
2. Before reading the output, predict the split for `industrialization` and `KV cache tokens`.
3. Compare token counts for `AI systems engineering.` and `factory AI engineer`.
4. Inspect the `VOCAB` list and add the word `maintenance`; rerun the script with a matching example.
5. Note the limitation: this is greedy matching against a tiny offline vocabulary, not a production BPE/SentencePiece tokenizer.
6. Run `uv run python labs/03_sampling/toy_sampler.py`.
7. Compare the probability dictionaries at temperatures `0.2`, `0.7`, and `1.2`; record which candidates survive `top_k=3`.
8. Set `top_k=None`, rerun, and explain why previously excluded tokens can now appear.
9. For a deterministic baseline, replace `np.random.choice` with `vocab[np.argmax(probs)]` and compare outputs.

## Checkpoint questions

1. Why can token count differ from character count?
2. What is the difference between a logit and a probability?
3. When is greedy decoding preferable to sampling?
4. Why can a fluent answer still be unsupported by evidence?

## Stretch project

Implement nucleus (`top_p`) filtering, print the retained probability mass, and add a short comparison of greedy, temperature, top-k, and top-p behavior on the same logits.
