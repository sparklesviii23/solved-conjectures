(c) 2026 Vlad-Andrei Pomirleanu
# Operating notes

## Local layout

Run commands from `schur-operator-v2`. The two executable entry points select `../theta-net-v2/.cache/env/bin/python`. Both install the local audit hook before loading numerical libraries. A process sandbox denies network access and prevents file writes to sibling projects. Scratch data and local compiled libraries use `.work/`.

The measured host was an Apple M4 Pro with 12 CPU cores and 25,769,803,776 bytes of unified memory. The system version was macOS 26.4.1. The environment used Python 3.12.14, MLX 0.32.5, NumPy 2.5.5, SciPy 1.18.1, PyTorch 2.15.0, Gemmi 0.7.5, ReportLab 5.1.3 and Pillow 13.0.0. The native library uses local Clang, Metal, Foundation and Accelerate. The figure checks use the local Poppler tools.

The required read-only inputs are in the following locations.

| Relative location | Use |
|---|---|
| `../theta-net-v4/data/` | Structures, crystals, silicon and the scan |
| `../schur-operator-bench/results/split.json` | Original enrollment identifier |
| `../schur-operator-bench/results/matched/N2.json` | Input marks and per-seed schedule and exposure digests |
| `../schur-operator-bench/results/targets/index.json` | Reference registry |
| `../schur-operator-bench/results/targets/N2/` | Stored inputs by fingerprint and reference values |
| `../schur-operator-bench/results/fits/N2/` | Prior fit records and selected coefficients |
| `protocol/custody.json` and `protocol/custody.bin` | All protected roots and the initial inventory |

## Follow one prediction

1. Open [the measurement table](results/metrics.csv). Select the model, structure, number of sites and seed. Check the status column first.
2. Open `results/evaluation/<model>/<system>_<sites>.json`. Its sample array is in seed order 13, 29, 53. Compare the selected-state hash and the prediction hash with the table.
3. For a new state, open `results/fits/N2/<model>/<seed>/fit.json`. Check the first minimum in the 17-entry validation trace. The archive digest checks `weights.npz`. The selected digest checks the named arrays in that archive.
4. For a prior state, use the reference fit tree. The labels SchurOp-v1-16 and SchurOp-v1-32 correspond to the earlier names SchurOp-16 and SchurOp-32. The five additional prior variants have validation checks in [contract.json](results/phase1/contract.json).
5. Use `results/replay/<model>/` for repeated scores and digests. The four files cover increasing size ranges. A band with only heap exclusions has an empty replay array.

The field archive for each displayed model and size contains only the seed-13 prediction. It contains neither reference labels nor source coordinates. The renderer checks the array digest against the corresponding evaluation record. It obtains the input positions and reference values from the original archives.

## Locked execution order

The following sequence describes the production run. For routine inspection, use the two verification commands in the [README](README.md).

| Command | Effect |
|---|---|
| `./verify_release.py --precheck` | Checks qualification before sealing. With an existing seal, it checks the enrolled receipts. |
| `./verify_release.py --run` | Seals qualified sources if needed. Checks all 53 input links before fitting. Loads completed fits and verifies completed evaluation records. |
| `./verify_release.py --render` | Makes the score table and figures before publication. |
| `./verify_release.py --replay` | Re-evaluates the eligible cases without fitting. Checks score and digest agreement. |
| `./verify_release.py --publish` | Checks the matrix, figures, documents and custody before writing the release inventory. |
| `./verify_published.py` | Checks the current files against the published inventory and the protected roots. |

Use [the enrolled manifest](results/code_lock/sha256_before_runs.txt) to check the arithmetic, tests, verifier, rendering programs and precheck reports. Use [the publication manifest](RELEASE.sha256) for all distributed files other than the manifest itself. Only the scratch directory is outside this inventory.

## Measurements and safeguards

All times in the CSV are milliseconds. Memory fields are bytes. The step includes the loss, reverse pass, gradient clipping and the AdamW update. It excludes graph preparation and optimizer construction. No measured state is propagated to the next seed or next size. Median times across seeds reduce the influence of first-call compilation, but a single call per seed cannot measure steady-state variance. The seed order is fixed.

The combined memory charge uses the process resident high-water mark plus the current device allocations and cache. The guard checks at 2 ms intervals and at explicit measurement boundaries. Earlier calls in a worker can raise its later combined charge. The footprint monitor counts scratch files and reserves headroom before large writes. The units GB and MB are decimal. GiB is binary.

If a check fails, identify its stage in the command output. Compare the recorded source hash before interpreting any score. For an inventory failure, compare the affected tree with the initial custody record. For a storage error, inspect free space and the size of the new workspace. For a memory stop, inspect the last recorded size and device charge. A failed stage is not evidence that a score passed. Do not edit the earlier trees or the enrolled scientific files to suppress an error.

## Recorded allocation retry

The first GeoLinAttn million-site worker stopped at the advance reservation for a supervised update. The reservation adds the estimated next allocation to an existing high-water charge. It failed before the requested allocation. The worker did not save a case aggregate. No change was made to the enrolled source, weights, guard or test input.

The same sealed worker completed all three seeds with the macOS allocator environment `MallocSpaceEfficient=1 MallocNanoZone=0`. Its highest combined charge was 5,929,874,456 bytes. The published GeoLinAttn million-site timings come from that complete worker. The main execution then validated the completed case records and continued. This difference in allocation policy can affect comparisons of memory and timing. It did not change the arithmetic contract.

## Plate inspection

All eight final PNGs were reviewed in reduced-size views, one light and one dark view for each of the four plates. No overlap of axis labels, captions, keys or table entries was visible. The recorded text checks count 190, 120, 140 and 39 labels per theme. The smallest measured type size is 9.5 points. The [plate inventory](presentation/plates.json) lists the separate checksums for both formats. The PDF checks require one page, embedded Helvetica Neue and zero image objects. Plate 4 uses a vector rectangle for each occupied projected cell. The lower reference column shows force magnitude and the other lower columns show error magnitude.

The first plate compares 11 named families. The 16-slot global and random controls appear on the second plate and in [the full tables](COMPARISONS.md). The summary below the scaling curves gives the selected timing comparisons. The full tables also include v1-32 and both controls.
