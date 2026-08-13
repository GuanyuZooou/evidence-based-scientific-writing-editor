# Evidence-Based Scientific Writing Editor

A Codex skill for auditing, planning, drafting, and revising scientific prose through an evidence-constrained editorial decision system.

The skill helps an agent:

- model a specialist reader who knows the field but not the project;
- separate observation, interpretation, mechanism, and extrapolation;
- organize Results and figures as an evidence route;
- decide what belongs in the main text, Supplementary Information, or nowhere;
- preserve necessary complexity while removing avoidable reader burden; and
- stop adding detail once the scientific judgement is adequately supported.

## Install

Copy `skills/evidence-based-scientific-writing-editor` into your Codex skills directory, then restart or refresh Codex so the skill is discovered.

## Use

Invoke it explicitly:

```text
Use $evidence-based-scientific-writing-editor to audit this Results section without rewriting it.
```

```text
Use $evidence-based-scientific-writing-editor to revise this abstract while preserving every supported claim and numerical value.
```

```text
Use $evidence-based-scientific-writing-editor to plan the figure-led evidence route for this paper.
```

## Publication boundary

This repository contains the portable editorial method and its frozen 14-rule catalog. It excludes the source papers, supervision transcript, manuscript drafts, and distinctive source prose. The method is an evidence-backed editing framework, not a mechanism for imitating a named author's voice.
