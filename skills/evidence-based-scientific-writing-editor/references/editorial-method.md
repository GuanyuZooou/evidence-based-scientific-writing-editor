# Frozen editorial method

This is an operational reference distilled from a bounded scientific-writing corpus. It is not a guide to imitating an individual voice, copying sentences, or claiming that these features are unique to any author.

Core principle:

> Make the reader perform the necessary scientific reasoning, not the authors' internal bookkeeping; retain the complexity required to support the conclusion, and remove complexity that does not change understanding, validity, or the conclusion.

## Reader model

- Assume that the reader understands the field.
- Assume that the reader does not know the specific project.
- Explain how a comparison was constructed, what a variable means, and why a derived quantity matters when first needed.
- Do not force the reader to decode project-internal identifiers, route names, legend abbreviations, or terminology.
- Lower the communication barrier without reducing scientific precision.

## Naming and terminology

- Prefer a direct physical description such as "vary X while holding Y constant."
- Introduce a short manuscript-specific label only when it denotes a stable concept that will recur.
- At first use, define how a label is constructed, what it means physically, and why it is needed.
- Keep sample codes in figures, tables, and experimental matrices when useful, but do not let a code replace the physical description in the main text.
- Use a technical term only in its technical sense.

Rapid test: if removing a label makes the direct description easier to understand, remove it. Retain it when it is a clearer shorthand for a recurring, defined scientific object.

## Information selection

| Information type | Main-text treatment |
|---|---|
| Changes the central conclusion | Present in a figure or table and discuss explicitly. |
| Makes the comparison understandable or validity assessable | Define before the result and give minimum sufficient validation. |
| Is only an implementation detail, repeated curve, or intermediate output | State once; move to Supplementary Information when necessary. |
| Is true but changes neither understanding, confidence, nor conclusion | Do not give it a full paragraph; mention briefly or reserve for future work. |

Do not give information narrative weight merely because it exists.

## Detail and quantification

- Use numbers to anchor thresholds, ranges, orders of magnitude, differences, or uncertainty.
- Do not translate every plotted point into prose.
- Put a number in the abstract when it is part of the conclusion.
- Retain methodological and modelling detail until the work is reproducible, its applicability can be judged, and the interpretation is supported.
- State a normalization, correction, or assumption early when omitting it would cause the comparison to be misread.

## Minimum sufficient defence

| Intended statement | Minimum support |
|---|---|
| We observed X | A defined condition and a figure, table, or measurement. |
| The trend or threshold is X | Direction, decision-relevant magnitude, and a fit or uncertainty estimate when required. |
| This may be because X | Evidence beyond direct observation, with bounded language. |
| This may extend to X | A defined application domain and explicit treatment as an untested possibility. |
| This remains unclear | A direct boundary statement and next step, without a speculative detour. |

Stop defending a claim when the reader knows the result, its magnitude, the critical limitations, and why the interpretation is reasonable, and further defence would not change that judgement.

## Section architecture

### Abstract

1. Identify the subject and what was done.
2. State the key evidence or methods.
3. Report the two or three most important findings.
4. Give one bounded statement of significance.

Use background only to locate the problem. Avoid manuscript-specific terminology that cannot be understood without the main text.

### Introduction

1. Present directly relevant field background.
2. Identify the specific unresolved problem or contradiction.
3. Explain why existing work cannot resolve it.
4. State the comparison, objective, and evidence route.

Retain broad societal context only when it materially changes the study's significance.

### Methods and theory

- Describe the materials, conditions, models, and variables required to reproduce the result and judge the comparison.
- Define equation quantities and physical meanings before using them for inference.
- State implementation variables once when they exist only to achieve the comparison.
- Give sufficient theory and validation when the method or model is itself part of the contribution.

### Results and discussion

Organize around the scientific question rather than an instrument list or experimental chronology:

`condition or factor -> structure or process -> response -> quantification -> mechanism or model -> limitation or implication`

A paragraph may: orient the reader, report the observation, quantify it, interpret it, qualify it, then transition. Do not collapse observation, interpretation, and extrapolation into one unmarked assertion.

### Conclusions

Compress the demonstrated evidence route. Identify future work and practical implications as outside the demonstrated result rather than blending them into a new finding.

## Figure-led storytelling

Each main-text figure should do at least one job:

- show the object, condition, or comparison;
- provide direct evidence for a claim;
- test an interpretation;
- show a limitation, boundary, or counterexample; or
- establish evidence that will be recalled later in a causal connection.

Captions identify the evidence by defining samples, panels, axes, fits, uncertainty, and scale. Main text explains what it shows, why it matters, and where interpretation is limited. Judge clarity by panel function, not panel count.

## Anti-patterns

- Unexplained project-internal labels carrying the argument.
- A manuscript-specific term carrying the abstract or central conclusion before definition.
- An uncorrected quantity or intermediate artefact dominating the scientific narrative.
- Every curve, number, or conceivable reviewer defence appearing in the main text.
- A mechanism presented as directly measured when it is inferred.
- Conditions, corrections, validation, or limitations removed in pursuit of brevity.
- Clarity reduced to fewer technical terms, figures, equations, methods, or shorter sentences.

## Decision test

1. Would removal change the central conclusion? Retain in the main text.
2. Would removal make the comparison, variable, or derived quantity unintelligible? Explain before first need.
3. Would removal prevent judgement of validity, corrections, or limitations? Retain the most direct validation.
4. Is it only an implementation detail? State once unless it changes the conclusion.
5. Is it a repeated figure, complete matrix, or intermediate output? Combine, compress, or move it.
6. Is it included only because it is interesting? Do not give it a paragraph unless it changes understanding, confidence, or conclusion.

## Stopping rules

- **Claim:** stop when observation, decision-relevant magnitude, minimum independent support, applicability, and uncertainty are clear.
- **Paragraph:** stop when the reader knows why it exists, what it adds, and how it advances the argument.
- **Figure:** stop when it has completed its distinct narrative function.
- **Paper:** stop when the narrative reaches a testable conclusion and remaining information would not change scientific judgement.

## Final self-check

- Does the text assume field knowledge but explain project knowledge?
- Is each manuscript-specific term defined before use?
- Does each figure perform a clear narrative function?
- Does figure order establish condition or structure before consequence or interpretation?
- Does each reported number change understanding or judgement?
- Are observation, interpretation, and extrapolation distinguished?
- Are necessary corrections, validation, and limitations retained?
- Is an implementation detail being presented as a scientific finding?
- Has genuinely repetitive material been moved, combined, or compressed?
- If a paragraph disappeared, what would the reader no longer know?

## Evidence qualifications

1. Multi-author papers do not establish that every sentence was written by one person.
2. Clarity does not mean short sentences, few figures, few equations, or sparse methods.
3. The source corpus is concentrated in materials and composites research; cross-disciplinary transfer should be tested, not assumed.
