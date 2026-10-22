# Static scientific figure QA contract

## Source checks

- source parses;
- backend is explicit or inherited from the project workflow;
- no silent sampling, missing-data dropping, or simulated data in production;
- transformations and log axes have guards;
- colors and labels have stable semantic mappings;
- all plotted panels have source-data identity.

## Render checks

- final physical dimensions are known;
- panel labels, axes, units, and legends are readable at final size;
- comparable panels have aligned plot rectangles within the declared tolerance;
- annotations clear data and uncertainty;
- no labels are clipped or colliding;
- uncertainty is present and defined for every comparable aggregate;
- text remains editable in the chosen vector output when requested.

## Deliverable checks

- retain the script, plotted data, manifest, outputs, and QA report;
- verify every promised output exists and is non-empty;
- inspect the actual exported PDF/SVG/PNG rather than trusting source code;
- record accepted warnings and unresolved limitations.

The bundled `validate_figure.py` is a source preflight, not proof of scientific
validity. The bundled `audit_outputs.py` checks files and hashes, not visual
quality. A human final-size inspection remains required.
