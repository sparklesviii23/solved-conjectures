# Engineering & Linear-Scaling Operator Packages

**Vlad-Andrei Pomirleanu** · `(c) 2026 Vlad-Andrei Pomirleanu`

This directory contains self-contained source code, native Apple Silicon C++20/Metal kernels, portable CUDA source files, pre-run SHA-256 source locks, raw evaluation logs, verification scripts, and pure-vector figures for a lineage of linear-scaling pairwise operators, reversible integer coupling layers, deterministic reductions, and lossless lifting tokenization.

> **Important scope note (read first).**
> Every project below reports both confirmed systems measurements and open scientific failures.
> - **What is verified:** low-level memory/latency scaling on Apple M4 Pro (`10,485,760` generated-graph sites in `2.26 s`; `1,048,576` real 3D scan vertices trained in `0.542 s` inside `42.5 MB` of native Metal buffers; `100,000,000` raw bytes in a `21.23 s`, `648.9 MB` dense Metal causal step), exact reversible integer inversion (`0` changed bits), and `< 6 ppm` cross-backend agreement (`< 1.6 ppm` in `v4`, `< 0.8 ppm` in `Θ-Tok`).
> - **What is NOT proved:** on small benchmarks (`N <= 80`), `Θ-Net v1-v2` fall back to dense `N x N` matrices. Across `M1-M4` in `Θ-Net v4`, **shared classical physical/range initializers account for >98% of the reported accuracy** (shown directly in the zero-correction ablation below). On real short-chain RNA (`R1`), tertiary contact recovery remains **`0 / 42`**. On `100M`-byte causal language modeling (`Θ-Tok` `T2`), standard **`Byte BPE` beat `Θ-Tok` on all three domains**. None of the CUDA `SM75` files have been executed on physical NVIDIA hardware yet.

---

## 1. Visual Overview (Pure-Vector Editorial Plates)

| Plate | Topic | Light PNG | Dark PNG | Vector PDF |
|---:|---|---|---|---|
| **01** | Scaling & memory (`N = 256` to `10,485,760` gen. graph & `1,048,576` real scan) | [PNG](figures/fig1_lineage_scaling_overview_light.png) | [PNG](figures/fig1_lineage_scaling_overview_dark.png) | [PDF](figures/fig1_lineage_scaling_overview_light.pdf) |
| **02** | `Θ-Net v4` real-data audit: classical initializer (zero-correction) vs. fitted residual | [PNG](figures/fig2_v4_zero_correction_audit_light.png) | [PNG](figures/fig2_v4_zero_correction_audit_dark.png) | [PDF](figures/fig2_v4_zero_correction_audit_light.pdf) |
| **03** | `Θ-Tok`: lossless byte/wave throughput, `100M`-byte step, `T2` BPB, `T3` speech & `T4` spatial | [PNG](figures/fig3_theta_tok_summary_light.png) | [PNG](figures/fig3_theta_tok_summary_dark.png) | [PDF](figures/fig3_theta_tok_summary_light.pdf) |
| **04** | Limitations, `R1` reflection rates, `< 2 ppm` cross-backend parity & verification ledger | [PNG](figures/fig4_limitations_and_verification_light.png) | [PNG](figures/fig4_limitations_and_verification_dark.png) | [PDF](figures/fig4_limitations_and_verification_light.pdf) |

![Plate 1 — Scaling and memory from N = 256 to N = 10,485,760](figures/fig1_lineage_scaling_overview_light.png)

![Plate 2 — Theta-Net v4 real-data audit: zero correction vs fitted residual](figures/fig2_v4_zero_correction_audit_light.png)

![Plate 3 — Theta-Tok codec, 100M-byte causal step, T2 BPB, and T3 speech](figures/fig3_theta_tok_summary_light.png)

![Plate 4 — Open failures, R1 reflections, cross-backend parity, and verification ledger](figures/fig4_limitations_and_verification_light.png)

---

## 2. Complete Lineage Table (`PlanarTriMul` → `Θ-Net v4` & `Θ-Tok`)

All timings below were measured on an **Apple M4 Pro (24 GB)** at **`$0.00` cloud spend** unless noted. **Generated-graph timings** (`v1–v3`) and **real-data timings** (`v4`) use different workloads and must not be conflated.

