# Engineering & Linear-Scaling Operator Packages

**Vlad-Andrei Pomirleanu** · `(c) 2026 Vlad-Andrei Pomirleanu`

This directory contains self-contained source code, native Apple Silicon C++20/Metal kernels, portable CUDA source files, pre-run SHA-256 source locks, raw evaluation logs, verification scripts, and pure-vector figures for a lineage of linear-scaling pairwise and many-body 3D operators (`PlanarTriMul` through **`Θ-Net v5.0`**), reversible integer coupling layers, deterministic reductions, and lossless lifting tokenization ([`Θ-Tok`](theta-tok/README.md)).

> **Important scope note (read first).**
> Every package below reports both confirmed measurements and open scientific boundaries:
> - **What is verified in [`Θ-Net v5.0`](theta-net/README.md) (100% zero-solver 3D physics):** After `Θ-Net v4`'s zero-correction audit showed that classical initializers accounted for `>98%` of `v1–v4`'s 3D reconstruction accuracy (and masked a 0-hop trunk bug), **`Θ-Net v5.0`** deleted every classical pre/post-solver (`base = 0`, `controls = 0`) and every small-$N$ dense fallback (`dense_threshold = 0`). Under exact matched capacity (`750,657` scalars) and `4,000` identical AdamW updates trained only on $N \le 2,048$, **`Θ-Net v5.0` beat `Dense-TriMul`, `Pairmixer`, `PaiNN`, `GeoLinAttn`, and `Point-FNO-3D` on both scalar potential and 3D vector force across all `16 / 16` held-out test cases (`512` to `142,090`-atom `7K00` ribosome: `0.0259` mean force error vs. `PaiNN` `0.3555`; `96.50%` lower force error than `Dense-TriMul` on `6 / 6` shared cases) plus the `1,048,576`-site `< 0.4 Å` 3D scan (`0.0533` force error vs. `PaiNN` `1.0087`) inside `642.3 MB` flat active Metal RAM** (`3.107 s` / `258.8 MB` active in pure-pivot `v5-Stage2`).
> - **What is verified across systems & tokenization:** `10,485,760` generated-graph sites in `2.26 s` (`v3`); `1,048,576` real scan vertices updated in `0.542 s` / `42.5 MB` native Metal buffers (`v4`); `100,000,000` raw bytes in a `21.23 s`, `648.9 MB` dense Metal causal step and `225–271 MB/s` lossless lifting (`0` bit errors across `10,512` adversarial trials in `Θ-Tok`); and `0`-bit deterministic tile invariance with `< 2.6 ppm` cross-backend parity (`v5.0-Det16`).
> - **What is NOT proved (explicit open boundaries):** `Θ-Net v5.0` predicts 3D potentials and forces **given 3D atom coordinates $\mathbf{x}_i$**—it does **not** fold 1D RNA/protein sequences (`R1` zero-MSA tertiary contacts remain **`0 / 42`** in `v2–v4`). `v5.0` holds active Metal RAM flat at `642 MB` (`0` stored pair matrix) by streaming `40 Å` spatial cell pairs (`5.60%` of $N^2$ = `61.5B` directed candidates on the `1.05M` scan, taking `18.7–27.2 s` forward vs. `3.11 s` for pure-pivot `v5-Stage2`), and `TwoLevelNoMeso` showed that `12` global pivots—not the middle `1,024`-site tier—drove the `1M` scan gain. On `100M`-byte language modeling (`Θ-Tok` `T2`), standard **`Byte BPE` beat `Θ-Tok` on all three domains**. None of the `SM75` CUDA files have been executed on physical NVIDIA hardware yet.

---

## 1. Visual Overview (Pure-Vector Editorial Plates)

All prior `v1–v4` overview plates are preserved in [`figures/v1-v4-archive/`](figures/v1-v4-archive/) and indexed alongside all historical `Θ-Net` plates in [`theta-net/figures/archive/README.md`](theta-net/figures/archive/README.md).

