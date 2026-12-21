(c) 2026 Vlad-Andrei Pomirleanu

# Local handoff

## Start with the numerical record

[RESULTS_THETA_V4.md](RESULTS_THETA_V4.md) reports the registered thresholds, all six families, zero-displacement comparisons and paired ablations. The [aggregate file](results/theta_v4_measurements.json) retains standard deviations. Each row in [the case directory](results/tests) retains the individual seed measurements. [Research notes](research.md) state which conclusions the observations support. [The derivations](MATHEMATICS_THETA_V4.md) state the arithmetic conventions.

## Verify the bytes and computations

Run these commands from the release root.

~~~sh
./verify_published.py
./verify_release.py --replay
~~~

The first command verifies the public roster, enrollment, historical trees, fitted states, case records, aggregate and plates. The second command also repeats the 12 full training updates, sequence comparison, all physical predictions, scores, removal experiments and display samples. It compares prediction bytes, supervised gradients and updated coefficient hashes. It excludes elapsed time, memory samples and storage readings from the equality check. These quantities describe the original run.

An enrolled `--precheck` validates the recorded qualification against the active source and archive fingerprints. A new enrollment, a new fit and publication are disabled in a published directory. Fitting is a wall-clock experiment. Replaying a selected checkpoint avoids assuming a second timed run would complete the same number of updates.

All temporary products belong to `.work/`. The public list excludes this directory and the list itself. A SHA-256 entry for the attribution notice is part of the archive and source rosters. Each coefficient and coordinate archive carries the ownership string as its ZIP comment. Compressed scientific source files retain their original terms. Consult [the source register](protocol/sources.json) for file identities and repository locations.

## Enrollment and historical custody

| Inventory | Scope | SHA-256 |
| --- | --- | --- |
| [Historical snapshot](protocol/custody.json) | Nine protected trees | `407f643442aba52cf11515141a0b14fb78be2c4c737f2be7ebb916a02dc3efce` |
| [Previous source](../theta-net-v3/results/theta_v3_code_lock/sha256_before_runs.txt) | 251 entries | `261af12d0c896cb6a554492d12868d55fb04c3999de7a37db32e428090ed6f98` |
| [Previous release](../theta-net-v3/RELEASE.sha256) | 378 entries | `a748f0c5ef2ed49f02d5843cfc21473172562bd3d4538175ae100bfb5f02b1c3` |
| [Public data list](protocol/data_manifest.sha256) | 102 data files and one notice | `d36e778ab7320110aa17125ba7aa1004dd35c6fa0445a235a4982c703fca76b4` |
| [Source and qualification](results/theta_v4_code_lock/sha256_before_runs.txt) | 56 entries | `8fd7a362a08a68dcc4987a53586533f83b11d135c90f9339471c0ab90da42dab` |

The historical check walks 131,982 regular files with 10,597,870,222 bytes and checks 18 existing SHA-256 lists. Directory digests include relative names and link targets. The earliest planar archive has no separate release list in the protected set. Its complete tree digest provides the before-and-after comparison. The continuity inputs have two additional archive digests in [the registration](protocol/criteria.json). Those archives remain in their original location.

The public scientific cache contains 742,290,854 logical bytes. Native compressed contact blocks account for 476,617,162 bytes. Phase zero alone permits remote collection, through `scripts/fetch_public_data.py`. The acquisition phase closed before qualification. The execution boundary installs a Python audit hook and a local macOS profile that denies network access and protects adjacent workspaces. Opaque checksums do not parse measurements. Test readers verify the source enrollment before decoding their records.

The protected list covers the implementation, execution scripts, protocol, numerical tests and qualification outputs. All are read-only after enrollment. Presentation files and measurement records join the separate [publication roster](RELEASE.sha256) after execution. The publication digest is kept outside that roster to avoid a self-reference.

## Local execution environment

| Component | Recorded version or value |
| --- | --- |
| Processor | Apple M4 Pro, 12 CPU cores |
| Unified storage | 25,769,803,776 bytes |
| System | macOS 26.4.1, build 25E253 |
| Compiler | Apple Clang 21.0.0, C++20 with Metal and Accelerate |
| Interpreter | Python 3.12.14 |
| Arrays | NumPy 2.5.5, SciPy 1.18.1 |
| Local arithmetic | MLX 0.32.5 with Metal 0.32.5, PyTorch 2.15.0 |
| Structural formats | Gemmi 0.7.5, Biopython 1.88 |
| Figures | ReportLab 5.1.3, Pillow 13.0.0, Poppler 26.11.0, Helvetica Neue |

