(c) 2026 Vlad-Andrei Pomirleanu

# Reproduction and custody

## Verification levels

Run the following commands from the project directory. Keep Python assertions enabled.

| Command | Scope |
|---|---|
| `python3 -E -S -B verify_published.py` | Standard-library check of complete public membership, file digests, lock, qualifications, job receipts, derived numerical tables, figure hashes and structure |
| `./verify_release.py --quick` | Same public check through the local offline environment |
| `./verify_release.py --status` | Count of registered jobs and outstanding receipt keys |
| `./verify_release.py --precheck` | Revalidate the existing lock, its qualification and predecessor identities |
| `./verify_release.py --replay --case step-13` | Rebuild, repeat qualification and run a single full-stream case between custody checks |
| `./verify_release.py --replay` | Full numerical replay of the 193 registered cases and before/after custody validation |
| `./run_rtx2060.sh --host` | Independent C++20 reference evaluation of the portable packet |
| `./run_rtx2060.sh` | External SM75 conformance, requiring a compatible CUDA compiler and device |

The public verifier uses Python 3.11 or newer and local files. Python 3.9 lacks `hashlib.file_digest`. Some distributions load a global module named `sitecustomize` at startup. The unqualified executable can then fail its offline-policy check. The command above disables the global startup phase, allowing the verifier to import the project policy explicitly. The short form `./publication/verify.sh` uses the same invocation. The frozen verifier remains byte-identical to the measurement roster. It does not need the private corpus or an accelerator. Membership includes public sources, recorded measurements, checkpoints, tables, documentation and artwork. It excludes `.work`, `tmp`, `data`, interpreter caches, local version-control state, editor state, desktop metadata and the roster itself. The leading comment in each roster is attribution. The remaining lines contain a hexadecimal digest, two spaces and a relative key.

`--precheck` on an enrolled tree verifies the existing freeze. It cannot reset enrollment. `--replay` rebuilds the native libraries in `.work/build`, regenerates qualification in `.work/replayed`, restores the fitted vocabularies, language checkpoints and acoustic tables, re-evaluates predictions and reconstructs the original spatial estimates. It repeats all long-stream updates. Model training governed by an elapsed-time stop is represented by stored parameters, their digests, validation traces and repeated full scoring. The clocks and memory samples will vary. Deterministic identifiers and integer fields must match. Generic floating comparisons allow absolute error $10^{-7}$ or relative error $10^{-6}$. The fitted language score comparison checks the full saved evaluation object.

The initial measurement order was `--precheck`, `--measure`, `--summarize`, editorial assembly and `--seal`. A sealed publication rejects new primary measurements. The historical, measurement and publication manifests have distinct purposes. A publication hash cannot serve as evidence of a premeasurement freeze.

## Secondary checks

These analyses were designed after inspection of the original evidence. The separately recorded code rosters cover the timing, acoustic and dense-device comparisons. The common-word calculation identifies its own source and every input by digest. None changes the registered thresholds or primary records.

```sh
./extensions/disjoint.py
./extensions/shifts.py --check
./extensions/refinements.py --check
./extensions/paired.py --check
./extensions/dense/trials.py --check
```

For numerical repetition after the main replay, use

```sh
./extensions/shifts.py --replay
./extensions/refinements.py --replay
./extensions/paired.py --replay
./extensions/dense/trials.py --replay
```

The extended shift check evaluates both shift families at all offsets from one to 37 and repeats the original prefix comparisons. The geometry comparison launches 81 workers. The dense comparison includes a fresh CPU reference after each Metal step. All repeated outputs are temporary. Keep the primary libraries and read-only archives in place. The secondary drivers check their own rosters. Their numerical replays are separate from the 193-case main replay. See the [blocked and acoustic protocol](extensions/refinements.md), [geometric comparison](extensions/paired.md) and [dense training protocol](extensions/dense/dense.md).

The optional `./publication/check_files.py` command checks 15 file inversions across formats and frame boundaries, then verifies rejection of five altered checksums and five existing destinations. `./publication/check_files.py --links` validates local document links and attribution on binary packets and checkpoints. `./publication/reports.py --check` reconstructs the numerical report.

## Local environment

The numerical host was an Apple M4 Pro with 24 GiB of unified memory, arm64, macOS 26.4.1 and Apple clang 21.0.0. The interpreter is `../theta-net-v2/.cache/env/bin/python`, Python 3.12.14. Numerical dependencies include NumPy 2.5.5, SciPy 1.18.1, PyTorch 2.15.0, MLX 0.32.5 and Gemmi 0.7.5. The native build targets Apple M4, C++20, Metal 3.1 and Accelerate. The waveform reader uses a local FLAC decoder. The figure sources use ReportLab 5.1.3, Pillow 13.0.0, the installed Helvetica Neue collection and local PDF inspection and rendering programs.

