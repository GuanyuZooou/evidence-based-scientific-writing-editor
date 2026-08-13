# Evidence-Based Scientific Writing Editor

**Evidence-preserving editorial QA for figure-led scientific manuscripts.**

This Codex skill audits the route from data to claim instead of merely making prose sound more academic. It is especially useful for experimental materials, chemistry, physics, engineering, and adjacent research papers where figures, quantitative comparisons, and cautious interpretation carry the argument.

## Why this is different

The skill produces editorial decisions that a researcher can inspect:

- an **evidence ledger** that links important claims to evidence, conditions, uncertainty, and gaps;
- a **figure route** that checks whether figure order functions as a proof route;
- a **claim audit** that distinguishes observation, interpretation, mechanism, and extrapolation; and
- a **revision report** that preserves supported claims, values, units, terminology, and citation scope.

It treats clarity as reduced reader burden, not reduced scientific complexity. It also includes stopping rules, so a revision does not turn into endless defensive detail.

## Install

Copy `skills/evidence-based-scientific-writing-editor` into your Codex skills directory, then restart or refresh Codex so it is discovered.

## Use

Invoke the skill explicitly when you want an auditable editorial result:

```text
Use $evidence-based-scientific-writing-editor to audit this Results section. Return an evidence ledger and do not rewrite the prose.
```

```text
Use $evidence-based-scientific-writing-editor to revise this abstract while preserving every supported claim, numerical value, unit, and qualification.
```

```text
Use $evidence-based-scientific-writing-editor to inspect this manuscript, captions, and figures, then propose a figure-led evidence route.
```

## Included resources

| Resource | Purpose |
| --- | --- |
| [`assets/evidence-ledger.md`](skills/evidence-based-scientific-writing-editor/assets/evidence-ledger.md) | Trace a claim to evidence, conditions, uncertainty, and action. |
| [`assets/figure-route.md`](skills/evidence-based-scientific-writing-editor/assets/figure-route.md) | Plan figure order as an evidence route rather than an instrument list. |
| [`assets/revision-report.md`](skills/evidence-based-scientific-writing-editor/assets/revision-report.md) | Report what changed, what was preserved, and what remains unsupported. |
| [`examples/`](examples) | Three synthetic before-and-after cases covering Results, Discussion, and figure order. |
| [`evaluation/`](evaluation) | A 16-case behavioural suite and scoring rubric for comparing skill versions. |

## Scope

Use this skill to improve evidence communication, structure, and claim calibration. It does not invent results, mechanisms, citations, validation, or limitations; it does not replace subject-matter review; and it does not imitate a named author's voice.

## Publication boundary

This repository contains the portable editorial method and its frozen 14-rule catalog. It excludes the source papers, supervision transcript, manuscript drafts, and distinctive source prose. The method is an evidence-backed editing framework, not a mechanism for imitating a named author's voice.

## License

MIT. See [LICENSE](LICENSE).
