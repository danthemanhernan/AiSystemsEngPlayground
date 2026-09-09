# Module 12: Multimodal and robotics AI

## Learning goals

Understand vision-language models, CLIP, ViT, diffusion policies, behavior cloning, ACT, VLA models, and robot data loops.

## Core vocabulary

- Patch/token representation: image regions or sensor observations converted into model inputs.
- Vision-language alignment: shared representation connecting visual and textual concepts.
- Behavior cloning: learning actions from demonstrations.
- Policy horizon: number of future actions predicted or executed before replanning.
- Sim-to-real gap: difference between simulated and physical behavior.

## Robotics analogy: perception-to-action loop

A robot is a closed-loop operator: cameras and sensors provide observations, a policy proposes an action, the controller executes within safety limits, and new observations reveal whether the action worked. Unlike a static chatbot, errors can change the physical world. That makes calibration, latency, collision constraints, and human override first-class design elements.

## Required lab: visual inspection/gauge-reading prototype

1. Create a small folder of gauge or equipment images, including normal and abnormal examples.
2. Define the output schema before inference: {asset, reading, units, confidence, evidence, escalate}.
3. Start with a simple baseline: crop the gauge, detect scale/needle, and convert pixels to a reading.
4. Add a vision-language model or image classifier only after the baseline is recorded.
5. Test glare, blur, occlusion, rotated images, and readings outside the normal range.
6. Compare predicted reading to labeled ground truth; report absolute error and escalation recall.
7. Draw the safety boundary: the model may recommend inspection, but a separate controller authorizes actuation.
8. Save representative failures as regression fixtures.

## Checkpoint questions

1. What information is lost when an image becomes patches or tokens?
2. Why is confidence calibration more important when actions have physical consequences?
3. Which errors are acceptable as “escalate,” and which are unsafe?
4. What changes between offline image evaluation and live robot operation?

## Stretch project

Build a multimodal report that combines an image reading, recent sensor values, and a manual excerpt, then require the system to cite which modality supports each claim.
