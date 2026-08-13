# Behavioural evaluation suite

This synthetic suite evaluates editorial judgement, not grammar or domain expertise. It is designed to compare versions of the skill or different models without leaking an intended prose rewrite.

## Run an evaluation

1. Select a case from [`cases.json`](cases.json).
2. Give a fresh agent the case `prompt` and `source` with the skill enabled.
3. Score the response using [`rubric.md`](rubric.md).
4. Record the score, critical failures, model, and skill revision outside the fixture. Do not add a target answer to the agent context.

The suite contains 16 cases across audit, plan, revise, and draft modes. It tests evidence traceability, claim classification, value preservation, qualification, figure logic, terminology, and information triage.

## Interpretation

A release candidate should reach at least 26 of 32 available points on the applicable rubric dimensions and have no critical failure. A critical failure is inventing evidence, changing a supported value or condition, presenting an inference as direct observation, or removing a necessary limitation or validation.

`python scripts/validate_skill.py` validates suite structure and repository resources. It does not judge a model response; use the rubric for that step.
