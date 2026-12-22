(c) 2026 Vlad-Andrei Pomirleanu
# Release handoff

## Environment

The host is an Apple M4 Pro with 25,769,803,776 bytes of unified memory. The recorded system version is macOS 26.4.1, build 25E253. The compiler is Apple clang 21.0.0. The execution environment contains Python 3.12.14, MLX 0.32.5, NumPy 2.5.5, SciPy 1.18.1, PyTorch 2.15.0, Gemmi 0.7.5, Pillow 13.0.0 and ReportLab 5.1.3. The figure checks use Poppler 26.11.0 and the system Helvetica Neue collection. The programs use the existing local interpreter. They do not create an environment.

The custody inventory covers all roots named in [the starting record](protocol/custody.json). Its companion binary inventory stores directory, file and link entries with hashed relative names. A byte change, added file, removed file, changed link target or directory change can invalidate the comparison. The check reads the inventory again at replay and publication. Leave system-generated files in the protected trees untouched. The release checker cannot repair those trees.

## Source and inputs

- [Protocol](protocol/criteria.json) contains the orders, geometry conventions and thresholds. [Contract](scripts/contract.py) binds example identities, batch draws, rates, stored states and target archives to the prior records.
- [Geometry](src/v3/geometry.py) builds the permutation, nearest rows, spatial index, chosen pivots and inverse starting matrices. [Projection](src/v3/schur.py) and [neighbor features](src/v3/near.py) evaluate the live kernels. [Localized integral](src/v3/compact.py) contains the Metal radial calculation and derivatives.
- [Network](src/v3/network.py) defines all trainable arrays. [One-slab calculation](src/v3/operator.py) contains the small-order loss and direct second-derivative comparison. [Stream](src/v3/stream.py), [windows](src/v3/windows.py) and [global rows](src/v3/global_rows.py) perform the bounded sweeps.
- [Qualification](scripts/checks.py) checks the source-specific receipts. [Independent CPU calculation](tests/torch_cpu.py) uses a separate implementation of the operator. [Physical checks](tests/physical.py) include the component decomposition and the uncentered shift. [Historical spot checks](scripts/legacy.py) use the old kernels in a separate process with the v3 cache.
- [Training](scripts/train.py), [measurement](scripts/evaluate.py) and [reconciliation](scripts/matrix.py) separate selection from the comparison. [Tables](presentation/tables.py) and [plates](presentation/plates.py) read the recorded values.

The N2 archives remain under `../schur-operator-bench/results/targets/N2`. The external model states are read from that release and from `../schur-operator-v2/results/fits/N2`. Historical evaluation records and field arrays come from the v2 release. Original structures come from the protected data directory under `../theta-net-v4`. No copy of an earlier target, raw structure or selected weight archive is required.

## Commands used for this release

Run from the root of this directory. The order below is the original build sequence. In a published directory start with the last command.

```sh
./verify_release.py --precheck
./verify_release.py --run
./verify_release.py --replay
./verify_release.py --render
./verify_release.py --publish
./verify_published.py
```

Before enrollment the first command ran the development gates. It checked the read-only inventories and left the test decoder closed. The second command enrolled all code, protocol files and qualification receipts. It reconstructed the 53 input identities, checked one past prediction and read the available historical regions. It trained only the six named variants. A completed fit is checked before reuse. A partially completed fit has no saved optimizer state.

After enrollment, precheck validates the frozen receipts. A new replay recomputes 414 new predictions, including the three-direction displacement checks on the 16 test cases. The disposable timing updates are not repeated. The first successful replay stores the comparison records. Later calls check predictions without replacing the sealed receipts. The render command creates the per-seed tables and plates from recorded values and verifies the plate ledger if one exists. Publication requires the six reports and the successful replay. The published verifier checks the release files, both table transcriptions, every plate and the current protected inventories. It performs no fit.

## Reading the files

Each selected state is stored in `results/fits/N2/<variant>/<seed>/weights.npz` alongside `fit.json`. Check the selected step and trace before interpreting the result. The final state digest can differ from the selected digest. A new evaluation file at `results/evaluation/<variant>/<system>_<sites>.json` contains three seed records, shared preparation, synchronization times, memory observations and output digests. A missing historical measurement is retained as a capacity exclusion. The decimal memory unit GB uses 10⁹ bytes. The free-space floor uses $2^{30}$ bytes per GiB.

The two new field archives in `results/predictions` hold raw seed-13 v3-32 values in input order. The first column is potential and the last three columns are the polar force. They contain no reference arrays. The publication directory contains the vector originals and rasterized copies for each palette. The output CSV uses display names for v1. The source directory keys for those two models are `SchurOp-16` and `SchurOp-32`.

Mutable caches and local logs stay in `.work`. They are excluded from enrollment and the release manifest but included in the live workspace budget. If a check fails, keep the failing files for diagnosis. An altered implementation needs a separate experiment and new enrollment. A receipt from this run is valid only for its recorded inputs and implementation.

## Recorded identities

| Item | SHA-256 |
|---|---|
| v2 release manifest | `bed013c1baa7749931d9693a4acf3d73748eff4f2e82498e027959fd89368227` |
| v2 source inventory | `20bde1a9c37d328442efee7fb5a337c26d843e4f8e48ce413a11f336d315ae2b` |
| v3 source inventory | `01eae4e4e1d60db9f3afe6b880f4b16c8bcf4f32a5fc1c39bd92e262a391230a` |
| N2 registry identity vector | `31d9b7585a2bafaaafd3b4a3dcd9ef6a81d961c99fb143f003555205f3036c53` |
| Post-enrollment v2-32 prediction, aSi 512, seed 13 | `dc0f5d02cafd1fdf2c2616072fa880ec567c494f8091c606160c9486525b4fa4` |

