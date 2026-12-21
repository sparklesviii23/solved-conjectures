# Θ-Net v3 | Release handoff

(c) 2026 Vlad-Andrei Pomirleanu

## Start with the evidence

Read the [measured results](RESULTS_THETA_V3.md) before using a timing or an accuracy claim. The [research note](research.md) explains the two computational regimes. The [mathematical note](MATHEMATICS_THETA_V3.md) gives the support, the integer bounds and the finite precision qualifications. The [criteria](protocol/criteria.json) preceded the timed runs.

The source inventory has 251 entries. Its SHA-256 digest is `261af12d0c896cb6a554492d12868d55fb04c3999de7a37db32e428090ed6f98`. The publication inventory covers the source, evidence, reports and figures. It excludes itself and the temporary directory. The inventory includes the ownership notice as a checked file. Keep the two inventories separate.

| Question | Record |
| --- | --- |
| What was fixed before enrollment? | [Source list](results/theta_v3_code_lock/sha256_before_runs.txt), [precheck](results/theta_v3_code_lock/precheck.json), [enrollment](results/theta_v3_code_lock/enrollment.json) |
| What did the earlier releases contain? | [Historical manifests](protocol/custody.json), [protected inventories](protocol/inventories.json) |
| What counted toward the parameter limit? | [Arrays and controls](protocol/parameters.json) |
| What was measured? | [Schedule](results/locked/schedule.json), [input digests](results/locked/inputs.json), [job receipts](results/locked/complete.json) |
| Where are the scores and checks? | [Measurements](results/theta_v3_measurements.json), [prediction replay](results/verification.json), [plate checks](results/plates.json) |
| What files belong to this edition? | [Publication inventory](RELEASE.sha256) |

## Verification on the original Mac

Keep the historical directories, the frozen libraries and the original local Python environment at the relative locations given in the [README](README.md). The published inventory does not include the external datasets. Keep network access off. Start in the release root. Run the following single command.

```sh
./verify_release.py --replay
```

This checks the lock and the historical data. It re-evaluates the qualification records and runs the negative cases again. It checks every scheduled update index and rate, checkpoint decision and score. It restores the selected weights and repeats the validation and held-out predictions. It runs the generated sections, optional lifts and ribbons again. It checks the derived tables, file identities and print editions after publication. A successful replay confirms reproducibility of the recorded predictions. It does not repeat 3,240 seconds of optimizer budgets or require identical timing samples.

Use `./verify_published.py` for the publication check without numerical prediction replay. Use `sha256sum -c RELEASE.sha256` for byte identities alone. A file check cannot establish a hardware claim. A successful integrity check can coexist with a missed empirical threshold.

Preserve a failure as evidence. Check the first differing digest and the original environment. Do not repair a failure by replacing a checkpoint or a source file. Do not repeat the schedule in this directory. The entry point refuses an existing run directory.

## Isolation and custody

The working process used local data and an operating-system network denial on the Mac. The numerical runtime checks socket access. The monitor records the offline state, zero network attempts and zero cloud charge. Bytecode, temporary buffers and caches are directed to the working area. The numerical processes cannot write into sibling project directories. No sibling release was changed.

The historical checks include the gauge, KBC, Ω, Ω², Ξ, Σ, Θ and Θ v2 releases. The KBC evaluation tree has a separate 407-file digest with the data directory excluded. The independent Ω² inventory has 487 entries. The v2 publication has 750 verified rows. The v2 source list has 623 verified rows. Its digest is `3b417a0d233b3e731fe6d37b7fa102584d2902758d9c634432b3cf28fb0ad310`.

**One historical exception matters.** The early BMH snapshot lists a different version of `src/benchmarks/bmh_bench.py` from the later protected gauge publication. The stored early digest is `d5156d62638a4bc37076d3a5d178a238dce5a200ad53dd8b55ca9c5e999b7a22`. The file present on disk matches the later digest `ec08c8dc53d82d82d9cbd7ee76fa5843d256f02747cff3655b4e53544925da00`. The checker retains both digests. It verifies the current byte stream against the published row for that entry, using a temporary input to the checksum program. The earlier digest does not match that file. No historical list was edited.

The split guard permitted training and bounded validation access during qualification. Historical file verification treated protected contents as opaque byte streams. The assignment records and held-out observations were first parsed after the v3 lock. The schedule pins the five archive digests and the earlier partitions. Each job has a start record. A failed slot cannot be reused.

## Development ledger

| Start | Scope | Outcome |
| --- | --- | --- |
| 01 | Algebra | Three arithmetic case suites reported failures. The failed receipts are retained. |
| 02 | Combined checks | Grouped calibration completed. The synthetic directional summary failed on a missing key. |
| 03 | Parity | One training-only fit of 160 interleaved updates. The initial arithmetic comparison exceeded tolerance. |
| 04 | Parity | Common-grid reductions passed with the existing fitted state. |
| 05 | Integration | The preliminary page layout encountered a zero on a logarithmic axis. |
| 06 | Integration | The preliminary layout checks passed. |
| Startup | Outer interpreter | The local boundary was absent before numerical imports. The start counts against the cap. No peak was captured for it. |
| 07 | Final qualification | The checks and the direct precheck passed. Enrollment followed immediately. |

The [development directory](results/development) holds the seven numerical records and the separate startup receipt. The final qualification reused the [fitted state](results/phase/fitted.npz). The 325 negative labels are unique. The negative suite and the precheck each enforce uniqueness. The timed schedule used three seeds in order for each of A, D, R1, R1-Scratch and R2. The internal directory prefix for R1-Scratch is `Scratch`.

## Reading an individual record

For generated graphs, use `results/locked/scale_N/result.json`. Inspect the warmup and the three samples before quoting a median. A training sample carries the loss, parameter digest, coefficient cotangent digest, coordinate digest and timing breakdown. The forward digest is independent of the training samples. The next update uses the new state. At the three largest forward-only orders the mode rank is 16. The optional pointwise lift changes the output and has a separate digest.

For a ribbon, the result records the boundary counts and four energies. The adjacent archive contains the selected coordinates, four sheets and pairing information. For a finite task, the result contains the trace, the original training index sequence and the terminal evaluation. Use the best validation index recorded in the trace. There was no selection on the held-out score.

For a cluster count, read the grouped and entry tables separately. The group count uses the union of positives for one observed word. In each contact funnel the same final call can have more than one source. Do not add the two survivor columns to reconstruct all final hits.

## Separate hardware verification

The local results apply to the Apple M4 Pro. The Core ML plan preference and measured overlap do not certify execution on a particular compute unit. The host checks of the Turing transport use stored cotangents. They leave live device execution open.

For a local Linux Turing machine, keep a separate complete copy of the release. Use the documented local packages and compiler. The launcher accepts `--portable` for a host check. Run `./run_rtx2060.sh` without arguments for the device build, the initial and fitted device comparisons, and the live schedule. The device section uses WMMA, four-byte integer products, warp shuffles and reversible signed words. Host PyTorch applies the conditional parameter derivative and Adam. Read `.work/sm75/rtx2060.json` only after a successful exit. Record any new machine evidence separately from this sealed publication.
