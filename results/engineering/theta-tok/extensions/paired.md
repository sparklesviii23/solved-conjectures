# Row-binned geometric restriction

(c) 2026 Vlad-Andrei Pomirleanu

## Scope

This is a secondary timing study designed after inspection of the original T4 timings. All original rows remain in place. The secondary estimand is the median paired ratio of raw elapsed time to accelerated elapsed time. A second ratio uses the enrolled lifted implementation in the numerator. The primary timing remains unchanged, even if the secondary implementation wins.

This study targets the time between input acquisition and completion of fine-site correction. Every method starts from the same observation, uses the original coefficients and returns a full coordinate array. Dataset loading, file verification, metric alignment, display projection and the mesh chain check are outside this interval. All restrictions, moment construction, chart assembly, stress iterations, lifting tape coding, prolongation and final synchronization used in inference are inside. Process peaks additionally include loading and checks. The recorded methods are

- `raw`, the original fine-site pipeline.
- `enrolled`, the original lifted pipeline.
- `binned`, the lifted pipeline with three numerical routines replaced in an isolated process.

## Replacement contract

Assign each undirected edge to its smaller group label by counting and stable scatter. For a fixed row, accumulate the three sums of mass, weighted distance and weighted squared distance for each larger label. Visit distinct labels in ascending order. Emit the same ordered pair, average distance and mass as in the dense sort. A collapsed edge contributes its entire second moment to the additive constant. The remaining contributions are squared-error residuals. The constant never enters the predictor. Check its relative difference against the earlier result, with denominator at least one.

The other two routines sum channels in observation order and construct each ordered local frame by short-circuiting the same candidate sequence at the second independent vector. Binary64 accumulation, rank thresholds and basis orientation remain fixed. Reassociation of long reductions can change the last bits of intermediate moments. For this reason, exact equality is tested independently for internal lattice words, Schur pivot indices and every final Cartesian word. No speed conclusion about interchangeable implementations is drawn if a final coordinate digest differs. The auxiliary constant is reported separately. Synthetic qualification covers empty edges, collapsed edges, irregular degrees, rank loss and random inputs.

## Registered comparisons

Run 7K00, 4V88 and the 1,048,576-site scan at seeds 13, 29 and 53. Run three replicates of each seed. Rotate starting method by seed index plus replicate modulo three, so each method occupies each position once per seed. The 81 measurements use fresh processes and a common 64-row warm-up. No thermal exclusion, result filtering or refit is allowed. Report all paired ratios, their medians, observed ranges and counts above one. The primary estimates are conditional on this machine, input and ordering. The nine paired observations per case share data and coefficients.

`./extensions/paired.py --check` validates the stored secondary comparisons. `./extensions/paired.py --replay` repeats the complete paired study, checks the coordinate hashes, and permits elapsed times to vary. It requires the same environment and compiled primary libraries as `./verify_release.py --replay`. The separate `paired.sha256` covers this protocol, the driver and the numerical implementation before any secondary case is run.