| Plate | Topic | Light PNG | Dark PNG | Vector PDF |
|---:|---|---|---|---|
| **01** | Scaling & flat Metal memory across the complete lineage (`v1` to `v5.0`, `N = 256` to `10,485,760`) | [PNG](figures/fig1_lineage_scaling_overview_light.png) | [PNG](figures/fig1_lineage_scaling_overview_dark.png) | [PDF](figures/fig1_lineage_scaling_overview_light.pdf) |
| **02** | From `Θ-Net v4` zero-correction audit (`>98%` classical prior) to `Θ-Net v5.0` zero-solver resolution (`16/16` + `1.05M` scan) | [PNG](figures/fig2_v4_audit_to_v5_naked_operator_light.png) | [PNG](figures/fig2_v4_audit_to_v5_naked_operator_dark.png) | [PDF](figures/fig2_v4_audit_to_v5_naked_operator_light.pdf) |
| **03** | `Θ-Tok`: lossless byte/wave throughput, `100M`-byte causal step, `T2` BPB, `T3` speech & `T4` spatial | [PNG](figures/fig3_theta_tok_summary_light.png) | [PNG](figures/fig3_theta_tok_summary_dark.png) | [PDF](figures/fig3_theta_tok_summary_light.pdf) |
| **04** | Open scientific boundaries, `< 3 ppm` cross-backend parity & sealed verification ledger (`v2` through `v5.0`) | [PNG](figures/fig4_limitations_and_verification_light.png) | [PNG](figures/fig4_limitations_and_verification_dark.png) | [PDF](figures/fig4_limitations_and_verification_light.pdf) |

![Plate 1 — Lineage scaling and active Metal memory from v1 to Theta-Net v5.0](figures/fig1_lineage_scaling_overview_light.png)

![Plate 2 — From v4 zero-correction audit to Theta-Net v5.0 zero-solver 3D physics](figures/fig2_v4_audit_to_v5_naked_operator_light.png)

![Plate 3 — Theta-Tok codec, 100M-byte causal step, T2 BPB, and T3 speech](figures/fig3_theta_tok_summary_light.png)

![Plate 4 — Active limitations, cross-backend parity, and sealed release verification ledger](figures/fig4_limitations_and_verification_light.png)

---

## 2. Complete Lineage Table (`PlanarTriMul` → `Θ-Net v5.0` & `Θ-Tok`)

All timings below were measured on an **Apple M4 Pro (24 GB)** at **`$0.00` cloud spend** unless noted. **Generated-graph timings** (`v1–v3`), **hybrid real-data coordinate refinement** (`v4`), and **zero-solver conservative 3D physics** (`v5.0`) use distinct workloads and are separated explicitly.

