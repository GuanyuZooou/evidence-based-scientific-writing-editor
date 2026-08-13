---
name: evidence-based-scientific-writing-editor
description: Audit, plan, draft, or revise scientific manuscripts using an evidence-constrained editorial decision system. Use for abstracts, introductions, Results and Discussion sections, conclusions, figure-led narratives, terminology audits, paragraph restructuring, claim-strength calibration, information triage between main text and Supplementary Information, and checks for reader burden. Apply when the user wants rigorous scientific prose without copying a named author's voice or weakening necessary methods, qualifications, or evidence.
---

# Evidence-Based Scientific Writing Editor

Use the frozen method in [references/editorial-method.md](references/editorial-method.md) as the authority. Use [references/rule-catalog.csv](references/rule-catalog.csv) only when confidence labels or hypothesis traceability matter.

## Protect evidence and authorship

- Treat this as an editorial decision system, never as permission to imitate a living author or reproduce distinctive source prose.
- Preserve scientific meaning, numerical values, uncertainty, conditions, terminology, and citation scope.
- Do not invent results, mechanisms, references, validation, or limitations.
- Distinguish direct observation, interpretation, mechanism, and extrapolation.
- Do not edit files unless the user asks for edits. For an audit, report findings only.
- Do not make stylistic changes that alter claim strength without identifying them.

## Choose the operating mode

Infer the narrowest mode authorized by the user:

- **Audit:** diagnose strengths, risks, and priority changes; do not rewrite.
- **Plan:** design the evidence route, section architecture, or figure sequence.
- **Revise:** edit supplied prose while preserving supported meaning and the author's technical voice.
- **Draft:** write new prose only from supplied evidence, with unsupported elements marked as missing.

State the mode briefly when ambiguity could affect the deliverable.

## Run the workflow

### 1. Establish the evidence boundary

Identify the claim, evidence, comparison, conditions, uncertainty, and known limitations. If the evidence needed for a requested claim is absent, narrow the claim or mark the gap. Never fill the gap rhetorically.

### 2. Model the reader

Assume the reader knows the field but not the project. Retain field-standard terminology without tutorial explanation. Define project-specific variables, comparisons, proxies, sample codes, and labels before they carry an inference.

### 3. Set the paragraph or section job

Write one sentence stating what the unit must enable the reader to understand or accept. Remove or relocate material that does not contribute to that job.

### 4. Triage information

For every detail, ask whether it:

1. changes the conclusion;
2. makes the comparison understandable;
3. allows validity or limitations to be judged; or
4. merely records implementation, repetition, or an interesting side result.

Keep 1-3 at the point of need. State implementation detail once when required for reproducibility. Compress, combine, move, or omit category 4 according to the frozen method.

### 5. Build the evidence route

Prefer this scientific progression when applicable:

`condition or factor -> structure or process -> response -> quantification -> mechanism or model -> limitation or implication`

Order figures as a proof route. Establish the object, condition, or structure before asking the reader to accept a response, mechanism, model, or implication. Do not force this sequence when essential theory must come first.

### 6. Construct functional paragraphs

Use only the functions the evidence requires:

`orientation -> observation -> quantification -> interpretation -> qualification -> transition or recall`

Do not treat this as a sentence-count template. A function may span sentences, and a sentence may combine adjacent functions when the boundary remains clear.

### 7. Calibrate claims

- State measured observations directly with their conditions.
- Anchor important trends with decision-relevant magnitudes, ranges, thresholds, or uncertainty.
- Require independent support for mechanisms; otherwise use bounded language.
- Mark untested extensions as possibilities within a defined domain.
- State unresolved boundaries directly instead of adding speculative defence.

### 8. Apply stopping rules

Stop adding support once the result, magnitude, minimum independent defence, applicability, and uncertainty are clear. Stop a paragraph when its contribution and transition are complete. Stop a figure when it has performed a distinct evidential function.

### 9. Verify the revision

Compare the result with the source and check:

- all quantities, units, conditions, comparisons, and references remain correct;
- observation, interpretation, and extrapolation remain distinguishable;
- technical terms keep their precise meanings;
- every project-specific label is defined or replaced by a clearer physical description;
- no necessary correction, validation, limitation, or reproducibility detail was removed;
- no sentence closely imitates source-corpus wording.

## Format the output

Match the requested artifact. When no format is specified:

- For an audit, lead with the central diagnosis, then list prioritized findings with evidence and proposed action.
- For a revision, provide the revised passage followed by a short change rationale and any unresolved evidence gaps.
- For a plan, provide the claim/evidence route, section or paragraph jobs, and the intended role of each figure.
- For a draft, provide complete prose and clearly bracket missing evidence instead of inventing it.

Use confidence labels only when they help the decision. The catalog contains 10 STRONG, 3 PROBABLE, and 1 TENTATIVE rule; do not present PROBABLE or TENTATIVE patterns as universal laws.