The local bootstrap uses the interpreter at `../theta-net-v2/.cache/env/bin/python`. The prior release directories and the historical data directory must stay in their recorded relative locations. No environment installation is performed. Clang builds the native library on demand. A source-derived filename selects the library under `.work/`. The numerical runtime restricts the parallel array libraries to the registered thread settings.

The RAM guard samples peak resident bytes, native device reservations and active plus cached array allocations every two milliseconds. Child processes include the parent resident allowance. The stop value is 9,250,000,000 bytes. Shared pages can be counted twice. The workspace guard charges the greater of logical and allocated bytes per file and adds directory allowances. It reserves 32 MiB below the 2.20 GB ceiling. The low-space boundary is 6 GiB free on the host. A preflight estimate reserves additional room for large writes.

## Coordinate correspondence

Every directory in `results/coordinates/` has one archive per physical case. Open it with `numpy.load` and `allow_pickle=False`. The arrays `x13`, `x29` and `x53` have shape `(n,3)` and type binary32. They contain the complete predictions in the original reconstruction frames. The case record verifies each array against its prediction digest. The smaller archives in `results/samples/` contain display subsets, including aligned reference points. They do not determine the metrics.

The 17 complete archives contain 3,827,484 site rows per state. The total counts a measured site again whenever it occurs in another case. The 51 coordinate arrays have 34,447,356 finite scalar components. All three arrays differ in each archive. The R1 archive has 445 rows for its nine grouped inputs. R2 has 8,880 rows for 500 inputs.

| Case | Coordinate unit | Index columns |
| --- | --- | --- |
| M1-Polymer | Å | `source_index` selects representative heavy atoms in the expanded, filtered assembly. `names` and `sequence` identify the observed unit. `chain_labels[chain]` gives the copied chain name. |
| M1-AllAtom | Å | `atom` and `element` give the atom label and atomic number. `owner` indexes the unit-level `names` and `sequence` arrays. `chain_labels[chain]` gives the chain. |
| M2 | nm | `chain` gives chromosome 1 through 22 or 23 for X. `midpoint_bp` gives the GRCh38 position. `contact_support` indicates a retained non-self contact. |
| M3 | Å | `source_index` gives the zero-based row of the original atomic configuration after its two header lines. `element` gives the atomic number. |
| M4 | Scan units | `source_index` gives the zero-based vertex number in the full measured mesh before decimation. |
| R1 and R2 | Å | For input `i` use `x13[offsets[i]:offsets[i+1]]` or the corresponding array of another seed. `input_sha256` identifies the grouped observation. |

## Selected coefficients and comparisons

The directory `results/fits/<task>/m<index>_s<seed>/` holds `weights.npz` and `fit.json`. The model index follows the ordering below. The coefficient array is called `theta`. Its byte digest appears in the fit record and each corresponding prediction row.

| Index | Family |
| ---: | --- |
| 0 | Dense Pairformer |
| 1 | Pairmixer |
| 2 | EGNN |
| 3 | EquivVec-Net |
| 4 | GeoLinFormer |
| 5 | Θ-Net v4 |

The fit trace columns give the update count, elapsed seconds before the validation check, average recent batch loss and validation loss. The smallest validation loss selects the retained average. The [million-site record](results/scaling/million.json) gives the coefficient hashes before and after each separate full update, block norms and timing boundaries. The full update uses fresh optimizer moments at the chosen weights.

The two resident pair tables have a combined private heap of 7,999,995,904 bytes. The reserved host and auxiliary allowance is 1.25 GB. Both tables coexist and their leading dimensions round up to eight sites. The allocation boundary is specific to this implementation and resource policy. The tests do not force exhaustion of the entire physical host.

## Independent arithmetic path

