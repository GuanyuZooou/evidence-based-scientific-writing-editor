# Which figure should a reader see first?

English · [简体中文](README.zh-CN.md) · [All examples](../README.md) · [Project home](../../README.md)

**Fictional teaching case.** The equipment, figures, values and prose were created for this demonstration. The figure descriptions below supply the entire fictional record.

## Before

> Figure 1 proves that the hood eliminates stray light over the operating range. Figure 2 shows the apparatus, and Figure 3 gives the light source and the sensor reading under one bench condition.

Would you start with the largest difference or with how it was measured?

## Evidence supplied

- **B1 · Fig. 1, effect size.** Under side illumination, the indicated-to-reference difference fell from 18 ± 2 lx without the hood to 5 ± 1 lx with it. These are means ± sample SD from three independent runs per configuration.
- **B2 · Fig. 2, bench setup.** An overhead lamp set the target at 100 lx, checked with a shielded reference meter. The same sensor and firmware were used with and without an opaque hood. The side lamp had one fixed position and intensity.
- **B3 · Fig. 3, comparison with the side lamp off.** At the same 100 lx target, the mean indicated-to-reference difference was within 2 lx of zero in each hood configuration. The same number of independent runs was used.
- **B4 · Coverage.** Only one target level and one side-lamp position and intensity were tested. The supplied evidence contains no optical-path measurement.

## After

**Proposed order using the original figure numbers**

**Fig. 2** Define the comparison → **Fig. 3** Establish the side-lamp-off baseline → **Fig. 1** Quantify the difference with the side lamp on

> We compared the same sensor with and without an opaque hood at a reference level of 100 lx (Fig. 2). With the side lamp off, the mean indicated-to-reference difference was within 2 lx of zero in both configurations (Fig. 3). With the side lamp on, the difference was 18 ± 2 lx without the hood and 5 ± 1 lx with it (mean ± sample SD, three independent runs per configuration, Fig. 1). The hood reduced the indicated-to-reference difference at the tested side-lamp position and intensity.

## Why this order?

| Editorial decision | Evidence and boundary |
| --- | --- |
| Set up the comparison first. | B2 defines the 100 lx reference, the change in configuration and the shared sensor and firmware. Keep this information where the comparison first appears. |
| Show the baseline before the effect. | B3 tells readers how the two configurations read when the side lamp was off. The within-2-lx statement describes the observed means. A formal equivalence claim would need more evidence. |
| Quantify the change and give its boundary. | B1 supports a smaller indicated-to-reference difference in the hooded setup, including a residual difference. B4 limits the claim to one target and one side-light condition. The optical path and performance across an operating range remain unresolved. |

The baseline earns a place in Results because it helps interpret the difference with the side lamp on. Once the bench comparison, variation and coverage are clear, the paragraph has done its job. [See R06–R10 and R12](../../docs/rules.md).

Give **Evidence supplied** to Plan and ask what the reader needs before each inference. [Copyable prompts](../../README.md#install-and-use).
