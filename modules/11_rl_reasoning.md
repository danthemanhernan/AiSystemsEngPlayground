# Module 11: RLHF, DPO, GRPO, verifiers, and rollouts

## Learning goals

Understand how models are optimized beyond pretraining; reward models; verifiers; rollouts; test-time compute; why inference matters during RL.

## Core vocabulary

- Preference data: examples ranking one response over another.
- Reward model: learned scorer approximating a preference signal.
- Verifier: checker that evaluates correctness against a rule or test.
- Rollout: sampled trajectory or completion used for training feedback.
- Policy update: changing the model so high-reward behavior becomes more likely.

## Process-control analogy: optimize a recipe with a quality gate

Pretraining teaches a broad recipe book. RL-style methods generate candidate recipes, score them with a human preference model or objective test, and update the chef toward higher-scoring behavior. A verifier is a quality gate: useful when correctness can be tested, dangerous when the gate is incomplete and the system learns to game it. More rollouts spend more inference compute to search for a better candidate before updating the policy.

## Required lab: toy verifier loop

1. Define five simple math or code tasks with known answers or executable tests.
2. Create two candidate policies: one fast but error-prone, one slower but more accurate.
3. Sample several candidate answers per task.
4. Score them with an exact-match or unit-test verifier.
5. Keep the highest-scoring answer and calculate pass rate and average attempts.
6. Add a reward-hacking candidate that prints the expected phrase without solving the task.
7. Strengthen the verifier and compare the policy ranking before and after.
8. Track inference calls as the test-time compute budget.

## Checkpoint questions

1. What makes a reward signal informative but incomplete?
2. Why can a verifier be stricter than a language-model judge?
3. How does more test-time compute trade against latency and cost?
4. What evidence would show reward hacking?

## Stretch project

Implement a small preference dataset and compare supervised preference fitting with a reject/re-sample loop. Document where the verifier is blind.
