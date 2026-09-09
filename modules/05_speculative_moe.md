# Module 5: Speculative decoding and Mixture of Experts

## Learning goals

Understand draft/verify decoding, acceptance rates, sparse expert routing, expert parallelism, and capacity factors.

## Core vocabulary

- **Draft model:** a smaller model proposing several future tokens.
- **Verifier/target model:** the larger model checking the proposal.
- **Acceptance rate:** fraction of drafted tokens accepted by the target.
- **Expert router:** a learned gate selecting a small subset of MLP experts.
- **Capacity factor:** allowance for how many tokens an expert can receive before overflow handling.

## Manufacturing analogy: provisional work and specialist cells

Speculative decoding is provisional work: a fast junior operator fills out the next few steps, while a senior inspector verifies them in a single pass. Accepted work saves time; rejected work is replaced. Mixture of Experts is a factory with specialist cells: a routing gate sends each part to a few relevant cells instead of every cell, but overloaded cells create a capacity problem.

## Required lab: simplified speculative decoder and MoE router

1. Create a tiny vocabulary and a deterministic draft sequence.
2. Create a target function that accepts a draft token only when it matches the target’s highest-probability token.
3. Run with draft lengths `1`, `3`, and `5`; count accepted tokens and target calls.
4. Add a noisy draft model and observe how acceptance rate affects speedup.
5. For MoE, create four experts with labels: `syntax`, `math`, `controls`, and `general`.
6. Route ten synthetic tokens to their top-1 and top-2 experts; count load per expert.
7. Add a capacity limit and report overflowed tokens.

## Checkpoint questions

1. Why can speculative decoding help without changing the target model’s answer distribution?
2. When does a low acceptance rate erase the benefit?
3. Why does sparse expert routing reduce compute but increase communication and load-balancing concerns?
4. What does capacity factor protect?

## Stretch project

Compare top-1 and top-2 routing under skewed traffic, then add an auxiliary load-balancing penalty or overflow policy.