| Stage | Package | Main Engineering / Math Change | `A` RMSD ↓ | `D` Error ↓ | `R1` RMSD / Refl. ↓ | `R2` Bond MAE ↓ | Peak Scaling Measured (M4 Pro) |
|---:|---|---|---:|---:|---:|---:|---|
| — | *Baseline: `Dense`* | Explicit $N \times N$ pair table + $O(N^3)$ triangle product | `4.6646` | `0.39806` | `17.795` / `75.5%` | `0.27846` | `97.59 s` @ `2,048` fwd; failed `7,905` (8 GB heap) |
| — | *Baseline: `Pairmixer`* | Factorized $O(N^2)$ pair mixing | `4.4416` | `0.40734` | `16.720` / `35.3%` | `0.27641` | `11.95 s` @ `2,048` fwd; failed `11,177` (8 GB heap) |
| — | *Baseline: `EGNN`* | Local $O(N)$ equivariant message passing (no pair table) | `7.5122` | `0.39208` | — | — | `452.3 ms` @ `32k` (`v1`); `2.765 s` @ `1.05M` step (`v4`) |
| **1** | [`planar-trimul`](planar-trimul/README.md) | Block-low-rank planar triangle contraction (`4.49 GB` at `8,192`) | — | — | — | — | Sub-cubic kernel foundation |
| **2** | [`gauge-multipole-tensor`](gauge-multipole-tensor/README.md) | `GMT-v1` (k-d tree multipoles) & `BMH-Net` (LSH fibers) | `6.78` / `6.40` | `0.401` / `0.394` | — | — | `19.07 s` / `3.66 s` @ `32k` fwd |
| **3** | [`kbc-net`](kbc-net/README.md) | Pivoted Schur cross (`8` global pivots + sparse edges) + MDS | `4.5097` | `0.24028` | `18.959` *(L4)* | `1.608` *(L4 RMSD)* | `12.73 s` @ `32k` fwd (`65k` on A100) |
| **4** | [`omega-net`](omega-net/README.md) | 30-bit fixed-grid reduction, reversible `int64` coupling, QR | `4.4199` | `0.25549` | `15.678` / `52.0%` | `0.15445` | `5.97 s` @ `32k` fwd |
| **5** | [`omega2-net`](omega2-net/README.md) | Exact integer proof of Sinkhorn overflow & double-sided cap | `4.6993` | `0.36617` | — | `1.287` *(L4 RMSD)* | `1.67 s` @ `32k` fwd |
| **6** | [`xi-net`](xi-net/README.md) | Nilpotent jet algebra, sub-second `32k` forward | `4.8452` | `0.23365` | — | — | `964.7 ms` / `8.49 GB` @ `32k` |
| **7** | [`sigma-net`](sigma-net/README.md) | `< 0.7 ms` C++ stack partition, 4-sheet rigid chain solver | `4.4207` | `0.23211` | `15.440` / `15.7%` | `0.01460` | `713.3 ms` / `7.40 GB` @ `32k` |
| **8a** | [`theta-net` (`v1.0`)](theta-net/README.md) | Dual spectral QR seed, rigid stem welds, rank-64 ensemble | `4.2661` | `0.23202` | `16.030` / `45.1%` | `0.01462` | `641.9 ms` / `8.23 GB` @ `32k` |
| **8b** | [`theta-net` (`v2.0`)](theta-net/README.md) | Two-level global+leaf Schur (`16` slots), row-tiled streaming | `4.2124` | **`0.23037`** | `15.075` / `27.5%` | `0.01178` | `134.2 ms` / `1.29 GB` @ `32k`; `262k` fwd in `1.04 s` |
| **9** | [`theta-net/v3`](theta-net/v3/README.md) | Two-tile `16 MiB` Metal arena, `int32` shears, FP16 sliced matmul, portable `SM75` CUDA | **`4.2047`** | `0.23040` | `15.849` / `65.7%` | `0.00783` | **`649.2 ms` / `1.124 GB` @ `1.05M` step; `2.26 s` @ `10.48M` fwd** *(gen. graph)* |
| **10** | [`theta-net/v4`](theta-net/v4/README.md) | Unified per-site operator (`81,920` tangent rank lower bound), covalent chirality, 4 real macro-datasets | — | — | `14.558` / `18.6%` | **`0.00664`** | **`0.542 s` / `42.5 MB` buf. (`2.23 GB` comb.) @ `1.05M` real scan step** |
| **11** | [`theta-tok`](theta-tok/README.md) | Lossless modular lifting codec (`0` bit errors), causal prefix tree, dense Metal `100M`-byte step | — | — | `15.672` *(lifted)* | — | **`225–271 MB/s` codec; `21.23 s` / `0.649 GB` @ `100M`-B causal step** |

---

## 3. What Was Tested in `Θ-Net v3`, `Θ-Net v4`, and `Θ-Tok`