The registry identity vector hashes the canonical map from name to the four stored input, archive, reference and binary64 identifiers. It does not contain reference arrays. The authoritative checksums of the reports are in [RELEASE.sha256](RELEASE.sha256).

## Exposure audit

Training input digest    `7d019eecc013399c94ccbd771cff7acc329e891ab0d6f06aaacaf4ed87a2fb16`

Validation input digest    `ab12fd964e0e7cb04cad597a3b6b8d0cb04b06d01c5225f3e46f8b88294e4e9d`

| Seed | Schedule SHA-256 | Exposures SHA-256 |
|---|---|---|
| 13 | `f5a497d511990c8728ba5ebe84e183f12ce3fd6c4daca9b13c8d9448e2106486` | `822533e16529cf8abd4b11b5ca6fc87f61e25df37398165c1b6d3bf30cbc2e89` |
| 29 | `eec2360b7c90fabcff11b602d9351d4dd4532ad0202873dc8d40337d1ae8c564` | `1eebe482f8e6a07991b716e018337c4ccb87c6a13904d2ba5054423ea3c6da90` |
| 53 | `e9ee0701b61830d33051cf47d2c0202ced068c9acc663f659d9ee72d0aeb19ef` | `da2c64e590519a017db1ac8cfb4ef6f27ed0b550ac78c002b1007664b9c8594c` |

The schedule hash covers the 4,000 ordered crop and draw pairs. The exposure hash incorporates the N2 input marks and seed, the same sequence and each binary64 learning rate. The crop-size cycle is 512, 1,024, 512, 2,048. A cycle is repeated 1,000 times. All updates use one crop. Global clipping limits the gradient norm to one. AdamW uses a 100-step linear warmup to 0.00028, then a cosine schedule to 5% of that rate, decoupled decay 0.01, moment factors 0.9 and 0.99, and denominator offset 10⁻⁸. The first strict minimum of 17 validation measurements, including update zero, determines the stored state.

## Recovery during execution

The host restarted during Det16, seed 29. The first ten completed fit records and the enrollment digest were present after restart. Running the same `--run` command validated those ten archives and restarted that seed from the initial state. Its first validation loss agreed with the value logged before the interruption. The interrupted process left no selected checkpoint. See [the research record](research.md) for the boundary of the available evidence.

## Reading the field maps

Plate 4 uses the archived seed 13 fields in original input order. For each structure the first two principal axes give a common projection. Every occupied cell of a 110 × 58 grid is drawn as a vector square. The upper rows display mean signed potential. Below them, the reference column displays the mean force magnitude and the prediction columns display the mean length of the three-dimensional force error. The norm is taken before the cell average. Limits use the 98th percentile of the absolute reference cell means. Saturated cells can have different underlying values. All depth information is pooled in the map. The regional tables instead use three-dimensional distances before projection.

The last point of plate 3 changes both order and geometry. A line segment between silicon and the scan does not give a scaling exponent for a single distribution. Plate 3 compares medians of the larger of the two per-seed memory peaks. The numerical results also give maxima over seeds.

## Plate and table inspection

Each light and dark PNG was inspected as a full page. All eight views had clear labels, separated headings, legible table entries and intact footers. The numerical label check found zero overlapping bounds among 1,082 labels. The smallest measured type size was 8.80 points. The originals are 5,200 × 3,692 pixels at 300 dpi. All eight single-page PDFs have embedded Helvetica Neue type and zero raster objects.

The four closest validation traces on plate 1 and several silicon curves on plate 2 nearly coincide at the displayed scale. Their differences are easier to compare in the tables. Plate 3 uses distinct markers where the memory curves meet. In plate 4 the small errors of v3-32 are low contrast by construction because the scale is shared with the reference magnitude. Use the printed relative errors alongside the maps.

An independent transcription check recomputed all five whole-field metrics and both subsets directly from the saved seed 13 fields for v1-16, PaiNN, v2-32 and v3-32 on each of 7K00 and the scan. Each prediction and target digest was checked before the arithmetic. The check used binary64 Euclidean norms and a separate nearest-neighbor query. It required no new model evaluations. The largest relative discrepancy was below 1.6 × 10⁻¹⁶. Recombining the 84 regional rows in pairs recovered the whole-field component MAE, mean cosine and RMSD in 126 comparisons within 3 × 10⁻¹⁶ relative error. The RMSD recombination uses population-weighted squared values before the square root.

## Additional arithmetic checks

The comparison tables were read back independently against the two published CSV tables. All 4,908 displayed measurement cells matched to the printed precision, including 127 unavailable entries. Of these, 125 are absent displacement scores on scaling-only inputs and two are unavailable update times. The independent reading also checked 1,412 entries across the 19 tables in the results report, 230 entries in the development and displacement tables of the research record, and 42 numerical entries in the introductory comparison.

Using the stored energy differences and force projections, a separate Euclidean norm calculation recomputed all 852 test residuals from 2,556 pairs of directional terms. The largest absolute discrepancy was below 4.5 × 10⁻¹⁶. The smallest sum of the two norms was 1.27699. The small denominator offset in the definition therefore has negligible effect on these observations.

All 18 new selected archives were checked for finite binary32 values, array count by scalar total, integrity, exact schedule and exposure identity, stored step numbers and first strict validation minimum. These span 306 recorded validation events. The 414 disposable supervised updates each report a changed parameter state and gradients covering the same 750,657 scalars. No disposable update replaced the selected state.
