# Figure contract

Before writing plotting code, create a compact contract:

```text
Core conclusion: one sentence with a verb.
Results-level question: what decision does the figure support?
Archetype: quantitative-grid | schematic-led-composite |
           image-plate-plus-quant | asymmetric-mixed-modality.
Backend: the language that owns drawing, preview, export, and visual QA.
Final size: physical width/height and target journal if known.
Panel map: each panel's question, evidence role, and necessary comparison.
Evidence hierarchy: hero, primary, control, orthogonal, boundary.
Replicate unit: what n means and how technical repeats are handled.
Statistics: center, spread/interval, test, correction, and source table.
Transformations: normalization, scaling, filtering, and exclusions.
Reviewer risk: the most likely alternative explanation or visual ambiguity.
```

Use the necessity test for every panel:

1. What unique inference disappears if this panel is removed?
2. Does it establish, advance, qualify, or bound the figure-level claim?
3. Is it a distinct evidence role rather than the same result under a new
   metric, threshold, or visual encoding?

If the answer is no, merge it, move it to supplementary material, or remove it.
Do not choose panels by counting available tables. Choose them by the claim
they can support.

For matched observations, decide whether the claim is about paired changes.
Overlapping marginal distributions can hide a consistent within-unit effect;
use paired differences when the scientific design is paired.