### [`theta-net/v3`](theta-net/v3/README.md) — Two-Tile Metal Arena & 10.48M Generated-Graph Scaling
- **Measured scaling (generated graphs):** `32,768` supervised step in `27.54 ms` (`0.213 GB` active); `1,048,576` supervised step in `649.21 ms` (`1.124 GB` active, `1.682 GB` combined); `10,485,760` forward pass in `2.257 s` including preparation (`6.355 GB` combined, using a reduced 16-mode projection).
- **Numerical verification:** `3,384 / 3,384` tests passed across Metal, MLX CPU, and PyTorch CPU; `325 / 325` unique corruption traps rejected; `0` changed output bits across tile widths; worst cross-backend parity error `5.86 ppm`. Direct frozen replay passed (`28 / 44` preregistered criteria passed).
- **Known limits in `v3`:** At `N > 512`, transport used a shared `10,048`-scalar map on a generated analytic target. The `77.7%` dictionary allocation hurt generalization on small sets. `R1` had `0 / 42` grouped hits and `65.69%` mirror reflections because cross-rung signed volumes flipped on mis-paired stems.

### [`theta-net/v4`](theta-net/v4/README.md) — Real-World Macro-Scale Benchmarks (`10k` to `1,048,576` Real Sites)
Evaluated six parameter-matched families (`749,760` trainable scalars each; `762,916` total with shared controls, 3 seeds each = `126` fits) on real public datasets under a frozen source lock (`16 / 17` registered thresholds met; `2,016` tests; `599` unique corruptions rejected; `1.527 ppm` worst parity error; certified tangent rank lower bound `81,920` across `182/182` active blocks).
- **`M1` Macromolecular Assemblies (RCSB PDB):** `7K00` polymer (`10,133` sites): `3.562 Å` RMSD, `0.897` agreement (`0%` refl.). `7K00` all-atom (`142,090` heavy atoms): `2.704 Å` RMSD, `0.930` interface F1 (`0.788 s` end-to-end, `29.2 ms` operator). `4V88` all-atom (`208,282` heavy atoms): `4.584 Å` RMSD, `0.903` interface F1 (`1.213 s`, `36.9 ms` operator).
- **`M2` Chromatin Geometry (`IMR90` Hi-C + `4DN` DNA-FISH):** `chr2` (`242,194` loci): Spearman `ρ = 0.8190` (`3,160` probe pairs). Whole genome (`1,000,000` loci): `ρ = 0.7744` (`25,624` probe pairs).
- **`M3` Amorphous Silicon (`262,144` atoms):** `0.1065 Å` RMSD, `0.0252 Å` bond MAE (`0.260 s`, `32.7 ms` operator).
- **`M4` Stanford Dragon 3D Scan (`1,048,576` real vertices):** Full supervised update in **`0.5424 s`** using **`42.53 MB`** active native Metal buffers (`2.227 GB` combined) vs. `2.765 s` (`EGNN`), `3.117 s` (`EquivVec-Net`), and `3.179 s` (`GeoLinFormer`). Held-out `1,048,576`-vertex forward: `3.450 s` (`130.2 ms` operator), `0.429` RMSD, `0.947` normal cosine.
- **Continuity (`R1`, `R2`):** Multi-scale covalent dihedral chirality lowered `R1` reflections from `65.69%` (`v3`) to **`18.63%`** (`< 20%` gate met), and `R2` bond MAE reached **`0.006644 Å`**.

### [`theta-tok`](theta-tok/README.md) — Lossless Modular Lifting Codec & `100M`-Byte Causal Step
Verified with `18,196` checks, `10,512` adversarial round-trip trials (`0` changed bits), `516` unique corruption traps, `0` changed causal-prefix bits, and worst surrogate gradient error `0.201 ppm` (`0.777 ppm` for the dense Metal `100M`-byte step).
- **Lossless throughput (`100M` bytes):** `225.4–237.3 MB/s` encode and `260.9–263.4 MB/s` decode (`24×` faster encode than `Byte BPE` at `9.6 MB/s`).
- **`100M`-byte causal training step (`137,216` params):** Primary enrolled step averaged `43.79 s` (`634.19 MB` peak RAM). Secondary dense Metal `8×8` SIMD-group step averaged **`21.23 s` (`648.92 MB` peak RAM)**.
- **Streaming speech (`T3`):** `3,618×` real-time lossless (`0` bit error) and `4,406×` real-time compact (`0.5006` bits/sample, `8.67 dB` SNR, `94.11 MB` peak RAM). Exploratory cell-split refinement reached `256/256` active codes in all 3 seeds (`8.73 dB` SNR).
- **Spatial lifting (`T4`):** `4.86×` trunk speedup and `6.66×` graph-memory reduction on `7K00`; after replacing coarse-edge sorting with stable row binning, full end-to-end inference reached `1.103×` (`7K00`), `1.091×` (`4V88`), and `1.194×` (`1.05M` scan) with `81/81` byte-identical outputs.

---

## 4. Honest Limitations, Failed Checks & Audit Disclosures

