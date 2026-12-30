# GaugeMultipoleTensor — GMT-Net v1, BMH-Net, and Initial MLX KBC-Net

**Vlad-Andrei Pomirleanu** · `(c) 2026 Vlad-Andrei Pomirleanu`

**Architecture Lineage:** [1. PlanarTriMul](../planar-trimul/README.md) → **[2. GMT-v1 & BMH-Net](README.md)** → [3. KBC-Net](../kbc-net/README.md) → [4. Ω-Net](../omega-net/README.md) → [5. Ω²-Net](../omega2-net/README.md) → [6. Ξ-Net](../xi-net/README.md) → [7. Σ-Net](../sigma-net/README.md) → [8. Θ-Net (v1.0)](../theta-net/README.md)

[GMT-Net v1 Results (`20/24 PASS`)](RESULTS.md) · [BMH-Net Results (`13/24 PASS`)](RESULTS_BMH.md) · [Initial MLX KBC-Net Results (`22/24 PASS`)](RESULTS_KBC.md)

---

## 1. Role in the Architecture Progression

After building low-rank planar triangle multiplication operators in [`../planar-trimul`](../planar-trimul/README.md) (`v1` through `v6`), we asked whether three-dimensional coordinates $X \in \mathbb{R}^{N \times 3}$ can be reconstructed directly from noisy pairwise ensemble signals **without** materializing an $N \times N \times c_z$ pair tensor.

This workspace preserves the three foundational Apple M4 Pro (`MLX`, `24 GB` unified memory) milestones that tested that question on identical frozen `Benchmark A` (`190` train / `48` val / `72` test graphs, $N \in \{64, 128, 256\}$, `600 s` training budget), `10D Falsifier D` (`300 s` budget, rank-12 metric projection to $\mathbb{R}^3$), and `Benchmark C` scaling sweeps ($N = 256 \dots 32,768$):

| Stage in This Folder | Core Mathematical Idea | `Benchmark A` RMSD / Agreement | `Benchmark A` Contacts | `Falsifier D` Error | $N = 32,768$ Forward | Registered Gates |
|---|---|---:|---:|---:|---:|---|
| `Dense` (`O(N^3)` baseline) | Explicit $N \times N \times 64$ triangle updates + spectral MDS | `4.51 Å` / `0.447` | `98%` | `0.421` *(single)* | *OOM after `2,048`* (`97.6 s`) | Reference baseline |
| **`GMT-Net v1`** ([`src/gmt/`](src/gmt/)) | Dimensional annealing ($\mathbb{R}^{16} \to \mathbb{R}^3$), $O(N \log N)$ octree/k-d Cartesian multipoles, associative $M^\top(W(MV))$ coupling | `6.29 Å` *(1-seed)*, `6.78 Å` *(3-seed)* / `0.402` | `49%` | `0.401` | `19.07 s` (`α = 1.25`) | **`20 / 24 PASS`** (`4 FAIL`) |
| **`BMH-Net`** ([`src/bmh/`](src/bmh/)) | 100% GPU Minkowski light-cone lift, Bose–Einstein resolvent filter, Woodbury dual precision, Z-order LSH k-NN | `6.40 ± 0.11 Å` / `0.374 ± 0.024` | `48%` | `0.394` | `3.66 s` (`α = 1.01`) | **`13 / 24 PASS`** (`11 FAIL`) |
| **`KBC-Net` (MLX lock)** ([`src/kbc/`](src/kbc/)) | Rank-32 segment condensation, Krein–Schoenberg bipartite pivot cross, dynamic residual edges, Guttman SMACOF | **`4.50965 ± 0.06002 Å`** / **`0.495 ± 0.001`** | **`99%`** | **`0.2403`** | `12.73 s` (`α = 1.05`) | **`22 / 24 PASS`** (`2 FAIL`) |

*(For the subsequent cross-hardware CUDA `L4` and `A100` port and public `R1`/`R2` evaluation of `KBC-Net`, see [`../kbc-net`](../kbc-net/README.md).)*