The interpreter and historical archives are shared read-only dependencies. A public-only copy supports integrity verification. Numerical replay requires the matching local environment, predecessor implementations, frozen states and input objects identified in the manifests. Copying a large archive into the release changes neither this requirement nor the storage ceiling and is unnecessary.

## Custody

The protected historical records are in [protocol/protected.json](protocol/protected.json). Nine whole historical trees are reconstructed from sorted path entries and file or link-target digests. The applicable historical release rosters are validated individually. The tenth directory, Θ-Net v4, had a frozen measurement roster and data inventory while other output work was in progress. Both locked rosters are enforced, as is a release roster if present. The complete v4 directory is inventoried separately, including changes outside the locked sets.

The first precheck stopped at the historical inventory of `planar-trimul-paper` before scoring. Six extra `.DS_Store` records totaling 36,888 bytes were present relative to the historical digest. Their names and hashes are preserved in [protocol/enrollment_history.json](protocol/enrollment_history.json). They were left intact. The original source differences, qualification and initial lock remain under [results/preflight_stop](results/preflight_stop). The revised guard checks the historical inventory without those desktop entries and separately records the full live inventory with them. No numerical method changed between enrollments.

The effective measurement roster is [sha256_before_runs.txt](results/theta_tok_code_lock/sha256_before_runs.txt). Its digest is `643375c93de9caf3a14d28e2bab150dad98d032b0dbb5e60164d438e65576bd2`. It covers the numerical sources, input protocol, worker dispatch, primary verifiers and generated qualification. A distinct historical digest match and a distinct complete live-tree equality are reported in [the results](RESULTS_THETA_TOK.md#custody-and-resources). When the latter changes, the former alone cannot establish that the entire directory was static.

The private cache identities are [the data roster](protocol/data_manifest.sha256) and [acquisition receipts](protocol/sources.json). The two logical keys `@R1` and `@Scratch` resolve in [scripts/custody_tok.py](scripts/custody_tok.py). Public transfer ended after Phase 0. None of the verification commands downloads missing data. Input digest mismatch, missing state, memory pressure or insufficient disk space is a stop condition. Preserve the mismatched file and the published evidence while diagnosing any discrepancy.

## Resource accounting

The numerical environment confines descendant file writes to this project within the shared project tree. An operating-system profile denies networking and the Python audit hook rejects socket operations. The measurement controller samples worker and descendant RSS approximately every 40 ms, adds its own resident pages and polls peak Metal and cache reports. The registered receipt takes the larger of that bound and the worker's reported high-water mark plus the controller. Device allocations are added even on unified memory. Short-lived pages between samples and unrelated system caches are outside the process accounting. The resulting figure is a measured high-water estimate.

The guard limits the larger of allocated and logical workspace bytes to 1,100,000,000 and retains at least 5.2 GiB free. It reserves headroom before starting operations and repeats checks during execution. The combined memory ceiling is 6,500,000,000 bytes. The causal-step target is 2,200,000,000 and the hard comparison threshold is 2,500,000,000. The separate acoustic streaming limit is 200,000,000. GB and MB are decimal throughout. GiB, MiB and KiB are binary.

## Public distribution

After sealing, `./publication/bundle.py` builds `theta-tok.tar.gz` from the complete public roster and its manifest. It also builds `theta-tok-sm75.tar.gz` with the portable subset. The distributions live in `.work/distribution` alongside `SHA256SUMS`. The archive writer uses relative names, fixed timestamps and explicit permissions. It verifies every extracted file byte, runs the standard-library verifier on the full extracted package and runs the portable host test on the extracted subset. Private caches, build products, intermediate renders, logs and predecessor archives are excluded.

## Portable conformance packet

The portable subset consists of `run_rtx2060.sh`, `verify_rtx2060.py`, `native/sm75.cu`, `native/lifting.hpp`, `results/phase1/interop.bin` and `RELEASE.sha256` with their relative paths preserved. The shell entry point invokes the verifier from its own directory. A C++20 host compiler is sufficient for `--host`. Device verification requires support for `sm_75`, C++20, WMMA half products and integer `dp4a`.

The packet contains 65,537 source bytes, expected cut offsets, 8,192 integer contractions and 16 paired matrix cases. The host checks the integer bank, positions, tape inverse and numerical products. The device mode additionally checks device identity and executes the integer and matrix kernels. A host result has `sm=0`. A device result must report `sm=75`, zero changed bits, zero changed cuts and a maximum error below 10 ppm. An external device result is outside this edition.

## Figures

Each light PDF is a single 936 by 672 point vector page. The light and dark rasters have 3,900 by 2,800 pixels at 300 dpi. [The inspection record](output/pdf/verification.json) identifies the files, embedded fonts, page dimensions, label counts and collision checks. The dark vector source exists only as a rendering intermediate. The figure generator refuses to overwrite a sealed publication. In an unsealed working edition, `./publication/plates.py` produces both themes and review rasters. The `--reviewed` flag records visual inspection only after all eight renders have been inspected.