We keep every failed threshold, negative ablation, and methodological caveat visible on the front page:

| Issue | Package(s) | Exact Observation |
|---|---|---|
| **Classical initializers dominate 3D accuracy** | `v1–v4` | All six families in `v4` share identical physical/range initializers and post-processing. The zero-correction column (learned residual = `0`) already gets `2.7094 Å` vs. `2.7039 Å` (`7K00`), `0.8175` vs. `0.8190` (`chr2`), `0.1063` vs. `0.1065 Å` (`a-Si`), and `0.4220` vs. `0.4287` (`1.05M` dragon). The neural network adds only small refinements on these tasks. |
| **Silent dense fallback at small $N$ (`v1–v2`)** | `v1–v2` | `config.py` switches to dense $N \times N$ matrices at $N \le 80$ (covering all of `R2` and `R1` in `v1–v2`), so `v2` did not evaluate accuracy inside the `N > 512` 16-slot regime. |
| **Synthetic `planted()` chain is not a real virus** | `v2–v3` | Earlier `30,000–32,768`-nt ribbon scaling used an untrained model on a synthetic random string with one pasted 18-bp terminal complement. It measures corridor/solver speed, not real viral genome folding. |
| **Zero-MSA RNA tertiary contacts remain unsolved** | `v2–v4` | `R1` grouped contacts (`< 8 Å`, gap `>= 12`) remained **`0 / 42`** across `v2`, `v3`, and `v4`. |
| **1D genomic separation beats `M2` genome FISH `ρ`** | `v4` | On the `1,000,000`-locus genome, 1D contour separation alone exceeded the reconstructed 3D genome's `0.7744` DNA-FISH correlation, and masked loop F1 remained near zero (`4.6e-5`). |
| **`Byte BPE` beats `Θ-Tok` on 90s text BPB** | `theta-tok` | In `T2`, `Byte BPE` achieved lower bits/byte on code (`2.915` vs `3.081`), prose (`3.180` vs `3.432`), and reference (`1.861` vs `1.917`). No learned model solved 12-digit exact string arithmetic (`0/768`; multi-limb CRT control: `768/768`). |
| **Universal shift equivariance is mathematically false** | `theta-tok` | A constant cyclic ring admits no nontrivial bounded-gap shift-equivariant partition; `143 / 370` adversarial generated shifts changed cuts (while all `555` real held-out shift trials had `0` cut changes). |
| **Unused speech code (seed 13)** | `theta-tok` | Primary compact speech run left `1 / 256` labels unused on seed 13 (`255/256`); the exploratory cell-split fix reached `256/256` on all 3 seeds. |
| **Guarded Metal heap walls, not physical 24 GB OOM** | `v4` | `Dense` (`7,905`) and `Pairmixer` (`11,177`) failed inside a reproducible `8.00 GB` private Metal heap chosen to protect the `9.25 GB` combined guard. |
| **External NVIDIA `SM75` CUDA unexecuted** | `v3, v4, tok` | Portable `SM75` CUDA sources and host verifiers passed syntax/host checks on macOS; live execution on an RTX 2060 / L4 GPU has not been run yet. |
| **Minor custody/verifier notes** | `v2, v4` | `v2`'s frozen verifier stopped on one duplicate corruption label (`187` unique of `188` rejected; `verify_evidence.py` passed). `v4` relocated 6 macOS Finder `.DS_Store` files into `.work/finder-recovery/` with hashes preserved. |

---

## 5. GitHub Repository Note on Large Binary Assets

To keep repository clones lightweight while preserving complete auditability, downloaded public raw datasets (`data/`), local scratch caches (`.work/`, `tmp/`), and large binary checkpoint/coordinate dumps (`*.npz`) in `theta-net/v3`, `theta-net/v4`, and `theta-tok` are excluded from Git tracking. All source code, native Metal/C++/CUDA kernels, protocols, SHA-256 locks, JSON measurement records, verification scripts, reports, and vector figures are included in full.

---

## 6. Physics & Inverse-Problem Identifiability Packages

- [`dark-row-frog`](dark-row-frog/README.md) — Minimal fixed scalar intensity measurements and zero-delay omission analysis for noiseless aperiodic SHG FROG pulse recovery.
- [`ghost-fringe-identifiability`](ghost-fringe-identifiability/README.md) — Exact sampling and identifiability bounds separating molecular absorption lines from parasitic etalon echoes in calibrated dual-comb spectroscopy.
- [`sagnac-mirror`](sagnac-mirror/README.md) — Signed rotation and scale-factor identifiability under known bias reversal in scalar Sagnac interferometry.
- [`thermal-tree-one-port`](thermal-tree-one-port/README.md) — Generic one-port topological and conductance identification of insulated thermal trees with labeled heat capacities.
