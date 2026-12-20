# Engineering & Computational Geometry Packages

**Vlad-Andrei Pomirleanu** · `(c) 2026 Vlad-Andrei Pomirleanu`

This directory contains self-contained computational geometry, linear-scaling 3D pair-operator architectures, and inverse-problem physics packages with SHA-256 source locks, raw evaluation logs, trained checkpoints, and vector figures.

---

## 1. Linear-Scaling 3D Pair Geometry Lineage (`PlanarTriMul` → `Θ-Net v2.0`)

Each package below records one verified mathematical stage in replacing $\Theta(N^2)$-memory, $\Theta(N^3)$-compute dense pairwise triangle operators with bit-reproducible $\Theta(N)$ pair sheaves, exact dyadic/integer rings, and global three-dimensional distance-geometry solvers (`~750k` parameter budget across frozen benchmark splits on Apple M4 Pro, NVIDIA L4, and NVIDIA A100):

| Stage | Package | Core Mathematical Advance | `A` RMSD (Å) ↓ | `A` Agree. ↑ | `D` Error ↓ | `R1` RMSD (Å) ↓ | `R2` RMSD / Bond (Å) ↓ | `32,768` Fwd / Step RAM (M4 Pro) |
|---:|---|---|---:|---:|---:|---:|---:|---:|
| — | *Baseline: `Dense`* | Explicit $N \times N$ pair tensor + $O(N^3)$ triangle updates | `4.6646` | `0.4386` | `0.39806` | `17.795` | `1.1840` / `0.27846` | *OOM > `2,048` fwd (`97.59 s`, `7.81 GB`)* |
| — | *Baseline: `Pairmixer`* | Factorized pair mixing baseline | `4.4416` | `0.4417` | `0.40734` | `16.720` | `1.1831` / `0.27641` | *OOM > `2,048` fwd / `512` step* |
| — | *Baseline: `EGNN`* | Pure local $O(N)$ equivariant message passing | `7.5122` | `0.3175` | `0.39208` | — | — | `452.26 ms` / — |
| **1** | [`planar-trimul`](planar-trimul/README.md) | Hierarchical $\mathcal{H}^2$-matrix planar triangle contraction (`4.49 GB` at $N = 8,192$) | — | — | — | — | — | Sub-cubic kernel foundation |
| **2** | [`gauge-multipole-tensor`](gauge-multipole-tensor/README.md) | `GMT-v1` (k-d tree multipoles) & `BMH-Net` (GPU LSH holographic fibers) | `6.7807` / `6.3998` | `0.3673` / `0.3736` | `0.40136` / `0.39353` | — | — | `19.07 s` / `3.66 s` |
| **3** | [`kbc-net`](kbc-net/README.md) | Bipartite Schur cross (`8` pivots + dynamic edges) + Krein–Schoenberg + SMACOF (`N = 65,536` on A100) | `4.5097` | **`0.4951`** | `0.24028` | `18.959` *(L4)* | `1.608` *(L4)* | `12.73 s` |
| **4** | [`omega-net`](omega-net/README.md) | Order-independent 30-bit dyadic grid, reversible $\mathbb{Z}/2^{64}\mathbb{Z}$ shears, Householder QR, Woodbury chain solver | `4.4199` | `0.4810` | `0.25549` | `15.678` | `1.1833` / `0.15445` | `5.97 s` |
| **5** | [`omega2-net`](omega2-net/README.md) | Exact $10^{30}$-scale integer proof of 4-step Sinkhorn overflow (`0.5198 > 0.5`) & symmetric double-sided cap (`<= 0.4842`) | `4.6993` | `0.4275` | `0.36617` | — | `1.287` *(L4)* | `1.67 s` (`< 10 ppm` 5-path parity) |
| **6** | [`xi-net`](xi-net/README.md) | Semidirect nilpotent jet algebra, sub-second `32,768` forward & shrunk `D` covariance | `4.8452` | `0.4242` | `0.23365` | — | — | `964.67 ms` / `8.491 GB` |
| **7** | [`sigma-net`](sigma-net/README.md) | `< 0.7 ms` C++ cooperative stack partition, fatgraph dual-cut cohomology & 4-sheet rigid Cayley origami | `4.4207` | `0.4856` | `0.23211` | `15.440` | `1.1783` / `0.01460` | `713.27 ms` / `7.395 GB` |
| **8a** | [`theta-net` (`v1.0`)](theta-net/README.md) | Dual Krein–Schoenberg QR + polar seed, flush $\mathrm{SE}(3)$ coaxial welds (`53.2×` enrichment), chiral $5'$ groove shift & rank-64 ensemble | `4.2661` | `0.4832` | `0.23202` | `16.030` | `1.1793` / `0.01462` | `641.90 ms` / `8.231 GB` |
| **8b** | **[`theta-net` (`v2.0`)](theta-net/README.md)** | **Two-level global + leaf orthogonal Schur multigrid (`>= 9.4×` gain), terminal-state SIMD shear inversion, Kahan row streaming, C++ corridor/voxel cells & $3 \times 3$ posterior contact dipoles** | **`4.2124`** | `0.4916` | **`0.23037`** | **`15.075`** | **`1.1540` / `0.01178`** | **`134.17 ms` / `1.286 GB`** *(scales to **`262,144` sites in `3.87 GB`**)* |

---

## 2. Physics & Inverse-Problem Identifiability Packages

- [`dark-row-frog`](dark-row-frog/README.md) — Minimal fixed scalar intensity measurements and zero-delay omission analysis for noiseless aperiodic SHG FROG pulse recovery.
- [`ghost-fringe-identifiability`](ghost-fringe-identifiability/README.md) — Exact sampling and identifiability bounds separating molecular absorption lines from parasitic etalon echoes in calibrated dual-comb spectroscopy.
- [`sagnac-mirror`](sagnac-mirror/README.md) — Signed rotation and scale-factor identifiability under known bias reversal in scalar Sagnac interferometry.
- [`thermal-tree-one-port`](thermal-tree-one-port/README.md) — Generic one-port topological and conductance identification of insulated thermal trees with labeled heat capacities.