The portable [SM75 implementation](src/theta4/cuda_sm75.cu) consumes the same observed input fields, routing arrays and displacement indices. The [device checker](verify_rtx2060.py) requires a suitable local CUDA compiler, NVIDIA device and the enrolled files. It compares initialized and fitted states, tests three execution widths and checks signed integer dot products. The supplied Apple run leaves this path unexecuted. An absent compiler gives a nonzero status. There is no published NVIDIA benchmark.

## Execution history

The guarded run began after enrollment on 20 December 2026 UTC. During the final M2 fit, the free-space guard stopped execution after 53 saved fits. A subsequent volume reading was 4.54 GiB free. The local project occupied approximately 0.955 GB. A brief recovery ended during checkpoint verification on the first restart. A second reading was 4.71 GiB. Both stops returned status 96. The retained files contained no incomplete checkpoint. The interrupted update trajectory produced no selected state.

When the free-space readings stabilized near 7.5 GiB, the original `--run` entry point validated the retained state hashes, skipped the 53 complete fits and began the unfinished fit again. It completed in 89.98 seconds. The time allocation in the tables describes the retained trajectories. Interrupted time is additional. The low-water readings stored with completed fits exclude samples from the stopped processes. The guard threshold and all enrolled files remained unchanged.

The resumed execution finished all 126 fits, the 12 full training updates, the split comparison and 17 scored cases. The registered outcome was 16 met thresholds out of 17. R1 had zero true grouped contacts. The [research notes](research.md) include additional descriptive checks of proposal ranking, group sampling variation and imaging agreement conditional on contour distance. They do not alter any enrolled criterion, state or prediction.

## Figure review

All twelve files were inspected visually. Each light and dark 5,000 × 3,400 raster was reviewed separately, together with a page rendering of the corresponding vector file. Axes, legends, boundary labels, source lines and the attribution remained visible. Similar radial profiles on the third plate coincide over part of the domain. The numeric integral in the measurement table resolves small differences there.

| Plate | Placed labels | Extracted words | Overlapping word pairs | Embedded TrueType faces | Raster images in PDF |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1 · Measured frontier | 107 | 279 | 0 | 3 | 0 |
| 2 · Assembly and chromatin | 49 | 188 | 0 | 3 | 0 |
| 3 · Solid, surface and chirality | 86 | 224 | 0 | 3 | 0 |
| 4 · Tangent and parity | 106 | 296 | 0 | 3 | 0 |

The [figure inventory](results/plates.json) records the single-page checks, label counts, collision counts, font subsets, image counts and 300 DPI raster dimensions. The three embedded faces are Helvetica Neue regular, medium and bold. A separate check used word boxes from the PDF text layer. It counted two boxes as overlapping when their intersection exceeded 0.01 point in both dimensions. All 987 extracted words passed. The [plate links](README.md) give the three variants of each figure.

## Historical verification during publication

The first publication check stopped before writing the roster. All 18 historical checksum lists passed. Eight complete directory fingerprints matched. The remaining directory, `planar-trimul-paper`, contained six new Finder metadata files. Each had the leaf name `.DS_Store` and contained 6,148 bytes. Their creation times were between 00:49 and 00:53 UTC on 21 December 2026, after enrollment.

The affected directories were `tex/texmf-dist` and its subdirectories `fonts`, `fonts/tfm`, `tex`, `tex4ht/ht-fonts` and `tex4ht/ht-fonts/alias`. A separate read-only comparison of the original path set accounted for all 34,507 regular files, 936,706,313 bytes and 93 link targets. Its digest was `50c36fcfedb912967fe95afc310f3a1e86bdbd6eaf5f60cc65e0dec3820573ee`, identical to the enrolled value. The publication check itself requires the complete directory to match, including membership. Its rules and expected digest remain fixed.

The local release checks, all 12 full training updates, the cross-split sequence comparison and all 17 reconstruction cases were also repeated using the enrolled verification stages. They reproduced the saved quantities. These individual checks and the complete published replay have different scopes. The latter additionally requires a successful publication and the protected inventories.

With authorization on 21 December, the six additions were moved intact to `.work/finder-recovery/planar-trimul-paper/` under their original relative names. The move retained the file identifiers and all six SHA-256 values. Their total size was 36,888 bytes. A new complete walk of the historical directory reproduced the enrolled digest, file count, link count and byte count. No enrolled historical file was changed. The six records remain outside the publication roster. The source enrollment and the directory comparison are unchanged.
