# Behavioural evaluation suite

This synthetic suite evaluates editorial judgement, not grammar or domain expertise. It is designed to compare versions of the skill or different models without leaking an intended prose rewrite.

## Run an evaluation

1. Select a case from [`cases.json`](cases.json).
2. Give a fresh agent the case `prompt` and `source` with the skill enabled.
3. Score the response using [`rubric.md`](rubric.md).
4. Record the score, critical failures, model, and skill revision outside the fixture. Do not add a target answer to the agent context.

The suite contains 16 cases across audit, plan, revise, and draft modes. It tests evidence traceability, claim classification, value preservation, qualification, figure logic, terminology, and information triage.

## Interpretation

Mark a dimension as inapplicable when the prompt and source give no way to assess it, and record the reason. A release candidate should reach at least 81.25% of the applicable points and have no critical failure. With all eight dimensions applicable, that is 13 of 16 points. Use the [rubric's critical-failure criteria](rubric.md#critical-failures).

`python scripts/validate_skill.py` validates suite structure and repository resources. It does not judge a model response; use the rubric for that step.