| Stage | Package | Main Engineering / Mathematical Change | Classical Prior? | Primary Accuracy Benchmark | Peak Scaling Measured (M4 Pro) |
|---:|---|---|---|---|---|
| — | *Baseline: `Dense-TriMul`* | Explicit $N \times N$ pair table + $O(N^3)$ triangle product | Yes (`v1–v4`) / **No (`v5`)** | `v1` `A`: `4.665 Å`; **`v5` `6`-case `F`: `0.6148`** | `v5`: `3.33 s` @ `4,096` fwd; failed `4,393` (`8 GB` heap) |
| — | *Baseline: `Pairmixer`* | Factorized $O(N^2)$ pair mixing | Yes (`v1–v4`) / **No (`v5`)** | `v1` `A`: `4.442 Å`; **`v5` `6`-case `F`: `0.7681`** | `v5`: failed `5,337` FP32 fwd / `2,729` step (`8 GB` heap) |
| — | *Baseline: `PaiNN` / `EGNN`* | Local $O(N)$ equivariant `16`-NN message passing | Yes (`v1–v4`) / **No (`v5`)** | `v1` `A`: `7.512 Å`; **`v5` `16`-case `F`: `0.3555` (`1M`: `1.009`)** | `v5` `PaiNN`: `29.47 s` fwd / `107.02 s` step @ `1.05M` |
| **1** | [`planar-trimul`](planar-trimul/README.md) | Block-low-rank planar triangle contraction (`4.49 GB` @ `8,192`) | Kernel only | Exact planar block parity | Sub-cubic triangle kernel foundation |
| **2** | [`gauge-multipole-tensor`](gauge-multipole-tensor/README.md) | `GMT-v1` (k-d tree multipoles) & `BMH-Net` (LSH fibers) | Hybrid MDS | `A`: `6.78 / 6.40 Å`; `D`: `0.401 / 0.394` | `19.07 s` / `3.66 s` @ `32k` fwd |
| **3** | [`kbc-net`](kbc-net/README.md) | Pivoted Schur cross (`8` global pivots + sparse edges) + MDS | Hybrid MDS | `A`: `4.510 Å`; `D`: `0.2403` | `12.73 s` @ `32k` fwd (`65k` on A100) |
| **4** | [`omega-net`](omega-net/README.md) | 30-bit fixed-grid reduction, reversible `int64` coupling, QR | Hybrid QR/MDS | `A`: `4.420 Å`; `R1`: `15.68 Å`; `R2`: `0.154 Å` | `5.97 s` @ `32k` fwd |
| **5** | [`omega2-net`](omega2-net/README.md) | Exact integer proof of Sinkhorn overflow & double-sided cap | Hybrid QR/MDS | `A`: `4.699 Å`; `D`: `0.3662` | `1.67 s` @ `32k` fwd |
| **6** | [`xi-net`](xi-net/README.md) | Nilpotent jet algebra, sub-second `32k` forward | Hybrid QR/MDS | `A`: `4.845 Å`; `D`: `0.2337` | `964.7 ms` / `8.49 GB` @ `32k` |
| **7** | [`sigma-net`](sigma-net/README.md) | `< 0.7 ms` C++ stack partition, 4-sheet rigid chain solver | Hybrid + 4-sheet | `A`: `4.421 Å`; `R1`: `15.44 Å` (`15.7%` refl.) | `713.3 ms` / `7.40 GB` @ `32k` |
| **8a** | [`theta-net/v1-v2` (`v1.0`)](theta-net/v1-v2/README.md) | Dual spectral QR seed, rigid stem welds, rank-64 ensemble | Hybrid (`N<=80` dense) | `A`: `4.266 Å`; `D`: `0.2320`; `R2`: `0.0146 Å` | `641.9 ms` / `8.23 GB` @ `32k` |
| **8b** | [`theta-net/v1-v2` (`v2.0`)](theta-net/v1-v2/README.md) | Two-level global+leaf Schur (`16` slots), row-tiled streaming | Hybrid (`N<=80` dense) | `A`: `4.212 Å`; `D`: **`0.2304`**; `R2`: `0.0118 Å` | `134.2 ms` / `1.29 GB` @ `32k`; `262k` fwd `1.04 s` |
| **9** | [`theta-net/v3`](theta-net/v3/README.md) | Two-tile `16 MiB` Metal arena, `int32` shears, FP16 sliced matmul | Hybrid / gen. graph | `A`: **`4.205 Å`**; `R2`: `0.00783 Å` (`R1` `65.7%` refl.) | `649.2 ms` @ `1.05M` step; **`2.26 s` @ `10.48M` fwd** *(gen.)* |
| **10** | [`theta-net/v4`](theta-net/v4/README.md) | Per-site fluctuations (`81,920` rank LB), covalent chirality, 4 macro sets | Hybrid (`>98%` init) | `R1` refl. **`18.6%`**; `R2` **`0.00664 Å`**; `7K00` `2.704 Å` | **`0.542 s` / `42.5 MB` buf.** @ `1.05M` real scan step |
| **11** | [`theta-tok`](theta-tok/README.md) | Lossless modular lifting codec (`0` bit errors), dense Metal `100M`-B step | None (codec) | `0` bit error (`10,512` trials); `8.67–8.73 dB` speech | **`225–271 MB/s` codec; `21.23 s` / `0.649 GB` @ `100M`-B step** |
| **12a** | [`theta-net/v5` (`Stage2`)](theta-net/v5/stage2-multipole/README.md) | All-$N$ gather, 4-layer `16`-NN passing, $O(3)$ dipoles (pure $O(N)$) | **ZERO (`base = 0`)** | Beat `Dense` `6/6` (`0.1912` `F`); `16`-case `F`: `0.3374` | **`3.107 s` fwd / `16.51 s` step / `259 MB` active @ `1.05M`** |
| **12b** | **[`theta-net/v5` (`v5.0`)](theta-net/README.md)** | Softened $(\epsilon^2+r^2)^{-1/2}$, GPU NS2 Schur inv., `40 Å` ball stream, exact $-\nabla\widehat{E}$ | **ZERO (`base = 0`)** | **Won `16 / 16` (`0.0259` `F`, `0.0524` `u`) + `1.05M` (`0.0533` `F`)** | **`18.7–27.2 s` fwd / `39.6–49.8 s` step / `642 MB` flat active @ `1.05M`** |

