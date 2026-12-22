# Θ-Net (`v1.0` & `v2.0` Archival Root) — Linear-Scaling Reversible Pair Geometry & Two-Level Schur Streaming

**Vlad-Andrei Pomirleanu** · `(c) 2026 Vlad-Andrei Pomirleanu`

> **Archival Subfolder Note (`v1-v2/`):** This subfolder preserves the complete original `Θ-Net v1.0` and `Θ-Net v2.0` files, logs, trained `.npz` checkpoints, and vector figures intact. For the latest **`Θ-Net v5.0`** zero-solver conservative 3D operator (plus `v4.0` and `v3.0`), see the **[master `Θ-Net` README (`../README.md`)](../README.md)** and the **[engineering index (`../../README.md`)](../../README.md)**.

**Architecture Lineage:** [1. PlanarTriMul](../../planar-trimul/README.md) → [2. GMT-v1 & BMH-Net](../../gauge-multipole-tensor/README.md) → [3. KBC-Net](../../kbc-net/README.md) → [4. Ω-Net](../../omega-net/README.md) → [5. Ω²-Net](../../omega2-net/README.md) → [6. Ξ-Net](../../xi-net/README.md) → [7. Σ-Net](../../sigma-net/README.md) → **[8. Θ-Net (`v1.0` – `v5.0`)](../README.md)** → [9. Θ-Tok](../../theta-tok/README.md)

**Newer Versions (inside `../`):**
- **`v5.0` (latest — zero-solver conservative 3D operator):** [Master `v5.0` README](../README.md) · [`v5/` Package](../v5/README.md) · [`v5` Results](../v5/RESULTS.md) · [`v5-Stage2` Fast Pure-Pivot](../v5/stage2-multipole/README.md) · [`v5-Stage1` Bench](../v5/stage1-bench/README.md)
- **`v4.0`:** [README](../v4/README.md) · [Results](../v4/RESULTS_THETA_V4.md) · [Math](../v4/MATHEMATICS_THETA_V4.md) · [Research](../v4/research.md) · [Archive Notes](../v4/GIT_ARCHIVE_NOTES.md)
- **`v3.0`:** [README](../v3/README.md) · [Results](../v3/RESULTS_THETA_V3.md) · [Math](../v3/MATHEMATICS_THETA_V3.md) · [Research](../v3/research.md) · [Archive Notes](../v3/GIT_ARCHIVE_NOTES.md)

