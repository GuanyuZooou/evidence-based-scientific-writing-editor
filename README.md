# Evidence-Based Scientific Writing Editor

English · [简体中文](README.zh-CN.md)

**Decide what to write when your figures tell only part of the story.**

A Results paragraph can read well and still claim a mechanism the experiment never tested. A figure can be technically sound and arrive too late for the reader to understand the comparison. I started this project around a question that comes up when writing from data. What can I ask readers to conclude from the evidence I have?

This Codex Skill puts that decision before sentence-level polishing. It helps you choose what to report, lead readers through the evidence, match each claim to what was tested, and stop once readers can judge the result and its limits.

[Work through an example](examples/04-water-uptake/README.md) · [Install and use](#install-and-use) · [Read the method](#the-method-in-plain-language)

## Try one editorial decision

**Fictional teaching example.** A draft says, “The coating sealed the pores and made the tiles waterproof.” In a ten-minute test at 23 °C, coated tiles took up less water per exposed area than uncoated tiles. The study measured water uptake.

Which part would you keep in Results?

<details>
<summary>Reveal the edit and its reasoning</summary>

> After 10 min at 23 °C, coated tiles took up less water per exposed area than uncoated tiles.

The reported comparison supports lower short-term uptake. Pore sealing is a mechanism that would need separate evidence. Waterproofing would require tests beyond this comparison. The full revision keeps the values, units, variability, sample count and exposed-face setup. [Check the fictional evidence and the full edit](examples/04-water-uptake/README.md).

</details>

[See how a figure sequence changes what readers can infer](examples/05-light-sensor/README.md) · [Browse all examples](examples/README.md)

## Choose a mode

| Mode | Use it when | What you get |
| --- | --- | --- |
| **Audit** | You have a draft and want to know where the argument overreaches or loses the reader. | Prioritised findings tied to the supplied evidence. Ask for an evidence ledger to see the basis and limits of each consequential claim. Your prose stays as supplied. |
| **Plan** | You have results, figures or captions and need a section outline or figure order. | A proposed reading sequence, the job of each figure or paragraph, and any evidence the sequence still requires. |
| **Revise** | You have a passage you want to change. | A revised passage, reasons for consequential edits, and open evidence gaps. The revision preserves supported meaning, values, uncertainty and technical terms. |
| **Draft** | You have evidence and notes but need a first passage. | New prose grounded in those materials, with square brackets marking missing evidence needed for a claim. |

## Install and use

With Git and Codex available, clone the repository once. Run the commands for your shell from the project where you want to use the Skill. The clone goes in your home directory and the complete Skill folder goes in `.agents/skills` in your current project.

**Windows PowerShell**

```powershell
git clone https://github.com/GuanyuZooou/evidence-based-scientific-writing-editor.git "$HOME/evidence-based-scientific-writing-editor"
New-Item -ItemType Directory -Path ".agents/skills" -Force | Out-Null
Copy-Item -Recurse "$HOME/evidence-based-scientific-writing-editor/skills/evidence-based-scientific-writing-editor" -Destination ".agents/skills"
```

**macOS or Linux**

```bash
git clone https://github.com/GuanyuZooou/evidence-based-scientific-writing-editor.git "$HOME/evidence-based-scientific-writing-editor"
mkdir -p .agents/skills
cp -R "$HOME/evidence-based-scientific-writing-editor/skills/evidence-based-scientific-writing-editor" .agents/skills/
```

For all your projects, copy the folder to `~/.agents/skills` instead. Open Codex in the project and select the Skill with `$` or paste a prompt below. Restart Codex if it does not appear. [Codex Skill discovery and installation](https://developers.openai.com/codex/skills).

Supply the passage, figure or table, and the conditions or controls needed to read it. To practise with public material, use the [fictional tile evidence](examples/04-water-uptake/README.md). For your own work, attach only material you have permission to share with your Codex environment.

**Audit**

```text
Use $evidence-based-scientific-writing-editor to audit the attached Results paragraph against the supplied table and methods notes. Show the evidence and limit for each main claim. Do not rewrite the paragraph.
```

**Plan**

```text
Use $evidence-based-scientific-writing-editor to plan a Results section from the supplied figures and captions. Give each figure a job and name the comparison the reader needs before each inference.
```

**Revise**

```text
Use $evidence-based-scientific-writing-editor to revise the supplied paragraph. Preserve the comparison, values, units, uncertainty, and test conditions. Explain any change in claim strength.
```

**Draft**

```text
Use $evidence-based-scientific-writing-editor to draft one Results paragraph from the supplied evidence. Use a bracketed note for any missing evidence needed to make a claim.
```

## The method in plain language

Write for someone who knows the field and is seeing your project for the first time. Define the particular comparison where it matters. Use numbers that help readers judge the result. Keep a correction, assumption or limitation wherever removing it would change that judgement.

Lead with what you observed. Give a proposed explanation the strength that its independent support warrants. Stop adding text when the result, its magnitude, the basis for the interpretation, and the conditions and uncertainty are clear.

- [All 14 rules in plain language](docs/rules.md) · [Original rule catalog and confidence labels](skills/evidence-based-scientific-writing-editor/references/rule-catalog.csv)
- [Frozen method](skills/evidence-based-scientific-writing-editor/references/editorial-method.md) · [Skill entry point](skills/evidence-based-scientific-writing-editor/SKILL.md)
- [Evidence ledger](skills/evidence-based-scientific-writing-editor/assets/evidence-ledger.md) · [Figure plan](skills/evidence-based-scientific-writing-editor/assets/figure-route.md) · [Revision report](skills/evidence-based-scientific-writing-editor/assets/revision-report.md)
- [Behavioural evaluation cases and rubric](evaluation/README.md)

## Learn a method from a set of papers

[Distill Scientific Writing Method](https://github.com/GuanyuZooou/distill-scientific-writing-method#readme) starts with a defined set of papers and tests what editorial decisions can be learned from them. This Editor starts with your evidence and helps you apply editorial judgement to your own work. The two Skills run independently. You can bring a reviewed rule from the extraction into a separate editing task as context.

## Who shaped the project

I am Guanyu Zou, the project maintainer. I defined the writing question that guides this Skill and set the priorities for the public method. An edit should be traceable to evidence, preserve the details a reader needs to judge it, and stop when further changes would add little. I specified compatibility, bilingual and publication-boundary checks for this release. Codex helped prepare the public documentation and teaching cases and ran the release checks. The behavioural checks used synthetic material. Researchers remain responsible for judging the evidence and approving the wording of their own papers. [Original Skill](https://github.com/GuanyuZooou/evidence-based-scientific-writing-editor/commit/9421eb47414f88fedcc6c0d7bc4a332c2d5ea15b) · [Release review](https://github.com/GuanyuZooou/evidence-based-scientific-writing-editor/pull/1).

## Publication boundary

The public materials are the portable method, its frozen rule catalog, reusable templates and fictional teaching cases. Private manuscripts, source papers used to develop the method, supervision records and distinctive source prose are outside the release. Use the method to make defensible editorial decisions and preserve the author's scientific meaning and voice. Each researcher should verify the scientific judgement in context. The source corpus is concentrated in materials and composites research. Broader disciplinary transfer still needs testing. [Method and evidence qualifications](skills/evidence-based-scientific-writing-editor/references/editorial-method.md).

MIT licence. [LICENSE](LICENSE).