---

## 3. Highlights of [`Θ-Net v5.0`](theta-net/README.md), [`Θ-Net v3–v4`](theta-net/v4/README.md), and [`Θ-Tok`](theta-tok/README.md)

### [`theta-net` (`v5.0`, plus `v1.0–v4.0` archive)](theta-net/README.md) — Zero-Solver Conservative 3D Schur-Multipole Operator
- **Complete architectural audit resolution (`base = 0`, `controls = 0`, `dense_threshold = 0`):** Strips 100% of classical solvers and small-$N$ dense fallbacks, matches every competing model to **`750,657` exact trainable parameters** and **`4,000` identical AdamW updates** (verified by identical SHA-256 exposure digests across seeds `13, 29, 53`), and tests zero-shot extrapolation from $N \le 2,048$ training crops up to `142,090`-atom `7K00` ribosomes, `262,144`-atom silicon supercells, and the `1,048,576`-site 3D Dragon scan (`53` double-precision reference targets, `1.22T` pair interactions).
- **Three-stage progression (`v5-Stage1 → v5-Stage2 → v5.0`):** Stage 1 exposed the `0`-hop trunk bug (`0.0723` val MSE, `0.944` force error). Stage 2 restored all-$N$ gather, 4-layer `16`-NN message passing, and $O(3)$ vector dipoles (`0.00801` val MSE, `68.9%` lower force error than `Dense-TriMul` on `6/6` common cases, `3.107 s` forward at `1,048,576` sites in `258.8 MB` active Metal RAM), while exposing `< 0.4 Å` $1/r^2$ singularity overshoot on `scan_1048576` (`2.238` force error) and extensive monopole drift at `32k–142k`. Stage 3 (`v5.0`) introduced softened $(\epsilon_m^2 + r^2)^{-1/2}$ kernels, $C^1$ cosine neighbor cutoffs, 2-step GPU Newton–Schulz differentiable Schur inverses, origin-invariant overlap-subtracted multipoles, `8` streamed `40 Å` ball-overlap channels, and exact $-\nabla_{(\mathbf{x},\boldsymbol{\kappa})}\widehat{E}$ forces via tiled Pearlmutter `JVP + VJP`, lowering validation MSE **`376×` below `Dense-TriMul`** (`0.0000938` vs. `0.03531`), winning **`16 / 16` held-out cases** (`0.05239` potential, `0.02594` force, `0.04453` conservation residual), and cutting `1,048,576`-site scan force error by **`97.61%`** (`2.2385 → 0.05327–0.05351`) inside **`642.3 MB` flat active Metal RAM** (`414 / 414` identical replay digests).
- **Complete historical preservation:** All earlier packages remain intact inside `theta-net/` under [`theta-net/v4`](theta-net/v4/README.md) (`16/17` macro gates, `18.63%` `R1` reflections, `0.00664 Å` `R2` bond MAE), [`theta-net/v3`](theta-net/v3/README.md) (`10,485,760`-site generated-graph forward in `2.26 s`), and [`theta-net/v1-v2`](theta-net/v1-v2/README.md) (all `v1.0` and `v2.0` code, logs, checkpoints, and figures).

### [`theta-tok`](theta-tok/README.md) — Lossless Modular Lifting Codec & `100M`-Byte Causal Step
- **Verified lossless throughput & determinism:** `18,196` qualification checks, `10,512` adversarial round-trip trials (`0` changed bits), `516` unique corruption traps rejected, `0` changed causal-prefix bits, `225.4–237.3 MB/s` lossless encode (`24×` faster than `Byte BPE`), and `260.9–263.4 MB/s` decode.
- **`100M`-byte causal step, speech & spatial lifting:** Secondary dense Metal `8×8` SIMD-group `100M`-byte causal training step in **`21.23 s` (`648.92 MB` combined peak, `0.777 ppm` vs. FP64)** (`43.79 s` enrolled primary); `3,618×` real-time lossless and `4,406×` real-time compact speech (`0.5006` bits/sample, `8.67–8.73 dB` SNR); and `1.194×` row-binned end-to-end speedup on the `1.05M`-vertex 3D scan (`81/81` byte-identical outputs).