---

## 2. How Each Operator Works and What Failed

### 2.1 `GMT-Net v1` — Gauge Multipole Tensor ([`src/gmt/`](src/gmt/), [`RESULTS.md`](RESULTS.md))

Euclidean squared-distance matrices of $N$ points in $\mathbb{R}^3$ have rank at most `5`. Instead of predicting unrestricted pair entries, `GMT-Net v1` maintains $K = 8$ coordinate fibers per vertex in $O(N)$ memory across `8` blocks:

1. **Dimensional annealing (`annealing.py`):** Fibers start in $\mathbb{R}^{16}$ and project through principal axes across dimensions $16, 16, 8, 8, 4, 4, 3, 3$, with cooling penalty $R_{\mathrm{cool}}$ and $\mathrm{SE}(3)$ frame updates $g_i \leftarrow g_i \exp(\omega_i, u_i)$ in the final two blocks.
2. **Associative ensemble coupling (`associative_coupling.py`):** Evaluates $(M^\top W M / S) V = M^\top (W (M V)) / S$ in $O(S N c_m r)$ operations without forming $M^\top M$.
3. **Order-2 Cartesian multipole field (`octree_fmm.py`) & near-field strip (`near_strip.py`):** Evaluates softened Coulomb potentials $(|r|^2 + \varepsilon^2)^{-1/2}$ on a median-split Morton k-d tree ($\theta = 0.5$, relative error $< 8.12 \times 10^{-4}$).

**What failed (`4` failed gates):**
- Per-site correlation screening checked isolated point pairs rather than 12-site segments, losing long-range contacts under per-site noise (`49%` contact recovery vs. `98%` for `Dense`).
- Small local coordinate step caps (`0.25` units/block) could not move segments across a 30-unit domain (`6.29 Å` RMSD vs. `4.51 Å`; `0.401` on `Falsifier D`).
- Rebuilding k-d trees on the CPU inside the forward pass broke coordinate gradients and pushed the scaling exponent to $\alpha = 1.25$ (`> 1.20` gate).

![GMT-Net Scaling and Ablations](figures/gmt_vs_dense_scaling_light.png)
*GMT-Net v1 scaling against Dense (`figures/gmt_vs_dense_scaling_{light,dark}.png`, `gmt_embedding_ablations_{light,dark}.png`, `gmt_unknotting_trajectory_{light,dark}.png`).*

### 2.2 `BMH-Net` — Bose–Minkowski Holographic Tensor ([`src/bmh/`](src/bmh/), [`RESULTS_BMH.md`](RESULTS_BMH.md))

`BMH-Net` moved every operation onto the GPU (`0` host NumPy calls in the forward pass, verified by `tests/test_bmh_invariants.py`):

1. **Minkowski null-cone lift (`lightcone.py`):** Maps $x_i \in \mathbb{R}^D$ to $\xi_i$ on the null cone of $\mathbb{R}^{D+1,1}$ where $-\xi_i^\top g \xi_j = \tfrac{1}{2}\|x_i - x_j\|^2$, enabling $O(N)$ global inner-product aggregation.
2. **Bose–Einstein graph resolvent & Woodbury precision (`resolvent.py`)** plus **GPU Z-order LSH (`lsh.py`)** (`95.1%` k-NN recall with one neighbor-of-neighbor round).
3. **Gaussian-sum orthogonal random-feature forces (`field.py`)** and **Newton–Schulz Stiefel funnel (`linalg.py`, `strip.py`)**.

**What worked and what failed (`13 PASS`, `11 FAIL`):**
- Eliminating CPU trees cut $N = 32,768$ forward runtime by **`5.2×`** (`19.07 s` $\to$ `3.66 s`) with true linear time slope **`α = 1.01`** and memory slope **`β = 0.93`**.
- However, the Bose filter and Woodbury step unexpectedly *lowered* segment-pair signal-to-noise on validation (`12.4` $\to$ `2.9`), random-feature forces required gradient detachment to prevent `59,000` gradient-norm spikes, and all five single-seed ablations matched or beat `BMH-Full` (`6.40 Å` RMSD, `48%` contacts).