> **Post-audit & limitations note:** See the [engineering index](../../README.md) and [master `Θ-Net v5.0` README](../README.md) for the full comparison across all versions, the zero-solver `v5.0` resolution, and open boundaries. In particular: (1) `v1.0`/`v2.0` `config.py` falls back to dense `N x N` matrices for `N <= 80` (all of `R1` and `R2`), so `v2` did not measure accuracy in the `N > 512` 16-slot regime; (2) in `v1–v4`, shared classical physical/range initializers and post-processing account for most of the reported 3D accuracy (`>98%` on `M1–M4` in `v4`'s zero-correction table, which motivated the `base = 0` `Θ-Net v5.0` operator); (3) the `30,000–32,768`-nt ribbon test in `v2–v3` runs an untrained model on a synthetic random string with a planted 18-bp stem, not a real viral genome; (4) `R1` tertiary contacts remain `0/42` across `v2–v4`; and (5) `SM75` CUDA remains unexecuted on physical NVIDIA hardware.

**Θ-Net v2.0 Records:** [v2 Measured Results & Decision Register](RESULTS_THETA_V2.md) · [v2 Mathematical Specification](MATHEMATICS_THETA_V2.md) · [Development Trials & Diagnostics](research.md) · [Handoff & Replay Guide](handoff.md) · [v2 Aggregate Data (`theta_v2_measurements.json`)](results/theta_v2_measurements.json)  
**Θ-Net v1.0 Archival Records:** [v1 Measured Results](RESULTS_THETA.md) · [v1 Mathematical Specification](MATHEMATICS_THETA.md) · [v1 Aggregate Data (`theta_measurements.json`)](results/theta_measurements.json)

---

## 1. What This Project Does and Why the Problem Is Difficult

This directory contains the complete source code, native Apple Silicon C++ kernels, mathematical derivations, pre-run SHA-256 source locks, per-seed trained model checkpoints, measurement logs, and publication vector plates for **Θ-Net (`v1.0` and `v2.0`)**.

Θ-Net addresses a core geometric reconstruction problem. Given an ordered or bonded system of $N$ sites—observed only through noisy pairwise correlation matrices, a four-symbol linear sequence (`A`, `C`, `G`, `U`) without multiple-sequence alignments, or a covalent molecular graph—predict consistent three-dimensional coordinates $X \in \mathbb{R}^{N \times 3}$ and recover long-range spatial contacts ($|i - j| \ge 12$, Euclidean distance $< 8.0\text{ Å}$).

Standard geometric deep learning separates into two incompatible regimes on this problem:

1. **Dense quadratic pair models (`Dense`, `Pairmixer`) are accurate at small $N$ but hit a severe memory and runtime wall.** To enforce three-dimensional triangle consistency across triples $(i, k, j)$, a dense pair network allocates an $N \times N \times c_z$ tensor ($\Theta(N^2)$ memory) and executes triangle multiplication updates ($\Theta(N^3)$ arithmetic operations). On a local Apple M4 Pro under a `10.5 GB` combined memory ceiling, a 6-block `Dense` baseline (`~762k` parameters) requires **`97.587 s` and `7.807 GB`** for one forward pass at $N = 2,048$. It fails preflight memory checks before $N = 4,096$. For full supervised training steps, `Dense` stops at $N = 256$ (`804.220 ms`, `2.903 GB`) and `Pairmixer` stops at $N = 512$ (`1,729.823 ms`, `5.104 GB`).
2. **Pure local $O(N)$ message-passing models (`EGNN`) scale to large $N$ but lose global metric consistency.** Local equivariant graph convolutions update each site only from its immediate neighborhood. At $N = 32,768$, `EGNN` completes a forward pass in `452.256 ms` (`3.186 GB`). Without global pairwise triangulation or spectral distance projection, local coordinate nudges fail to resolve long-range frustration across a 30-unit domain (`7.512 Å` RMSD on `Benchmark A` versus `4.665 Å` for `Dense`; `0.39208` relative distance error on the 10-dimensional non-Euclidean projection test `Falsifier D`).

Θ-Net (`749,184` trainable parameters in `v1.0`; `754,176` trainable parameters and `758,128` total scalars including all `3,952` registered numeric controls in `v2.0`) bridges these two regimes on a single consumer workstation (**Apple M4 Pro**, `$0.00` external cloud expenditure) while enforcing **bit-exact cross-backend repeatability** and **part-per-million (`< 10 ppm`) forward and gradient agreement** across GPU and CPU arithmetic paths.

### Summary of Locked Outcomes: `Θ-Net v1.0` vs. `Θ-Net v2.0`

Every version is evaluated against preregistered thresholds in [`protocol/criteria.json`](protocol/criteria.json) before held-out test coordinates are unsealed. Confirmed gains and failed thresholds remain side by side in the permanent record.

| Evaluation Domain | Primary Metric (`3` seeds unless noted) | Θ-Net `v1.0` | **Θ-Net `v2.0`** | Lineage Rank (`v2.0`) | `v2.0` Verdict |
|---|---|---:|---:|---|---|
| **Benchmark A** (`N = 64..256` frustrated 3D ensembles) | 3D RMSD / Distance agreement | `4.26610 Å` / `0.48322` | **`4.21244 ± 0.00414 Å`** / **`0.49156`** | **`#1` of `12`** (`6,042×` faster than `Dense` at `2,048`) | **PASS** (clears `>= 0.485` too) |
| **10D Falsifier D** (`rank-12` metric projection to $\mathbb{R}^3$) | Relative distance error / Rank-5 violations | `0.23202` / `0` | **`0.23037 ± 0.00001`** / **`0`** | **`#1` of `12`** (`Dense` `0.39806`, `Pairmixer` `0.40734`) | **PASS** (`0` floor violations) |
| **R1 Historical Split** (`9` short 4-symbol chains, `N = 45..52`) | Proper $\mathrm{SO}(3)$ RMSD / Agreement | `16.0297 Å` / `0.46082` | **`15.0746 ± 0.4672 Å`** / **`0.56546`** | **`#1` of `6`** on RMSD, agreement, bond MAE (`0.4465 Å`) | **PASS** shape (`0` hits / `27.45%` refl. **FAIL**) |
| **R1-Scratch** (`21` distinct 4-symbol chains, `N = 42..267`) | Proper $\mathrm{SO}(3)$ RMSD / Agreement | **`19.9682 Å`** / `0.40389` | `20.7897 ± 0.2632 Å` / **`0.47382`** | **`#1` of `6`** on agreement & bond MAE (`0.4827 Å`; `#2` RMSD) | **PASS** (`31.88%` refl. `< 30%` **FAIL**) |
| **R1-Scratch Contacts** (`< 8.0 Å`, $\|i - j\| \ge 12$, zero alignment) | Grouped hits / Dipole & weld survivors | `30` (`0` dipole, `15` weld) | **`67` hits** (`33.43` exp.; **`4` dipole, `18` weld**) | **`#1` of `6`** on raw hits (`2.00×` uniform; welds `16.22%` prec.) | **PASS** |
| **R2 Molecular Graphs** (`500` held-out `QM9` test molecules) | Proper $\mathrm{SO}(3)$ RMSD / Bond MAE | `1.17932 Å` / `0.01462 Å` | **`1.15403 ± 0.00144 Å`** / **`0.01178 Å`** | **`#1` of `6`** on RMSD, agreement, bond MAE (`23.6×` vs `Dense`), overlap (`0.00%`) | **PASS** |
| **Graph Scaling at $N = 32,768$** (eager `FP32` on M4 Pro) | Prep / Forward / Step / Step peak RAM | `485.6 ms` / `641.9 ms` / `2.40 s` / `8.231 GB` | **`11.00 ms` / `134.17 ms` / `544.31 ms` / `1.286 GB`** | **`44.1×` faster prep, `4.78×` faster fwd, `6.40×` less RAM** | **PASS** (slopes `0.887` fwd / `0.916` step) |
| **Extreme Graph Scaling ($N = 131,072$ & $262,144$)** | `131,072` full step / `262,144` forward | *not reached* | **`2.144 s` (`4.162 GB`)** / **`1.044 s` (`3.874 GB`)** | **`68.7 billion` implicit ordered pairs at $N = 262,144$** | **PASS** |
| **Four-Sheet Chain Scaling ($N = 30,000$ & $32,768$)** | End-to-end 4-sheet fold / Active RAM | *dense $O(N^2)$ sheet limit* | **`1,059.3 ms` (`0.924 GB`)** / **`1,151.8 ms` (`0.885 GB`)** | **`100%` (`18/18`) planted boundary rungs at `5.900 Å`** | **PASS** (`0.0214%` clashes/site) |
| **Numerical Qualification** (`Metal`, `MLX CPU`, `PyTorch CPU`) | Unit tests / `168` directional parity checks | `675/675` / `5.86 ppm` out | **`1,428 / 1,428`** / **`4.62 ppm` out, `2.99 ppm` grad** | `0` bit errors on `16,777,214 × 3` subnormals & `567` tile checks; `3,883/3,883` byte replays | **PASS** (`31/31` qualification) |

![Graph Scaling to 262,144 Sites Across 12 Architectures](figures/fig1_v2_scaling_262k_light.png)
*Θ-Net v2.0 Plate 1 — Log-log forward latency, full supervised Adam+EMA update step latency, and active device memory from $N = 256$ to $N = 262,144$ across all 12 architectures on Apple M4 Pro. Formats: [Light PNG (300 DPI)](figures/fig1_v2_scaling_262k_light.png) · [Dark PNG (300 DPI)](figures/fig1_v2_scaling_262k_dark.png) · [Vector PDF](figures/fig1_v2_scaling_262k_light.pdf).*

---

## 2. Where the Project Started and What Changed Across 12 Architectures

Θ-Net was not designed in a single jump. Beginning from low-rank planar triangle multiplication ([`PlanarTriMul`](../../planar-trimul/README.md)), it spans twelve evaluated 3D coordinate models (`3` external baselines + `9` successive mathematical iterations), all tested on the same frozen data splits and matched parameter scale (`~746k–764k` parameters). Examining what failed in each earlier generation clarifies why every mathematical operator in `v1.0` and `v2.0` exists:

1. **External Baselines (`Dense`, `Pairmixer`, `EGNN`):**
   - `Dense` (`O(N^3)` explicit triangle updates + spectral MDS readout) established the dense pair baseline (`4.665 Å` on `A`, `17.795 Å` on `R1`, `1.184 Å` on `R2`), but failed on `10D Falsifier D` (`0.39806`) and exhausted memory after $N = 2,048$ (forward) and $N = 256$ (training update).
   - `Pairmixer` improved `A` RMSD to `4.442 Å` and reduced $N = 2,048$ forward latency to `11.954 s`, yet scaled super-quadratically, failed `Falsifier D` (`0.40734`), and stopped training updates after $N = 512$.
   - `EGNN` achieved linear forward speed (`30.023 ms` at $N = 2,048$; `452.256 ms` at $N = 32,768$), but lacked global distance triangulation (`7.512 Å` on `A`, `#12` of `12`).
2. **`GMT-v1` (Gauge Multipole Tensor v1 — `6.781 Å` on `A`, `19.073 s` at $N = 32,768$, [`../gauge-multipole-tensor`](../../gauge-multipole-tensor/README.md)):**
   - *Design:* Replaced the $N \times N$ pair matrix with k-d tree multipole expansions, associative fiber couplings, and local coordinate steps.
   - *Failure modes:* Checking pairwise correlations one isolated site at a time drowned weak segment-level contact signals under per-site noise (`49%` contact recovery vs. `98%` for `Dense`). Small local coordinate nudges (`0.25` units per block) could not transport rigid segments across a 30-unit box. Rebuilding k-d trees on the CPU inside the forward pass broke gradients and raised the scaling exponent to `1.250`.
3. **`BMH-Net` (Bose–Minkowski Holographic Tensor — `6.400 Å` on `A`, `3.663 s` at $N = 32,768$, [`../gauge-multipole-tensor`](../../gauge-multipole-tensor/README.md)):**
   - *Change:* Moved locality-sensitive hashing, neighbor-of-neighbor expansion, and kernel interactions onto the GPU (`forward slope 0.927`, `5.2×` faster at $N = 32,768$).
   - *Failure mode:* Random-feature coordinate forces caused gradient spikes unless detached, and local updates still missed global distance geometry (`6.400 Å` on `A`, `0.39353` on `D`).
4. **`KBC-Net` (Krein–Schoenberg Bipartite Cross Network — `4.510 Å` on `A`, `0.24028` on `D`, [`../kbc-net`](../../kbc-net/README.md)):**
   - *Change:* Represented the implicit pair matrix through `8` shared pivot rows, `8` shared pivot columns, and sparse dynamic residual edges, paired with closed-form gather adjoints for restricted triangle contractions and global Guttman stress majorization.
   - *Outcome and remaining gap:* Cut `Benchmark A` RMSD from `6.400 Å` to `4.510 Å` (`#1` agreement at `0.49507`) and cut `Falsifier D` error from `0.39353` to `0.24028`. However, `KBC-Net` trailed `Pairmixer` on `A` RMSD (`4.442 Å`), failed strict cross-hardware FP32 gradient parity (`0.202` max relative gradient discrepancy from ill-conditioned pivot inversion and non-associative floating-point sums), and recovered `0 / 52` long-range contacts on `R1`.
5. **`Ω-Net` (Dyadic Common-Grid & Reversible Integer Shears — `4.420 Å` on `A`, `15.678 Å` on `R1`, `1.183 Å` on `R2`, [`../omega-net`](../../omega-net/README.md)):**
   - *Change:* Replaced floating-point reductions with order-independent **30-bit dyadic integer grid sums**, replaced activation-storing residual layers with **algebraically reversible shears over $\mathbb{Z}/2^{64}\mathbb{Z}$**, stabilized small-matrix solves via explicit **augmented Householder QR**, added signed-volume chirality checks, and preconditioned chain backbones with an $O(N)$ tridiagonal-Woodbury solver.
   - *Outcome and remaining gap:* Reached `4.41987 Å` on `Benchmark A` and passed GPU parity, yet drifted to `0.25549` on `Falsifier D` and remained at `0` excess grouped hits on `R1`.
6. **`Ω²-Net` (Capped Sinkhorn Transport & Exact Integer Interval Proof — `4.699 Å` on `A`, `1.668 s` at $N = 32,768$, [`../omega2-net`](../../omega2-net/README.md)):**
   - *Change:* Introduced low-rank Sinkhorn valence transport for contact pairing. An exact $10^{30}$-scale integer interval proof uncovered a counterexample showing that four raw Sinkhorn iterations can exceed a `0.5` site capacity bound (`0.519844 > 0.5`). A symmetric double-sided diagonal cap (`S' = T S T`) proved `<= 0.5` (`0.484204` on the counterexample) in linear time.
   - *Failure mode:* Removing explicit triangle contractions and spectral seeding degraded `A` RMSD to `4.699 Å` and `D` error to `0.36617`.
7. **`Ξ-Net` (Nilpotent Jet & Ihara Cycle Trunk — `4.845 Å` on `A`, `0.23365` on `D`, `964.671 ms` at $N = 32,768$, [`../xi-net`](../../xi-net/README.md)):**
   - *Change:* Restored eigenvalue shrinkage on `D` (`0.23365`) and pushed $N = 32,768$ forward inference below `1.0 s` (`964.671 ms`) with full 32,768-site training steps (`3.954 s`, `8.491 GB`).
   - *Failure mode:* Splitting the fixed `~750k` parameter budget across multi-component jet channels starved the primary pair representation on `Benchmark A` (`4.845 Å`).
8. **`Σ-Net` (Sub-Millisecond C++ Stack Partition, Fatgraph Cohomology & 4-Sheet Rigid Cylinder Origami — `4.421 Å` on `A`, `0.23211` on `D`, `15.440 Å` on `R1`, `1.178 Å` on `R2`, [`../sigma-net`](../../sigma-net/README.md)):**
   - *Change:* Unified the reversible 32-slot pair sheaf with a `< 0.7 ms` compiled C++ cooperative stack partition, planar fatgraph boundary cycles, unimodular dual-cut cohomology ($B R^\top = I_m$), a 4-sheet rigid Cayley cylinder origami solver, and 4-frame James–Stein shrunk spectral majorization.
   - *Diagnostic autopsy of `Σ-Net`:* `Σ-Net` ranked `#1` at the time on `D`, `R1` RMSD, and `R2`, yet missed `#1` on `A` by `0.00085 Å` and scored `0` excess contacts because: (a) planar (`genus = 0`) rules banned stem-to-stem contacts, (b) pulling antiparallel duplex centers (`15.15 Å` wide) toward `5.8 Å` fought double-helical geometry, (c) vertex-disjoint single-edge selection discarded 2D contact clusters, and (d) 60 of 64 sequence modes were deterministic cosine waves.
9. **`Θ-Net (v1.0)` (Dual Krein–Schoenberg Seed & Decorated Teichmüller Chain Geometry — `4.266 Å` on `A`, `0.23202` on `D`, `30` `R1-Scratch` hits):**
   - Introduced a **dual Krein–Schoenberg Householder-QR + polar-aligned spectral seed** (`#1` of `11` on `A` and `D`), $\mathrm{SE}(3)$ flush coaxial cylinder welds (`53.23×` contact enrichment on `R1-Scratch`), soft hyperbolic face laminations, chiral $5'$ half-pitch major-groove projection, a full-rank `64`-mode thermodynamic ensemble, and $3 \times 3$ Ising contact plaquettes.
   - *Remaining `v1.0` bottlenecks:* Wrapping full stages in `mx.checkpoint` spiked $N = 32,768$ training memory to `8.231 GB` (`2.404 s`/step); single-threaded host preparation took `485.64 ms`; dense `(4, N, N, 3)` sheet distances prevented 32,768-site 4-sheet chain folding; stiff 9-edge `27 × 27` Ising plaque pulls caused Sheet 0 to veto recruited patches (`0` surviving patch hits); and `Benchmark A` missed the stricter `>= 0.485` agreement target (`0.48322`).
10. **`Θ-Net (v2.0)` (Two-Level Orthogonal Schur Multigrid, Terminal-State Shear Reversal, Row Streaming & Posterior Contact Dipoles — `4.212 Å` & `0.4916` on `A`, `0.23037` on `D`, `15.075 Å` on `R1`, `1.154 Å` / `0.01178 Å` on `R2`, `67` `R1-Scratch` hits, `262,144` sites in `3.874 GB`):**
    - Replaces flat `P = 8` global pivoting at large orders with an **orthogonal 3-scale sheaf** (`8` global pivots $\oplus$ `4` leaf pivots per `64`-site leaf $\oplus$ `4` symmetric residual edges, `>= 9.425×` product-error reduction and `>= 2,032` certified triangle rank at $N = 32,768$).
    - Replaces `mx.checkpoint` stage replay with **terminal-state integer shear inversion** on Apple `simdgroup_float8x8` tiles plus **bounded row-interval streaming** (`0` changed forward bits across `567` partial-leaf tail checks, cutting $N = 32,768$ training RAM `6.40×` to `1.286 GB` and extending training to `131,072` sites in `4.162 GB` and forward evaluation to `262,144` sites in `3.874 GB`).
    - Moves graph preparation, complementary `k`-mer corridor seeding ($N > 300$), and spatial clash exclusion into **compiled Apple Silicon C++20 / NEON libraries** (`11.00 ms` prep at `32,768`; `1.152 s` and `0.885 GB` for a full `32,768`-symbol 4-sheet ribbon fold recovering `18 / 18` planted boundary rungs).
    - Compresses each $3 \times 3$ contact patch into a **Boltzmann-weighted rank-one contact dipole** solved via an exact $3 \times 3$ cofactor Schur inverse with $\pm 3$-site flanking spring relief—yielding the first **`4` surviving recruited dipole hits** alongside **`18` surviving coaxial weld hits** (`67` total `< 8.0 Å` hits on `R1-Scratch`), while sweeping **`#1` on `A`, `D`, `R1` RMSD/agreement, and `R2` RMSD/bond MAE**.

![Twelve-Architecture Geometric Accuracy and Contact Survival](figures/fig3_twelve_model_accuracy_light.png)
*Θ-Net v2.0 Plate 3 — Twelve-architecture joint geometric error frontier (`Benchmark A` vs. `10D Falsifier D`), ranked `Benchmark A` RMSD and agreement with per-seed dots, symmetric 60-second public 3D proper $\mathrm{SO}(3)$ benchmarks (`R1` and `R2`), and 5-stage `R1-Scratch` contact survival. Formats: [Light PNG (300 DPI)](figures/fig3_twelve_model_accuracy_light.png) · [Dark PNG (300 DPI)](figures/fig3_twelve_model_accuracy_dark.png) · [Vector PDF](figures/fig3_twelve_model_accuracy_light.pdf).*

![Archival v1.0 Eleven-Generation Accuracy and Latency Pareto Frontier](figures/fig1_lineage_pareto_light.png)
*Archival v1.0 Plate 1 — Eleven-architecture baseline Pareto frontier prior to `Θ-Net v2.0`. Formats: [Light PNG](figures/fig1_lineage_pareto_light.png) · [Dark PNG](figures/fig1_lineage_pareto_dark.png) · [Vector PDF](figures/fig1_lineage_pareto_light.pdf).*

---

## 3. How Θ-Net Works Under the Hood (Step-by-Step Mathematical Walkthrough)

Every formula below corresponds directly to an executable module in [`src/theta/`](src/theta/), [`native/`](native/), and [`core/src/omega/`](core/src/omega/). Complete operator definitions, domains, and finite-precision error bounds appear in [`MATHEMATICS_THETA_V2.md`](MATHEMATICS_THETA_V2.md) (and [`MATHEMATICS_THETA.md`](MATHEMATICS_THETA.md) for `v1.0`).

### 3.1 Sparse Pair Sheaf & Regularized Restricted Triangle Contractions ([`src/theta/sheaf.py`](src/theta/sheaf.py), [`core/src/omega/linalg.py`](core/src/omega/linalg.py))

Instead of allocating an $N \times N \times 64$ pair array, Θ-Net represents pairwise state by graph order:

- **Small graphs ($N \le 80$):** Uses an exact dense pair quotient so small molecules (`R2`, $N = 16..24$) and short chains incur zero sparse-indexing overhead.
- **Medium graphs ($80 < N \le 512$):** Assigns each site a fixed budget of `32`–`36` directed pair slots (`8` global Schur anchor columns, `8` symmetric transpose anchor rows, and `16`–`20` symmetric local and residual neighbor slots).
- **Large graphs ($N > 512$ in `v2.0`):** Folds both anchor directions into separate 32-channel halves of `16` physical slots (`8` global Schur pivots, `4` block-local leaf Schur pivots per `64`-site leaf, and `4` symmetric bounded-degree residual edges; packed as `(N, 8, 64)` in `src/theta/streaming.py`).

To propagate triangle consistency across $(i, k, j)$ in $\Theta(N)$ time, restricted triangle products contract active neighbor slots and low-rank pivot factors through a regularized $p \times p$ anchor block $W$. Because $W$ can become nearly singular during training, naive `float32` Cholesky or LU inversion amplifies rounding noise. Θ-Net solves the damped least-squares system

$$\min_{Z} \left\| \begin{pmatrix} W \\ \sqrt{\lambda}\, I_p \end{pmatrix} Z - \begin{pmatrix} I_p \\ 0 \end{pmatrix} \right\|_F^2, \qquad \lambda = \lambda_0 \left(\frac{\|W\|_F^2}{p} + \varepsilon_0\right),$$

using explicit **Householder reflectors** followed by symmetrization $\tfrac{1}{2}(Z + Z^\top)$, and in `v2.0` (`src/theta/multigrid.py`) applies a gated higher-degree residual polynomial refinement only when the cross residual norm lies inside `[0, 0.25]` so numerically complete crosses achieve near-exact interpolation without destabilizing ill-conditioned blocks.

### 3.2 Exact 30-Bit Dyadic Common-Grid Reductions & Symplectic $\mathbb{Z}/2^{64}\mathbb{Z}$ Shears ([`src/theta/trunk.py`](src/theta/trunk.py), [`src/theta/streaming.py`](src/theta/streaming.py), [`core/src/omega/dyadic.py`](core/src/omega/dyadic.py))

Floating-point addition $(a + b) + c \neq a + (b + c)$ depends on GPU thread scheduling. Across deep pair stages, thread-order differences ordinarily cascade into `10^-2`–`10^-1` gradient drift between Apple Metal and CPU execution. Θ-Net eliminates order dependence through two mechanisms:

1. **Order-independent 30-bit dyadic integer common-grid readout ([`core/src/omega/grid_word.py`](core/src/omega/grid_word.py)):** For any live block of finite `binary32` values, compute the shared block exponent $e = 1 + \lfloor \log_2 \max |x| \rfloor$ and grid quantum $\Delta = 2^{e - 30}$ (with $e = 0$ for an all-zero block). Truncate each entry to a signed integer $a = \operatorname{trunc}(x / \Delta)$ satisfying $|a| < 2^{30}$. For up to $m < 2^{33}$ terms, the 64-bit integer sum $\sum a$ never overflows $2^{63}$ and is **strictly associative and independent of summation order**. Rounding the integer mean to nearest-even and scaling by $\Delta$ preserves all **`16,777,214` signed nonzero `binary32` subnormal bit patterns** across all `23` mantissa bands with **`0` bit errors** on Metal GPU, MLX CPU, and PyTorch CPU.
2. **Conditional symplectic shears over $\mathbb{Z}/2^{64}\mathbb{Z}$ ([`src/theta/flow.py`](src/theta/flow.py), [`src/theta/metal_shear.py`](src/theta/metal_shear.py)):** With stage drive $d$ fixed, each shear layer splits `64` channels into $(q, p) \in \mathbb{R}^{32} \times \mathbb{R}^{32}$ quantized onto `64`-bit signed words and applies:

   $$F(q) = 0.45 \tanh(q/2 + d a + b), \qquad G(p) = -\gamma \tanh(p W + c) W^\top, \qquad \gamma = \frac{1}{\max(16, \|W\|_\infty)}.$$

   In real coordinates with $d$ fixed, each triangular differential $T$ satisfies $T^\top J T = J$ for $J = \bigl(\begin{smallmatrix}0 & I \\ -I & 0\end{smallmatrix}\bigr)$ (exact conditional symplecticity), while on the integer lattice $(q, p)$ the reverse pass subtracts the identical quantized increments in reverse order to recover the initial words with **`0` changed bits** without storing intermediate shear activations.

### 3.3 Dual Krein–Schoenberg Spectral Seed & Tethered Elastic Flow for `Benchmark A` ([`src/theta/spectral.py`](src/theta/spectral.py), [`src/theta/contour_a.py`](src/theta/contour_a.py))

On `Benchmark A`, an ensemble correlation matrix encodes noisy pairwise affinities across rigid helical segments connected by nested chords. Starting relaxation solely from a local covariance scaffold (`X_initial`) traps longer structures in compressed local minima. Θ-Net resolves global placement before local spring relaxation:

1. **Double-centered Krein–Schoenberg operator:** Given predicted pairwise distances $D_0$ and centering projector $J = I - \tfrac{1}{N}\mathbf{1}\mathbf{1}^\top$, form the Schoenberg operator $B = -\tfrac{1}{2} J D_0^{\circ 2} J$. For $N \le 512$, $B$ acts directly. For $N > 512$ (up to $N = 262,144$), Θ-Net never materializes $D_0^{\circ 2}$: using `8` anchor columns $C \in \mathbb{R}^{N \times 8}$, regularized inverse $W_\lambda^\dagger$, factor $H = C W_\lambda^\dagger$, and sparse residuals $E_{ij} = D_{0,ij}^2 - (H C^\top)_{ij}$, the operator acts on any 3-column frame $v \in \mathbb{R}^{N \times 3}$ in **$\Theta(N)$ time and memory**:

   $$B_{\mathrm{rep}} v = -\tfrac{1}{2} J \bigl( H (C^\top J v) + E J v \bigr).$$

2. **Two shifted Householder-QR subspace steps & five scaled polar alignment steps:** Starting from $Q_0 = J X_{\mathrm{initial}}$, two thin Householder-QR iterations on $(B + \rho I) Q_k$ followed by Newton–Schulz orthonormal polishing $Q \leftarrow Q + \tfrac{1}{2} Q(I - Q^\top Q)$ extract the dominant positive 3D frame $X_{\mathrm{spec}}$. Five Frobenius-balanced inverse-transpose polar steps (Higham, 1986):

   $$M_{k+1} = \frac{1}{2}\left(g_k M_k + \frac{1}{g_k} M_k^{-\top}\right), \qquad g_k = \left(\frac{\|M_k^{-\top}\|_F}{\|M_k\|_F}\right)^{1/2},$$

   align $X_{\mathrm{spec}}$ properly ($\det R = +1$) to $Q_0$, followed by tridiagonal-Woodbury screened displacement sweeps and local spring refinement.

### 3.4 Four-Frame Shrunk Covariance Majorization for `10D Falsifier D` ([`src/theta/priors.py`](src/theta/priors.py), [`src/theta/model.py`](src/theta/model.py))

`Falsifier D` tests genuine metric projection from $\mathbb{R}^{10}$ (target squared-distance matrix $Y$ of rank `12`) onto $\mathbb{R}^3$ (rank at most `5`). By the Eckart–Young–Mirsky theorem, every 3D coordinate predictor must obey the strict per-target relative squared-distance floor

$$\frac{\|Y - F\|_F}{\|Y\|_F} \ge \frac{\left(\sum_{j > 5} \sigma_j(Y)^2\right)^{1/2}}{\|Y\|_F} \approx 0.17859.$$

Θ-Net extracts the top `10` covariance eigenpairs of the observed mode field, applies finite-sample eigenvalue shrinkage ($`12` registered spectral controls in `v2.0` fitted strictly on `D` training data), runs `12` Guttman stress majorization updates with closed-form scale dilation $a = \langle D, Y \rangle_F / \|D\|_F^2$ across `4` candidate frames, and selects the frame of lowest observed stress residual (`0.23037` test error in `v2.0`, `#1` of `12`, `0` floor violations).

### 3.5 Two-Scale Decorated Teichmüller–Thurston Chain Geometry (`R1` and `R1-Scratch`)

For four-symbol linear chains (`A`, `C`, `G`, `U`, zero alignment input), Θ-Net models folding across **rigid Euclidean duplex cylinders** ($K = 0$) joined at **negatively curved hyperbolic junction faces** ($K < 0$):

1. **Compiled C++ cooperative stack partition & fatgraph cohomology ([`src/theta/partition.cpp`](src/theta/partition.cpp), [`native/corridor.cpp`](native/corridor.cpp), [`src/theta/ribbon.py`](src/theta/ribbon.py)):** Computes cooperative base-stacking partition functions, marginal open probabilities $a_i$, and a planar secondary-structure skeleton $\mathcal{S}_0$, turning $\mathcal{S}_0$ into a ribbon fatgraph with open boundary loop faces and a unimodular dual-cut cohomology basis ($B R^\top = I_m$). For long words ($N > 300$ up to $N = 32,768$), `v2.0`'s `native/corridor.cpp` seeds complementary antiparallel $k$-mer corridors (`5.59 ms` median on a `10,000`-symbol word) so long-range end-to-end boundary stems are captured without quadratic tables.
2. **Flush $\mathrm{SE}(3)$ coaxial cylinder welds ([`src/theta/holonomy.py`](src/theta/holonomy.py)):** Parameterizes duplex stems by screw generator $T = (R_z(\omega), p e_z) \in \mathrm{SE}(3)$ with covalent step $s = \sqrt{4 r^2 \sin^2(\omega/2) + p^2} \approx 5.90\text{ Å}$, joining directly bridged stems (`gap = 1`) along an acyclic spanning forest so opposite junction strands close to $\approx 5.90\text{ Å} < 8.0\text{ Å}$ (`18 / 111` calls = **`16.22%` precision, `59.77×` uniform enrichment** in `v2.0`).
3. **Soft hyperbolic face laminations & double-sided capped Sinkhorn transport ([`src/theta/teichmuller.py`](src/theta/teichmuller.py), [`src/theta/capacity.py`](src/theta/capacity.py)):** Selects non-crossing intra-face chords of Penner–Thurston horocycle length $\ell_{ab} = \log((b - a)^2 / (h_a h_b))$ and transports unpaired site valence $u_i \in [0, 1/2]$ via 4-step factored Sinkhorn followed by symmetric double-sided capping $S' = T S T$ (certified $\le 0.5$ by $10^{30}$-scale integer interval arithmetic).
4. **Chiral $5'$ half-pitch major-groove shift & rank-64 ensemble ([`src/theta/ensemble.py`](src/theta/ensemble.py)):** Holds antiparallel Watson–Crick rung centers at `15.15 Å` while projecting `< 8.0 Å` tertiary contact log-odds across the $5'$-shifted major-groove lattice $\mathcal{G} = \{-1, -2\} \times \{-4, -5, -6\}$ and a full-rank `64`-mode thermodynamic ensemble.

![Archival v1.0 Teichmüller Contact Funnel and Screw Geometry](figures/fig2_teichmuller_contacts_light.png)
*Archival v1.0 Plate 2 — Chiral $5'$ half-pitch major-groove offset, coaxial weld holonomy, and `v1.0` contact funnel prior to `v2.0` dipole recruitment. Formats: [Light PNG](figures/fig2_teichmuller_contacts_light.png) · [Dark PNG](figures/fig2_teichmuller_contacts_dark.png) · [Vector PDF](figures/fig2_teichmuller_contacts_light.pdf).*

### 3.6 What `Θ-Net v2.0` Adds: Two-Level Orthogonal Schur Multigrid & Second Leaf Direction ([`src/theta/multigrid.py`](src/theta/multigrid.py))

A flat rank-8 global cross ($P = 8$) loses local off-diagonal rank as $N$ grows into the tens of thousands. For $N > 512$, `Θ-Net v2.0` partitions sites into contiguous leaves of $B = 64$ sites and decomposes every active channel into **three mutually Frobenius-orthogonal scales**:

$$A_{\mathrm{rep}} = \alpha G + L_\perp + R, \qquad \langle G, L_\perp \rangle_F = 0, \qquad \langle R, G \rangle_{\mathrm{obs}} = \langle R, L_\perp \rangle_{\mathrm{obs}} = 0,$$

where:
- $G = U V^\top$ is the rank-8 **global Schur cross** across all $N$ sites,
- $L_\perp = \bigoplus_b X_b Y_b^\top$ is a block-diagonal direct sum of rank-4 **leaf Schur crosses** on each `64`-site leaf (after subtracting $G$ and projecting free leaf rows onto the exact Frobenius kernel of $X \mapsto \langle G_b, X Y_b^\top \rangle_F$), paired with intra-leaf singular-value equalization (`equalize`), and
- $R$ is a symmetric bounded-degree (`k = 4`, at most one foreign-leaf edge per row) **sparse residual** that interpolates every live observed edge exactly.

When global amplitude $\alpha$ deviates slightly from `1` on large graphs, `preserve()` solves the exact quadratic orthogonality equation $A t^2 - B t - H = 0$ along a second projected leaf direction $Q_b = \Pi_b((R^\top g)_{bb} Y_b)$ to restore unit global amplitude ($\alpha = 1$) while preserving exact active-edge interpolation and pairwise orthogonality of all three scales. At $N = 2,048$, integer-enclosed Frobenius benchmarks verify **`9.425×` to `10.543×` lower product error** than equal-width flat $P = 8$ approximations; at $N = 32,768$, exact determinant witnesses modulo `65,521` certify global-plus-leaf rank **`>= 2,040`** and full triangle-product rank **`>= 2,032`**.

### 3.7 What `Θ-Net v2.0` Adds: Fused SIMD-Group Shear Inversion & Bounded Row Streaming ([`src/theta/streaming.py`](src/theta/streaming.py), [`src/theta/metal_shear.py`](src/theta/metal_shear.py), [`src/theta/metal_v2.py`](src/theta/metal_v2.py))

To eliminate `v1.0`'s `8.231 GB` checkpointing spike at $N = 32,768$:

1. **Hardware `simdgroup_float8x8` integer shear kernel (`metal_shear.py`):** Evaluates two successive `64`-bit integer shears per kernel launch across eight 64-channel slot vectors per 32-lane Apple Metal SIMD group using `metal::precise::tanh`, storing **only the terminal `64`-bit words** and reconstructing exact intermediate states during reverse differentiation (`0` word errors across all tests; max reverse shear gradient discrepancy `7.38 × 10^-7`).
2. **External `RowTape` & compensated tile summation (`streaming.py`):** Splits node embeddings, pair initialization, leaf-shared 39-bank modulation (`leaf_bank`, pooling the 64-row leaf mean while preserving `0.25 ×` centered per-row detail), canonical 16-slot attention, shear transport, and metric/shape heads into contiguous row intervals (`64`, `2,048`, or `4,096` rows, always aligned to `64`-site leaf boundaries) with Kahan-compensated FP32 gradient accumulation across tiles. Across **`567` partial-leaf comparisons** (`all 63` final-leaf sizes `N = 4,097..4,159` $\times$ `3` tile widths $\times$ `3` backends) and full-width checks up to **`N = 131,072`**, tiling changes **`0` forward or loss bits** and keeps relative parameter-gradient differences below **`5.83 × 10^-7`**.

### 3.8 What `Θ-Net v2.0` Adds: Posterior Rank-One Contact Dipoles, $3 \times 3$ Cofactor Schur Solves & Spatial Exclusion Cells ([`src/theta/plaquette_v2.py`](src/theta/plaquette_v2.py), [`src/theta/sparse_origami.py`](src/theta/sparse_origami.py), [`native/cells.cpp`](native/cells.cpp), [`native/prep.cpp`](native/prep.cpp))

1. **Rank-one patch expectation & exact $3 \times 3$ cofactor adjugate (`plaquette_v2.py`):** Instead of pulling all `9` edges of three $3 \times 3$ Ising plaques independently through a stiff $27 \times 27$ system (which caused Sheet 0 to win in `v1.0`), `v2.0` forms a normalized Boltzmann posterior $w_{uv}^{(k)} \propto \exp(\beta h_{uv})$ within each recruited $3 \times 3$ patch $k \in \{1, 2, 3\}$, collapses each patch into **one expected rank-one dipole column** $c_k = \sum_v w_{\cdot v}^{(k)} - \sum_u w_{u \cdot}^{(k)}$ and expected target length $\bar{\ell}_k = \sum_{u,v} w_{uv}^{(k)} d_{1,uv}$, softens non-bonded background springs in a $\pm 3$-site flanking corridor (`relief`), and inverts the $3 \times 3$ Schur matrix $H = \tfrac{1}{2}(G + G^\top) + \eta I_3$ in closed form via three 3D cross-product cofactors $(b \times c, c \times a, a \times b) / \det H$.
2. **Linear-memory spatial exclusion cells & native NEON preparation (`native/cells.cpp`, `native/prep.cpp`, `sparse_origami.py`):** Multi-threaded C++20 / ARM NEON preparation (`dispatch_apply_f`) reduces $N = 32,768$ graph preparation `44.1×` (`485.64 ms` $\to$ **`11.00 ms`**), while 3D spatial voxel cells (`native/cells.cpp`) replace dense `(4, N, N, 3)` sheet distance matrices so `30,000`- and `32,768`-site four-sheet chains fold end to end in **`1,059.3 ms` (`0.924 GB`)** and **`1,151.8 ms` (`0.885 GB`)**, corroborated against an independent post-clock 3D spatial tree (`3.59999 Å` / `3.60001 Å` radius brackets).

![Four-Sheet 32,768-Site Ribbon Geometry and Two-Level Multigrid](figures/fig2_large_ribbon_multigrid_light.png)
*Θ-Net v2.0 Plate 2 — End-to-end 4-sheet ribbon runtime and active memory up to $N = 32,768$, integer-certified two-level vs. flat $P = 8$ Frobenius product errors at $N = 2,048$, and schematic of the 3-scale orthogonal Schur decomposition and posterior dipole Schur constraint. Formats: [Light PNG (300 DPI)](figures/fig2_large_ribbon_multigrid_light.png) · [Dark PNG (300 DPI)](figures/fig2_large_ribbon_multigrid_dark.png) · [Vector PDF](figures/fig2_large_ribbon_multigrid_light.pdf).*

---

## 4. Complete Measured Results Across All 12 Versions

All `34` locked `v2.0` evaluation jobs (`15` timed training runs across `5` tasks $\times$ `3` seeds + `11` graph scaling orders from $N = 256$ to $262,144$ + `8` four-sheet ribbon orders from $N = 512$ to $32,768$) ran sequentially in isolated single-device processes on an **Apple M4 Pro** (`FP32`, `$0.00` external cloud spend; `6.458 GB` maximum combined resident + active + cached memory across the entire locked schedule) after freezing the `623`-entry pre-run code lock (`3b417a0d233b3e731fe6d37b7fa102584d2902758d9c634432b3cf28fb0ad310`).

### 4.1 Twelve-Architecture Joint Accuracy (`Benchmark A` and `10D Falsifier D`)

Wall-clock training budgets per seed are `600 s` on `Benchmark A` (`190` train / `48` val / `72` test graphs, $N = 64..256$; `43,042`–`46,873` updates per seed at `12.29`–`13.41 ms` median step time in `v2.0`) and `300 s` on `Falsifier D` (`128` train / `24` val / `32` test graphs, $N = 64..128$, target squared-distance rank `12`; `36,636`–`37,972` updates per seed at `6.59`–`7.32 ms` median step time in `v2.0`).

| Architecture | `A` Seeds | `A` 3D RMSD (Å) ↓ | `A` Rank | `A` Agreement ↑ | `A` Overlap ↓ | `D` Seeds | `D` Rel. Distance Error ↓ | `D` Rank | `D` Rel. Squared Error ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Θ-Net (`v2.0`)** | 3 | **`4.21244 ± 0.00414`** | **`1`** | **`0.49156 ± 0.00095`** | `0.00258` | 3 | **`0.23037 ± 0.00001`** | **`1`** | `0.38757 ± 0.00004` |
| **Θ-Net (`v1.0`)** | 3 | `4.26610 ± 0.01197` | `2` | `0.48322 ± 0.00281` | `0.00509` | 3 | `0.23202 ± 0.00018` | `2` | `0.38915 ± 0.00035` |
| `Ω-Net` | 3 | `4.41987 ± 0.03220` | `3` | `0.48099 ± 0.00256` | `0.15316` | 3 | `0.25549 ± 0.00080` | `6` | `0.40901 ± 0.00165` |
| `Σ-Net` | 3 | `4.42072 ± 0.02503` | `4` | `0.48564 ± 0.00412` | `0.00207` | 3 | `0.23211 ± 0.00019` | `3` | `0.38911 ± 0.00083` |
| `Pairmixer` | 3 | `4.44163 ± 0.12399` | `5` | `0.44172 ± 0.00443` | `2.07594` | 3 | `0.40734 ± 0.00562` | `12` | `0.58455 ± 0.00613` |
| `KBC-Net` | 3 | `4.50965 ± 0.06002` | `6` | **`0.49507 ± 0.00068`** | **`0.00006`** | 3 | `0.24028 ± 0.00034` | `5` | **`0.38241 ± 0.00059`** |
| `Dense` | 3 | `4.66460 ± 0.23350` | `7` | `0.43857 ± 0.00202` | `2.30670` | 3 | `0.39806 ± 0.02595` | `10` | `0.57012 ± 0.03717` |
| `Ω²-Net` | 3 | `4.69932 ± 0.02211` | `8` | `0.42753 ± 0.00261` | `0.00878` | 3 | `0.36617 ± 0.01204` | `7` | `0.58138 ± 0.01678` |
| `Ξ-Net` | 3 | `4.84520 ± 0.13264` | `9` | `0.42418 ± 0.00529` | `0.01002` | 3 | `0.23365 ± 0.00010` | `4` | `0.38895 ± 0.00018` |
| `BMH-Net` | 3 | `6.39980 ± 0.10852` | `10` | `0.37360 ± 0.02402` | `0.42102` | 1 | `0.39353` *(1 run)* | `9` | `0.62896` *(1 run)* |
| `GMT-v1` | 3 | `6.78075 ± 0.74867` | `11` | `0.36733 ± 0.05477` | `0.26665` | 1 | `0.40136` *(1 run)* | `11` | `0.67076` *(1 run)* |
| `EGNN` | 3 | `7.51217 ± 1.41880` | `12` | `0.31748 ± 0.05771` | `0.42565` | 3 | `0.39208 ± 0.00544` | `8` | `0.63741 ± 0.01675` |

- **Paired 5,000-draw cluster-bootstrap improvement of `Θ-Net v2.0` over `Θ-Net v1.0`:** On `Benchmark A`, the paired difference `v2.0 − v1.0` is **`[-0.10189, -0.00719] Å`** on RMSD and **`[+0.00452, +0.01232]`** on agreement (both strictly excluding zero). On `Falsifier D`, `v2.0 − v1.0` is **`[-0.00224, -0.00110]`** on relative distance error, with **`0` rank-5 Eckart–Young floor violations** across all seeds (`mean floor 0.17859`, smallest positive margin `+0.17391`).

### 4.2 Symmetric Public 3D Geometry Across 6 Methods (`R1`, `R1-Scratch`, and `R2`)

All six methods below ran under an identical `60 s` wall-clock training budget per seed (`3` seeds each) on Apple M4 Pro. Every reported RMSD on public benchmarks uses **proper $\mathrm{SO}(3)$ rotation** ($\det R = +1$, Kabsch alignment without mirror reflection).

| Benchmark (`Test Set`) | Method | Proper $\mathrm{SO}(3)$ RMSD (Å) ↓ | Rank | Distance Agreement ↑ | Pair MAE (Å) ↓ | Bond Length MAE (Å) ↓ | Steric Overlap ↓ | Mirror Reflections ↓ |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| **`R1`** (`34` entries, `9` distinct chains, $N = 45..52$) | `Dense` | `17.7949 ± 0.4509` | `6` | `0.2001 ± 0.0062` | `9.2455` | `2.31068` | `0.28%` | `75.49%` |
| | `Pairmixer` | `16.7200 ± 0.5708` | `5` | `0.2048 ± 0.0237` | `9.1569` | `2.35034` | `0.41%` | `35.29%` |
| | `Ω-Net` | `15.6779 ± 0.0244` | `3` | `0.3502 ± 0.0023` | `7.8651` | `1.31532` | `0.10%` | `51.96%` |
| | `Σ-Net` | `15.4395 ± 0.0492` | `2` | `0.4791 ± 0.0012` | **`6.6822`** | `0.52384` | **`0.04%`** | **`15.69%`** |
| | `Θ-Net v1.0` | `16.0297 ± 0.5138` | `4` | `0.4608 ± 0.0058` | `7.0366` | `0.47986` | `0.06%` | `45.10%` |
| | **Θ-Net `v2.0`** | **`15.0746 ± 0.4672`** | **`1`** | **`0.5655 ± 0.0042`** | `7.8364` | **`0.44648`** | `0.14%` | `27.45%` |
| **`R1-Scratch`** (`23` entries, `21` distinct chains, $N = 42..267$) | `Dense` | `22.6067 ± 0.3029` | `6` | `0.1990 ± 0.0046` | `13.5817` | `2.28831` | `0.23%` | `47.83%` |
| | `Pairmixer` | `22.5234 ± 0.0992` | `5` | `0.2059 ± 0.0039` | `13.4224` | `2.20782` | `0.22%` | `40.58%` |
| | `Ω-Net` | `21.2870 ± 0.1531` | `3` | `0.2846 ± 0.0085` | `12.7400` | `1.93371` | `0.30%` | `44.93%` |
| | `Σ-Net` | `21.4469 ± 0.0265` | `4` | `0.3966 ± 0.0003` | **`10.3496`** | `0.53421` | `0.05%` | `73.91%` |
| | **Θ-Net `v1.0`** | **`19.9682 ± 0.0566`** | **`1`** | `0.4039 ± 0.0025` | `10.4564` | `0.52189` | **`0.04%`** | **`26.09%`** |
| | **Θ-Net `v2.0`** | `20.7897 ± 0.2632` | `2` | **`0.4738 ± 0.0002`** | `12.4879` | **`0.48273`** | `0.13%` | `31.88%` |
| **`R2`** (`500` held-out `QM9` molecules, $N = 16..24$, zero shared scaffolds) | `Dense` | `1.1840 ± 0.0040` | `6` | `0.9160 ± 0.0010` | `0.3796` | `0.27846` | `3.92%` | `52.27%` |
| | `Pairmixer` | `1.1831 ± 0.0299` | `4` | `0.9170 ± 0.0023` | `0.3766` | `0.27641` | `3.88%` | `51.73%` |
| | `Ω-Net` | `1.1833 ± 0.0092` | `5` | `0.9217 ± 0.0012` | `0.3712` | `0.15445` | `0.01%` | `33.73%` |
| | `Σ-Net` | `1.1783 ± 0.0042` | `2` | `0.9290 ± 0.00003` | **`0.3057`** | `0.01460` | `0.01%` | `30.67%` |
| | `Θ-Net v1.0` | `1.1793 ± 0.0049` | `3` | `0.9289 ± 0.00010` | `0.3058` | `0.01462` | `0.01%` | `30.80%` |
| | **Θ-Net `v2.0`** | **`1.1540 ± 0.0014`** | **`1`** | **`0.9292 ± 0.00041`** | `0.3119` | **`0.01178`** | **`0.00%`** | **`29.73%`** |

- On **`R2` (`500` held-out `QM9` molecules)**, `Θ-Net v2.0` (`~10,500` updates/seed in `60 s` at `5.58 ms` median step time) improves proper RMSD over `v1.0` with a 95% paired bootstrap difference of **`[-0.03453, -0.01639] Å`** and bond MAE difference **`[-0.00305, -0.00263] Å`**, achieving **`0.00000` steric overlaps** across all `1,500` test predictions (`500 × 3` seeds).
- On **`R1`**, paired distance agreement rises by **`[+0.08699, +0.11671]`** over `v1.0` (`0.4608` $\to$ `0.5655`, `2.83×` `Dense`), and on **`R1-Scratch`**, paired distance agreement rises by **`[+0.05872, +0.08198]`** (`0.4039` $\to$ `0.4738`).

![Archival v1.0 Public 3D Geometry Across R1, R1-Scratch, and R2](figures/fig3_public_geometry_light.png)
*Archival v1.0 Plate 3 — Baseline 5-method public 3D benchmark panels prior to `Θ-Net v2.0`. Formats: [Light PNG](figures/fig3_public_geometry_light.png) · [Dark PNG](figures/fig3_public_geometry_dark.png) · [Vector PDF](figures/fig3_public_geometry_light.pdf).*

### 4.3 Five-Stage Long-Range Contact Audit (`< 8.0 Å`, $|i - j| \ge 12$, `v1.0` vs. `v2.0`)

Primary contact statistics group by distinct sequence digest (`9` distinct test sequences in `R1`; `21` distinct test sequences in `R1-Scratch`), pooling counts across `3` seeds against an exact finite-population hypergeometric uniform control matched to each prediction's call count $q$:

| Dataset & Method / Funnel Stage | Calls $q$ | True Pairs $P$ | True Hits $H$ | Uniform Expected $\mathbb{E}[H]$ | Enrichment $H / \mathbb{E}[H]$ | Precision | Recall | Micro-F1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **`R1-Scratch` (`21` distinct inputs) — Final 3D Calls** | | | | | | | | |
| `Dense` | `19,813` | `1,347` | `33` | `46.10` | `0.72×` | `0.17%` | `2.45%` | `0.00312` |
| `Pairmixer` | `17,487` | `1,347` | `37` | `41.31` | `0.90×` | `0.21%` | `2.75%` | `0.00393` |
| `Ω-Net` | `23,976` | `1,347` | `65` | `57.31` | `1.13×` | `0.27%` | `4.83%` | `0.00513` |
| `Σ-Net` | `3,949` | `1,347` | `5` | `9.31` | `0.54×` | `0.13%` | `0.37%` | `0.00189` |
| **Θ-Net (`v1.0`)** | **`3,628`** | `1,347` | `30` | `8.40` | **`3.57×`** | **`0.83%`** | `2.23%` | **`0.01206`** |
| **Θ-Net (`v2.0`)** | `13,667` | `1,347` | **`67`** | `33.43` | **`2.00×`** | `0.49%` | **`4.97%`** | `0.00893` |
| **`R1-Scratch` — `Θ-Net v2.0` Five-Stage Funnel** | | | | | | | | |
| *Stage 1: Geometric support* | `548,682` | `1,347` | `1,329` | `1,320.89` | `1.01×` | `0.24%` | `98.66%` | `0.00483` |
| *Stage 2: Live sheaf support* | `543,222` | `1,347` | `1,272` | `1,289.64` | `0.99×` | `0.23%` | `94.43%` | `0.00467` |
| *Stage 3: Recruited posterior patches (`v1.0` had `0`)* | **`1,598`** | `1,347` | **`36`** | **`4.79`** | **`7.51×`** | **`2.25%`** | **`2.67%`** | **`0.02445`** |
| *Imposed on selected sheet (`v1.0` had `0`)* | **`1,403`** | `1,347` | **`36`** | **`4.24`** | **`8.49×`** | **`2.57%`** | **`2.67%`** | **`0.02618`** |
| *Stage 4: Imposed dipoles closed `< 8.0 Å` (`v1.0` had `0`)* | **`459`** | `1,347` | **`4`** | **`1.13`** | **`3.55×`** | **`0.87%`** | `0.30%` | `0.00443` |
| *Flush $\mathrm{SE}(3)$ coaxial welds `< 8.0 Å` (`v1.0`: `15/102`)* | **`111`** | `1,347` | **`18`** | **`0.30`** | **`59.77×`** | **`16.22%`** | `1.34%` | **`0.02469`** |
| **`R1` (`9` short inputs, $N = 45..52$) — `Θ-Net v2.0` Funnel** | | | | | | | | |
| *Stage 1 / Stage 2: Geometric & live support* | `17,520` | `42` | **`42`** | `38.61` | `1.09×` | `0.24%` | **`100.00%`** | `0.00478` |
| *Stage 3: Recruited patches* | `640` | `42` | `1` *(2 entry)* | `1.23` | `0.81×` | `0.16%` | `2.38%` | `0.00293` |
| *Stage 4 / Stage 5: Final calls `< 8.0 Å`* | `634` | `42` | **`0`** | `1.46` | `0.00×` | `0.00%` | `0.00%` | `0.00000` |

On `R1-Scratch`, every individual `Θ-Net v2.0` seed achieves significant hypergeometric upper-tail enrichment (`p = 1.56 × 10^-3`, `3.45 × 10^-3`, and `9.65 × 10^-4` for Seeds `0, 1, 2`), increasing grouped `< 8.0 Å` hits by **`[+14.0, +64.0]`** over `v1.0` (`67` vs. `30` hits, surpassing `Ω-Net`'s `65` hits at nearly half the call volume) and validating both **recruited dipole closure (`36` recruited / `4` closed `< 8.0 Å`)** and **coaxial weld holonomy (`18` closed at `16.22%` precision; removing coaxial holonomy drops `v2.0` hits from `67` to `44`, paired difference `[+2.0, +48.0]`)**.

### 4.4 Scaling to $N = 262,144$ Graph Sites, $N = 32,768$ Four-Sheet Chains & Cross-Backend Precision

#### Graph Scaling (`N = 256` to `262,144` on Apple M4 Pro, `FP32`)

| Order $N$ | `v2.0` Slots | `v2.0` Prep (ms) | `v2.0` Forward (ms) | `v1.0` Forward (ms) | `Dense` Forward (ms) | `v2.0` Fwd Peak (GB) | `v2.0` Full Step (ms) | `v1.0` Full Step (ms) | `v2.0` Step Peak (GB) | `v1.0` Step Peak (GB) |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `256` | `36` | `10.048` | **`9.818`** | `10.331` | `236.181` | `0.138` | **`20.773`** | `30.009` | `0.231` | `0.199` |
| `512` | `36` | `29.542` | `18.729` | `17.082` | `1,272.534` | `0.287` | **`46.172`** | `53.861` | `0.689` | `0.527` |
| `1,024` | `16` | **`0.620`** | **`13.917`** | `23.463` | `8,400.578` | **`0.071`** | **`37.958`** | `90.508` | **`0.158`** | `0.555` |
| `2,048` | `16` | **`0.885`** | **`16.152`** | `38.947` | **`97,587.308`** | **`0.133`** | **`50.771`** | `159.557` | **`0.311`** | `1.103` |
| `4,096` | `16` | **`1.728`** | **`20.731`** | `74.232` | *ceiling* | **`0.256`** | **`70.529`** | `295.345` | **`0.622`** | `1.694` |
| `8,192` | `16` | **`2.923`** | **`40.953`** | `139.265` | *ceiling* | **`0.319`** | **`172.576`** | `566.622` | **`0.466`** | `2.602` |
| `16,384` | `16` | **`5.538`** | **`73.046`** | `295.981` | *ceiling* | **`0.491`** | **`294.307`** | `1,182.957` | **`0.649`** | `4.278` |
| `32,768` | `16` | **`11.003`** | **`134.165`** | `641.896` | *ceiling* | **`0.878`** | **`544.309`** | `2,404.331` | **`1.286`** | `8.231` |
| `65,536` | `16` | **`22.005`** | **`270.811`** | *not run* | *ceiling* | **`1.646`** | **`1,053.029`** | *not run* | **`2.432`** | *not run* |
| `131,072` | `16` | **`52.829`** | **`528.087`** | *not run* | *ceiling* | **`2.497`** | **`2,144.434`** | *not run* | **`4.162`** | *not run* |
| `262,144` | `16` | **`123.737`** | **`1,044.246`** | *not run* | *ceiling* | **`3.874`** | — | *not run* | — | *not run* |

#### Historical Comparison at $N = 32,768$ Across All Linear Models

| Architecture | `32k` Prep (ms) | `32k` Forward (ms) | `32k` Full Step (ms) | `32k` Step Memory (GB) | Forward Exponent $\alpha$ | Step Exponent $\alpha$ | Step Memory Exponent $\alpha$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Θ-Net (`v2.0`)** | **`11.003`** | **`134.165`** | **`544.309`** | **`1.286`** | **`0.8870`** | **`0.9164`** | **`0.5936`** |
| `EGNN` | `983.363` | `452.256` | — | — | `0.9741` | `1.0380` | `0.7236` |
| **Θ-Net (`v1.0`)** | `485.637` | `641.896` | `2,404.331` | `8.231` | `1.0081` | `0.9829` | `0.7135` |
| `Σ-Net` | `478.472` | `713.274` | `2,477.766` | `7.395` | `1.0565` | `1.0001` | `0.6770` |
| `Ξ-Net` | `1,125.438` | `964.671` | `3,954.304` | `8.491` | `0.9890` | `1.0896` | `0.7904` |
| `Ω²-Net` | `625.440` | `1,668.320` | — | — | `0.9922` | — | — |
| `BMH-Net` | — | `3,663.107` | — | — | `0.9269` | — | — |
| `Ω-Net` | `309.055` | `5,968.135` | — | — | `1.0098` | — | — |
| `KBC-Net` | `1,732.320` | `12,732.534` | — | — | `1.0109` | — | — |
| `GMT-v1` | — | `19,072.829` | — | — | `1.2498` | — | — |

- At $N = 2,048$ (the largest order `Dense` can execute), `Θ-Net v2.0` runs forward evaluation **`6,041.8×` faster than `Dense`** (`16.152 ms` vs. `97,587.308 ms`) in **`58.9×` less active memory** (`0.1325 GB` vs. `7.807 GB`), and at $N = 32,768$ it even runs **`3.37×` faster than pure local message-passing `EGNN`** (`134.165 ms` vs. `452.256 ms`).
- **Four-sheet chain scaling ($N = 512$ to $32,768$):** Above the $N > 512$ sparse crossover (`43.51 ms`, `0.071 GB` at $N = 1,024$), end-to-end 4-sheet folding completes in **`1,059.28 ms` (`0.924 GB`) at $N = 30,000$** and **`1,151.78 ms` (`0.885 GB`) at $N = 32,768$**, recovering **`18 / 18` planted boundary rungs (`5.900 Å` seam)** on all `24 / 24` additional synthetic test words (`96 / 96` sheets `< 8.0 Å`, `0.0214%` clashes/site at `32,768`).
- **Cross-backend numerical parity (`168` directional checks in `v2.0` across `M4 Pro Metal`, `MLX CPU`, and `PyTorch CPU`):** Across `14` probes (`val64..600`, `challenge64..600`, `D`, `R1`, `Scratch`, `R2`, `ribbon600`, `duplex600`) at both initialized weights and a `160`-update joint multitask checkpoint (`32` updates per task across all `38` parameter tensors), maximum relative output discrepancy is **`4.621 ppm`** (`< 10.0 ppm` gate), maximum parameter-gradient discrepancy is **`2.986 ppm`** (`< 10.0 ppm` gate), repeat mismatches are **`0`**, and independent reconstruction reproduced **`298,563,744` bytes (`4,334` arrays) with `0` changed bytes**.

![168-Direction Cross-Backend Parity and Reversible State Recovery](figures/fig4_parity_determinism_light.png)
*Θ-Net v2.0 Plate 4 — Pure-vector log-error matrix across all 14 probes, 6 GPU/CPU directions, and 2 weight states (`336` tensor-group comparisons), worst fitted gradient error by parameter tensor, and streaming/reversible shear exactness. Formats: [Light PNG (300 DPI)](figures/fig4_parity_determinism_light.png) · [Dark PNG (300 DPI)](figures/fig4_parity_determinism_dark.png) · [Vector PDF](figures/fig4_parity_determinism_light.pdf).*

![Archival v1.0 Scaling to N = 32,768 and Parity](figures/fig4_scaling_parity_light.png)
*Archival v1.0 Plate 4 — Baseline `v1.0` scaling and 144-direction parity prior to `v2.0` row streaming. Formats: [Light PNG](figures/fig4_scaling_parity_light.png) · [Dark PNG](figures/fig4_scaling_parity_dark.png) · [Vector PDF](figures/fig4_scaling_parity_light.pdf).*

---

## 5. Limitations, Negative Results, and Audit Disclosures

A durable scientific record states what failed or required qualification as plainly as what succeeded.

### 5.1 What `Θ-Net v2.0` Resolved From `v1.0` — and the `8` Primary Checks That Still Failed (`40 / 48` Primary, `31 / 31` Qualification, `8 / 8` Design)

`Θ-Net v2.0` resolved `v1.0`'s `Benchmark A` historical `>= 0.485` agreement miss (`0.49156`), `v1.0`'s `#2` ranks on `R2` (`#1` at `1.15403 Å` / `0.01178 Å`), `v1.0`'s `#3` rank on `R1` RMSD (`#1` at `15.075 Å`), `v1.0`'s `0` recruited patch survivors on `R1-Scratch` (`36` recruited, `4` dipole + `18` weld survivors, `67` total hits), and `v1.0`'s `8.231 GB` memory spike (`1.286 GB` at `32,768`). Eight primary accuracy checks and two administrative checks nonetheless failed in [`RESULTS_THETA_V2.md`](RESULTS_THETA_V2.md):

1. **Zero Final `< 8.0 Å` Contact Recovery on Short `R1` Hairpins (`6` primary checks failed):**
   On the `9` short `R1` test sequences ($N = 45..52$), `v2.0` retained `100%` of true contacts in Stage 1–2 (`42 / 42` grouped; `156 / 156` entry), yet Stage 3 recruited only **`1 / 640` grouped hit** (`2 / 2,485` entry) and Stage 4–5 closed **`0 / 634` final `< 8.0 Å` hits** (`1.46` expected uniformly). Inspection of [`src/theta/plaquette.py`](src/theta/plaquette.py) and [`src/theta/plaquette_v2.py`](src/theta/plaquette_v2.py) identifies the exact mechanism: patch recruitment gates candidates by a fixed scalar log-odds threshold `field > tau` calibrated across longer chains, filtering `41` of the `42` live `R1` contacts before Sheets `1..3` run, while short `45–52`-symbol single-stem hairpins lack multi-stem coaxial seams (`0` weld proposals).
2. **Mirror-Reflection Rates on Chains With Fewer Than Three Rigid Stems (`2` primary checks failed):**
   `v2.0` cut `R1` reflections from `45.10%` (`v1.0`) to **`27.45%`** (missing `<= 20.0%`) and recorded **`31.88%`** on `R1-Scratch` (missing `< 30.0%`, vs. `26.09%` in `v1.0`). In [`src/theta/chirality.py`](src/theta/chirality.py), `coarse()` disables far-field centroid tetrahedral votes (`ok = False`) whenever a chain contains fewer than `3` rigid duplex stems (`1` or `2` stems), leaving global handedness reliant on pre-projection scaffold strain.
3. **Duplicate Negative-Test Label in Frozen Verifier & Pre-Lock Development Diagnostics (`2` integrity checks recorded):**
   - In [`scripts/negatives.py`](scripts/negatives.py), all **`188 / 188` deliberate record mutations were rejected**, but lines `179` (`n -> 16,000`) and `304` (`rank.graph.order -> 16,384`) shared the string label `"Wrong graph order"` (`187` distinct strings vs. `188` required at line `317`). Rather than patching a single byte of the frozen `623`-file source lock (`3b417a0d...`), [`verify_evidence.py`](verify_evidence.py) preserves the unmodified lock, verifies the exact traceback and all `188` rejections, and completes the full `3,883`-prediction byte-for-byte replay ([`results/frozen_verifier.json`](results/frozen_verifier.json)).
   - Four early *pre-lock development* diagnostic runs testing un-tiled full-width reference traces reached `10.507`–`10.715 GB` and were halted as designed by the memory watchdog (`protocol/limits.json`); during the entire `34`-job locked schedule, combined resident + active + cached memory peaked at **`6.458 GB`** (`<= 10.5 GB`).
   - A preliminary metadata inspection of the `R1-Scratch` split manifest displayed several held-out sequence identifiers and 4-letter strings before enrollment; no target coordinates were decoded (`0` bits changed under target-coordinate scrambling across `18` swap tests per backend), and `9` of `R1-Scratch`'s `21` distinct test sequences overlap historical `R1` sequences due to archive saturation under the `<= 40%` cross-split sequence-identity rule.

---

## 6. Repository Structure

```text
results/engineering/theta-net/
├── README.md                         # Impersonal ASD-STE100 guide, 12-model tables, math, and audit
├── RESULTS_THETA_V2.md               # Complete Θ-Net v2.0 report and 101-row decision register
├── MATHEMATICS_THETA_V2.md           # v2.0 proofs: conditional symplecticity, 3-scale multigrid, bounds
├── RESULTS_THETA.md                  # Archival Θ-Net v1.0 report and 68-row decision register
├── MATHEMATICS_THETA.md              # Archival Θ-Net v1.0 mathematical specification
├── research.md                       # Development trials, 5-fold calibration ledger, and diagnostics
├── handoff.md                        # Concise engineering handoff, replay commands, and next tests
├── RELEASE.sha256                    # SHA-256 manifest of every file in this published directory
├── verify_published.py               # Standalone clean-checkout verifier (zero external archives needed)
├── verify_evidence.py                # Full M4 Pro replay verifier auditing the frozen negatives.py label
├── verify_release.py                 # Original frozen pre-run release verifier (locked in 3b417a0d...)
├── figures/                          # 24 DeepMind-style plates (12 v2.0 + 12 archival v1.0 PNG/PDFs)
├── src/theta/                        # Θ-Net v2.0 architecture (754,176 neural + 3,952 control scalars)
│   ├── multigrid.py                  # Two-level global + leaf orthogonal Schur decomposition & products
│   ├── streaming.py                  # Terminal-state integer shear reversal & Kahan row-tile streaming
│   ├── metal_v2.py / metal_shear.py  # Fused Apple Metal simdgroup_float8x8 shears & slot contractions
│   ├── metal_small.py / metal.py     # Regularized ridge cross inverses & sparse gather adjoints
│   ├── fast_prep.py / priors.py      # Native C++ ctypes bridge, 4-frame D shrinkage & covalent seeds
│   ├── sparse_origami.py / origami.py# Linear-memory spatial-cell 4-sheet solver & rigid Cayley hinges
│   ├── plaquette_v2.py / plaquette.py# Posterior rank-one contact dipoles, 3x3 cofactor Schur & relief
│   ├── contour.py / contour_a.py     # Screw-center translations & Benchmark A screened elastic flow
│   ├── chirality.py / holonomy.py    # Two-chart proper SO(3) orientation vote & flush SE(3) welds
│   ├── teichmuller.py / capacity.py  # Hyperbolic face chords & double-sided capped Sinkhorn transport
│   ├── ensemble.py / ribbon.py       # Chiral 5' groove offset, rank-64 ensemble & fatgraph cohomology
│   └── trunk.py / sheaf.py / spectral.py / model.py / loss.py / training.py
├── native/                           # Compiled macOS arm64 C++20/NEON shared libraries & sources
│   ├── prep.cpp / prep.dylib         # Parallel NEON pivoted Cholesky, BFS landmarks & banded Woodbury
│   ├── corridor.cpp / corridor.dylib # Long-span complementary k-mer corridor partition (N <= 32,768+)
│   ├── cells.cpp / cells.dylib       # O(N) 3D spatial voxel exclusion lists for non-bonded clashes
│   └── partition.dylib               # Sub-millisecond cooperative base-stacking partition kernel
├── core/src/omega/                   # Shared 30-bit dyadic common-grid & reversible arithmetic core
├── controls/                         # Registered calibration JSON/NPZ controls reconstructed on replay
├── analysis/                         # Programmatic report & pure-vector DeepMind-style figure suite
├── protocol/                         # Preregistered criteria, split digests, lineage & vocabulary scan
├── scripts/                          # Qualification, execution, integer-enclosure & corruption audits
├── tests/ & core/tests/              # 476 unit tests per backend (1,428 total across 3 local backends)
└── results/
    ├── theta_v2_measurements.json    # Complete machine-readable v2.0 aggregate (runs, slopes, funnels)
    ├── theta_measurements.json       # Archival machine-readable v1.0 aggregate
    ├── qualification.json            # Phase 1 168-direction parity, 567 tile checks & integer proofs
    ├── replay.json                   # Byte-for-byte restore receipt (3,883 predictions, 0 changed bytes)
    ├── frozen_verifier.json          # Exact audit receipt of the duplicate label in negatives.py
    ├── theta_v2_code_lock/           # Frozen 623-file pre-run SHA-256 lock (3b417a0d...)
    ├── theta_code_lock/              # Archival 316-file v1.0 pre-run SHA-256 lock (032786fe...)
    ├── development/                  # Pre-lock tile, rank, corridor, and 5-fold calibration records
    ├── phase/                        # Saved cross-backend qualification states and parity digests
    └── locked/                       # Trained v2.0 & v1.0 checkpoints (.npz), per-seed JSONs & logs
```

---

## 7. Reproducible Verification

### 7.1 Standalone Verification From a Clean Git Clone (Any macOS / Linux Machine)

Every SHA-256 file digest, pre-run source lock entry, exact integer certificate, ranking, scaling slope, decision verdict, vector/raster figure specification, relative Markdown link, and vocabulary rule can be verified directly from a fresh clone of this repository—**without** requiring external raw `.pkl` benchmark archives or sibling local directories:

```bash
cd results/engineering/theta-net
shasum -a 256 -c RELEASE.sha256
python3 -B verify_published.py
```

`verify_published.py` executes six independent verification passes:

1. **Complete file manifest:** Verifies the SHA-256 digest of every published file against [`RELEASE.sha256`](RELEASE.sha256).
2. **Pre-run code lock provenance:** Verifies all `623` entries of [`results/theta_v2_code_lock/sha256_before_runs.txt`](results/theta_v2_code_lock/sha256_before_runs.txt) (`3b417a0d233b3e731fe6d37b7fa102584d2902758d9c634432b3cf28fb0ad310`), confirming `617 / 623` scientific source, native binary, protocol, test, and qualification files are byte-for-byte unchanged from pre-run enrollment and auditing the exact `6` publication-only updates (`README.md`, `analysis/figures.py`, `analysis/panels.py`, `protocol/scan.json`, `scripts/bootstrap.py`, `scripts/protect.py`), plus archival `v1.0` lock `032786fe...`.
3. **Exact integer certificates & `< 10 ppm` parity:** Independently recomputes the $10^{30}$-scale integer Sinkhorn bounds (`raw > 0.5`, `capped <= 0.5`), `N = 2,048` integer-enclosed two-level product gains (`>= 9.425×`), `N = 32,768` exact determinant rank bounds (`>= 2,032`), `1,428 / 1,428` Phase-1 unit test counts, `168 / 168` directional parity ceilings (`max output 4.621 ppm`, `max gradient 2.986 ppm`), and `16,777,214 × 3` subnormal bit checks (`0` errors).
4. **Measurement, checkpoint & verdict recomputation:** Verifies all `15` `v2.0` `.npz` checkpoints (and `15` archival `v1.0` checkpoints), recomputes `12`-model rankings, scaling slopes (`0.8870` forward, `0.9164` step), `3,883 / 3,883` byte-exact replay receipts across all `34` locked jobs, and all `101` decision rows (`91 PASS`, `10 FAIL` across Qualification, Primary, Design, Diagnostics, and Integrity).
5. **Vector PDF & 300-DPI PNG validation:** Validates all `24` publication figures (`12` `v2.0` + `12` archival `v1.0`: `300 DPI`, `#141618` dark / `#FFFFFF` light canvas pixels, embedded non-Type-3 vector PDF fonts, `0` embedded raster objects in PDFs, copyright headers) and resolves every relative Markdown link across all `.md` files.
6. **Attribution & vocabulary audit:** Scans every text file, filename, `.npz` comment, and `.dylib` binary against [`protocol/scan.json`](protocol/scan.json) (`0` prohibited terms, `0` local user paths).

To also run the `311` standalone mathematical, multigrid, streaming, shear, corridor, and spatial-cell unit tests without external `.pkl` archives, or regenerate all `12` `v2.0` figures into a temporary directory:

```bash
PYTHONPATH=scripts:src:core/src:core/protocol:controls:analysis python3 -B -m pytest -q core/tests tests/test_v2.py tests/test_v2_rank.py tests/test_v2_sums.py tests/test_v2_integer_product.py tests/test_v2_polynomial.py tests/test_v2_motion.py tests/test_v2_ladders.py tests/test_v2_polarity.py tests/test_certificate.py tests/test_partition.py tests/test_ribbon.py tests/test_mechanics.py tests/test_theta_geometry.py tests/test_theta_spectral.py -k "not target_invariance and not development_stream and not target_scrambling"

MPLCONFIGDIR=/tmp/mpl_theta_v2 PYTHONPATH=scripts:src:core/src:core/protocol:controls:analysis python3 -B -c '
import json
from pathlib import Path
import figures
d = json.loads(Path("results/theta_v2_measurements.json").read_text())
figures.render(d, Path("/tmp/theta_v2_figures_check"))
'
```

### 7.2 Full Multi-Workspace Checkpoint Replay on Apple M4 Pro

When the frozen raw dataset archives (`A.pkl`, `D.pkl`, `R1.pkl`, `R2.pkl`, `holdout.pkl`) and sibling historical directories are mounted at their registered relative paths on an Apple M4 Pro with the local MLX/PyTorch environment:

```bash
./verify_evidence.py --replay
```

audits the frozen `scripts/negatives.py` duplicate-label exception (`188 / 188` mutations rejected), replays the 63 training response regressions, 24 integer product enclosures, and `298,563,744`-byte (`4,334`-array) `160`-step reconstruction, reloads all `15` locked `.npz` checkpoints in isolated subprocesses, and verifies that all **`3,883` predicted 3D coordinate arrays reproduce byte for byte (`0` changed bytes)**.

---

## 8. Mathematical References

1. **Metric Double-Centering & Indefinite Krein Projections:** I. J. Schoenberg, *Remarks to Maurice Fréchet's Article "Sur la définition axiomatique d'une classe d'espaces distanciés vectoriellement applicable sur l'espace de Hilbert"*, Annals of Mathematics **36**(3), 724–732 (1935); G. Young and A. S. Householder, *Discussion of a Set of Points in Terms of Their Mutual Distances*, Psychometrika **3**(1), 19–22 (1938).
2. **Stress Majorization & Rank-Constrained MDS:** J. de Leeuw, *Applications of Convex Analysis to Multidimensional Scaling*, in Recent Developments in Statistics, 133–145 (1977); C. Eckart and G. Young, *The Approximation of One Matrix by Another of Lower Rank*, Psychometrika **1**(3), 211–218 (1936).
3. **Householder Orthogonalization, Pivoted Schur Complements, Woodbury Identities & Scaled Polar Iteration:** A. S. Householder, *Unitary Triangularization of a Nonsymmetric Matrix*, Journal of the ACM **5**(4), 339–342 (1958); M. A. Woodbury, *Inverting Modified Matrices*, Memorandum Report 42, Statistical Research Group, Princeton University (1950); N. J. Higham, *Computing the Polar Decomposition—with Applications*, SIAM Journal on Scientific and Statistical Computing **7**(4), 1160–1174 (1986).
4. **Proper Orthogonal Alignment & Cayley Rotations:** W. Kabsch, *A Solution for the Best Rotation to Relate Two Sets of Vectors*, Acta Crystallographica Section A **32**(5), 922–923 (1976); A. Cayley, *Sur quelques propriétés des déterminants gauches*, Journal für die reine und angewandte Mathematik **32**, 119–123 (1846).
5. **Cooperative Polymer Stack Partition & Decorated Teichmüller Fatgraphs:** J. S. McCaskill, *The Equilibrium Partition Function and Base Pair Binding Probabilities for RNA Secondary Structure*, Biopolymers **29**(6–7), 1105–1119 (1990); R. C. Penner, *The Decorated Teichmüller Space of Punctured Surfaces*, Communications in Mathematical Physics **113**(2), 299–339 (1987).
6. **Diagonal Matrix Scaling, Covariance Shrinkage, Compensated Summation & Symplectic Shear Flows:** R. Sinkhorn, *Diagonal Equivalence to Matrices with Prescribed Row and Column Sums*, American Mathematical Monthly **74**(4), 402–405 (1967); W. James and C. Stein, *Estimation with Quadratic Loss*, Proceedings of the Fourth Berkeley Symposium on Mathematical Statistics and Probability **1**, 361–379 (1961); W. Kahan, *Pracniques: Further Remarks on Reducing Truncation Errors*, Communications of the ACM **8**(1), 40 (1965); E. Hairer, C. Lubich, and G. Wanner, *Geometric Numerical Integration: Structure-Preserving Algorithms for Ordinary Differential Equations*, 2nd ed., Springer (2006).