---

## 4. Honest Limitations, Audit Resolutions & Open Scientific Boundaries

Every past audit finding—both resolved in `v5.0` and still open—is kept visible on the front page:

| Issue / Audit Finding | Affected Version(s) | Status & Exact Measured Observation |
|---|---|---|
| **Classical initializers masked trunk bugs (`>98%` prior)** | `v1–v4` → **`v5.0` FIXED** | **Resolved for 3D coordinate physics in `v5.0`:** Setting `base = 0, controls = 0` exposed a 0-hop trunk bug in `v1–v4` (`0.944` naked force error in `v5-Stage1`), which `v5-Stage2` and `v5.0` fixed completely (`0.0259` 16-case force error, `96.5%` below `Dense-TriMul`). The historical `v1–v4` coordinate benchmarks remain documented as classical-prior-dominated. |
| **Silent `N <= 80` dense fallback & wall-clock budget skew** | `v1–v4` → **`v5.0` FIXED** | **Resolved in `v5.0`:** `dense_threshold = 0` for all $N \ge 16$ (`0` square matrices), exact `750,657` parameters, and `4,000` matched minibatch updates (`exposures` SHA-256 identical across all models). |
| **3D coordinate physics vs. 1D sequence-to-3D folding** | **`v5.0` & `v2–v4` OPEN** | `v5.0` takes existing 3D coordinates $\mathbf{x}_i \in \mathbb{R}^3$ and predicts potentials/forces. It does **not** fold 1D RNA/protein sequences (`A,C,G,U`) into 3D shapes; zero-MSA `R1` tertiary RNA contacts remain **`0 / 42`** across `v2–v4`, and the `32k`-nt ribbon in `v2–v3` used a synthetic `planted()` stem rather than a real virus. |
| **Streamed `40 Å` spatial cell work in `v5.0`** | **`v5.0` OPEN DISCLOSURE** | `v5.0` allocates `0` pair matrices and keeps active Metal RAM flat at **`642.3 MB`**, but streams `8` ball-overlap channels ($R \le 40\text{ Å}$) across `3×3×3` cells (`30.5k` mean candidates/row on `7K00 142k`; `58.7k` = `5.60%` of $N^2$ on `1.05M` scan), taking `18.7–27.2 s` forward at `1.05M` vs. `3.11 s` (`259 MB`) for pure-pivot `v5-Stage2`. |
| **Middle `1,024`-site tier unnecessary (`TwoLevelNoMeso`)** | **`v5.0` ABLATION FINDING** | `TwoLevelNoMeso-v3-16` (`12` global + `4` leaf pivots) matched or beat 3-tier `v5.0-32` (`0.05239` vs. `0.05249` `u`; `0.05327` vs. `0.05351` `1M` `F`) in `31%` less scan forward time; `12` global pivots (vs. `6`) drove the `1M` scan gain, and the `8` localized spatial channels carried most early readout amplitude. |
| **Approximate finite-step conservation & prescribed Yukawa law** | **`v5.0` OPEN** | Exact $-\nabla_{(\mathbf{x},\boldsymbol{\kappa})}\widehat{E}$ cut 16-case conservation residual `19×` (`0.8661 → 0.0445`), but discrete `16`-NN/pivot selection and estimated $\widehat{\nabla\kappa}_i$ leave `0.050–0.188` residuals on `6 / 16` large cases. `N2` uses prescribed screened-Coulomb labels rather than quantum DFT forces. |
| **1D genomic separation beats `M2` genome DNA-FISH `ρ`** | `v4` **OPEN** | On `v4`'s `1,000,000`-locus genome, 1D contour separation alone exceeded the reconstructed 3D genome's `0.7744` DNA-FISH correlation (`4.6e-5` masked loop F1). |
| **`Byte BPE` beats `Θ-Tok` on 90s text BPB & shift counterexample** | `theta-tok` **OPEN** | `Byte BPE` achieved lower bits/byte on code (`2.915` vs `3.081`), prose (`3.180` vs `3.432`), and reference (`1.861` vs `1.917`); universal bounded-gap shift equivariance is provably false on cyclic rings (`143/370` adversarial shifts changed cuts; `0/555` on real held-out streams). |
| **Guarded `8.00 GB` Metal heap & unexecuted `SM75` CUDA** | `v3–v5`, `tok` **OPEN** | `Dense-TriMul` (`4,392` FP32 / `6,280` BF16 in `v5`; `7,904` in `v4`) failed inside a guarded `8.00 GB` Metal heap protecting the `9.25 GB` combined ceiling, not full 24 GB physical RAM. Portable `SM75` CUDA kernels have not yet been executed on physical NVIDIA hardware. |