![BMH-Net Scaling and Ablations](figures/bmh_vs_gmt_vs_dense_scaling_light.png)
*BMH-Net GPU scaling and ablations (`figures/bmh_vs_gmt_vs_dense_scaling_{light,dark}.png`, `bmh_accuracy_contacts_ablations_{light,dark}.png`, `bmh_woodbury_snr_and_falsifier_{light,dark}.png`).*

### 2.3 `KBC-Net` — Initial Locked MLX Evaluation ([`src/kbc/`](src/kbc/), [`RESULTS_KBC.md`](RESULTS_KBC.md))

`KBC-Net` diagnosed both accuracy failures and fixed them in $O(N)$ memory:

1. **Rank-32 segment condensation (`condense.py`):** Preserves `112%` of raw segment-pair signal-to-noise (`4.51 ms` at $N = 32,768$), boosting contact recovery from `48%` to **`99%`**.
2. **Bipartite pivot cross + dynamic sparse residual edges (`algebra.py`, `kernels.py`):** Represents an implicit pair matrix with `8` pivot rows, `8` pivot columns, and fused Metal gather/transpose-gather kernels for restricted triangle contractions.
3. **Krein–Schoenberg spectral initialization + Guttman SMACOF majorization (`geometry.py`):** Places global 3D structure directly, cutting `Benchmark A` RMSD to **`4.50965 Å`** (`#1` agreement at **`0.495`**) and cutting `10D Falsifier D` error from `0.394` to **`0.2402`** (`22 / 24 PASS`). Its two narrow misses (`4.50965` vs. `4.50761` single-seed `Dense` RMSD, and `2,930 MiB` vs. `2,923 MiB` training memory) motivated the cross-hardware evaluation in [`../kbc-net`](../kbc-net/README.md) and the exact dyadic reversible redesign in [`../omega-net`](../omega-net/README.md).

![KBC-Net Accuracy and Scaling](figures/kbc_accuracy_contacts_ablations_light.png)
*KBC-Net accuracy, contacts, and scaling (`figures/kbc_accuracy_contacts_ablations_{light,dark}.png`, `kbc_condensation_and_falsifier_{light,dark}.png`, `kbc_vs_all_scaling_{light,dark}.png`).*

---

## 3. Repository Layout and Verification

```text
results/engineering/gauge-multipole-tensor/
├── README.md                         # Overview of GMT-Net v1, BMH-Net, and initial MLX KBC-Net
├── RESULTS.md                        # Generated GMT-Net v1 report (20/24 PASS)
├── RESULTS_BMH.md                    # Generated BMH-Net report (13/24 PASS)
├── RESULTS_KBC.md                    # Generated KBC-Net MLX report (22/24 PASS)
├── RELEASE.sha256                    # SHA-256 manifest of all files in this directory
├── src/gmt/                          # GMT-Net v1 modules (octree_fmm, annealing, associative_coupling)
├── src/bmh/                          # BMH-Net modules (lightcone, resolvent, lsh, field, spectral)
├── src/kbc/                          # KBC-Net MLX modules and custom Metal kernels
├── src/baselines/ & src/benchmarks/  # Dense O(N^3) baseline, data generator, trainers, figure/report scripts
├── checkpoints/ & data/              # Locked Benchmark A splits (.pkl) and trained .safetensors weights
├── figures/                          # 18 light and dark PNG plates across GMT, BMH, and KBC
├── results/                          # JSON measurements and pre-run SHA-256 code locks
└── tests/                            # 42 invariant and smoke tests across GMT, BMH, and KBC
```

Verify all file digests or run the `42`-test suite on Apple Silicon (`Python 3.12`, `mlx >= 0.32.5`):

```bash
cd results/engineering/gauge-multipole-tensor
shasum -a 256 -c RELEASE.sha256
PYTHONPATH=src python3 -m pytest -q tests
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