---

## 5. GitHub Repository Note on Large Binary Assets

To keep repository clones lightweight while preserving complete auditability, downloaded public raw datasets (`data/`), local scratch environments (`.work/`, `tmp/`), raw binary custody snapshots (`custody.bin`), and large binary checkpoint/target/prediction arrays (`*.npz`) in `theta-net/v3`, `theta-net/v4`, `theta-net/v5`, and `theta-tok` are excluded from Git tracking. All source code, native Metal/C++20/CUDA kernels, protocols, pre-run SHA-256 locks, `RELEASE.sha256` manifests, CSV/JSON measurement records, verification scripts, reports, and pure-vector figures are committed in full.

---

## 6. Physics & Inverse-Problem Identifiability Packages

- [`basalt-laser-construction`](basalt-laser-construction/README.md) — Hybrid laser–microwave–terahertz monolithic volcanic-basalt excavation and 3D printing (`RockHead-4B`, `RockPlatform-16`, `RockSky-40` Rev 2): plain-English & full technical monograph (`paper.pdf`), 5-round hostile physics audits, 480 V circuits & SIL-3 interlocks, 1,000-layer house slicer + 8/8 fault-injection stack, 67 machine-checked Lean 4 theorems, and 0-collision 1:1 OpenCASCADE STEP CAD.
- [`beamforming-potdc-convexity`](beamforming-potdc-convexity/README.md) — Convexity conjecture for the POTDC beamforming algorithm: exact counterexamples, unbounded loss from the usual start, and a safe rank-one case.
- [`silent-seamounts`](silent-seamounts/README.md) — Internal tides: proof that a round seamount on a rotating Earth can make exactly no internal tide for all tidal ellipses, a size limit, an explicit radius, and extensions to other models.
- [`iceberg-one-way`](iceberg-one-way/README.md) — Floating bodies: proof that a uniform convex body with one stable and one unstable floating position exists for each relative density except 1/2, an explicit polyhedron for ice in sea water, and partial results for floating logs (the general question about convex logs stays open).
- [`ocean-credits`](ocean-credits/README.md) — Ocean carbon removal: proof that CO₂ credits from separate model runs count too much and not too little (for alkalinity projects under a testable condition), with bounds, sharing rules and counterexamples without the condition.
- [`invisible-sea-structures`](invisible-sea-structures/README.md) — Water-wave cloaks: proof that an uneven seabed can be exactly invisible from one direction and can hide a thin post, and that no structure with an ordinary outer edge is invisible from all directions.
- [`elastic-transformation-cloaking`](elastic-transformation-cloaking/README.md) — Exact transformation cloaking of elastic waves: proof that no cavity shape can be cloaked in generalized Cosserat solids and in non-centrosymmetric gradient solids, and what is possible with supports, at selected frequencies and in a band.
- [`cable-capacity-concavity`](cable-capacity-concavity/README.md) — Concavity of submarine cable capacity in launch power: false peaks for uneven gain, including load-dependent gain, and an explicit condition for exactly one peak.
- [`dark-row-frog`](dark-row-frog/README.md) — Minimal fixed scalar intensity measurements and zero-delay omission analysis for noiseless aperiodic SHG FROG pulse recovery.
- [`ghost-fringe-identifiability`](ghost-fringe-identifiability/README.md) — Exact sampling and identifiability bounds separating molecular absorption lines from parasitic etalon echoes in calibrated dual-comb spectroscopy.
- [`sagnac-mirror`](sagnac-mirror/README.md) — Signed rotation and scale-factor identifiability under known bias reversal in scalar Sagnac interferometry.
- [`thermal-tree-one-port`](thermal-tree-one-port/README.md) — Generic one-port topological and conductance identification of insulated thermal trees with labeled heat capacities.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../README.md#ledger)
