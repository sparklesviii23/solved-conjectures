# Θ-Net v5.0 — Zero-Solver Conservative 3D Schur-Multipole Operator, Pure-Vector Million-Site Physics & Complete `v1.0 – v5.0` Archive

**Vlad-Andrei Pomirleanu** · `(c) 2026 Vlad-Andrei Pomirleanu`

**Architecture Lineage:** [1. PlanarTriMul](../planar-trimul/README.md) → [2. GMT-v1 & BMH-Net](../gauge-multipole-tensor/README.md) → [3. KBC-Net](../kbc-net/README.md) → [4. Ω-Net](../omega-net/README.md) → [5. Ω²-Net](../omega2-net/README.md) → [6. Ξ-Net](../xi-net/README.md) → [7. Σ-Net](../sigma-net/README.md) → **[8. Θ-Net (`v1.0` – `v5.0`)](README.md)** · [9. Θ-Tok](../theta-tok/README.md) · [Engineering Index](../README.md)

**Versions Archived Inside `theta-net/` (zero historical files or diagrams deleted):**
- **`v5.0` (Latest — Zero-Solver Conservative 3D Operator):** [README](v5/README.md) · [Results](v5/RESULTS.md) · [19-Model Comparisons](v5/COMPARISONS.md) · [Mathematics](v5/MATHEMATICS.md) · [Research](v5/research.md) · [Handoff](v5/handoff.md) · [Native Plates](v5/presentation/plates/) · [Archive Notes](v5/GIT_ARCHIVE_NOTES.md)
  - **`v5-Stage2` (Pure Pivot-Only $O(N)$ Multipole Fast Path, `3.11 s` / `259 MB` @ `1.05M`):** [README](v5/stage2-multipole/README.md) · [Results](v5/stage2-multipole/RESULTS.md) · [Comparisons](v5/stage2-multipole/COMPARISONS.md) · [Mathematics](v5/stage2-multipole/MATHEMATICS.md) · [Native Plates](v5/stage2-multipole/presentation/plates/)
  - **`v5-Stage1` (Initial Naked `N2` Benchmark, `53` Double-Precision Targets & `36` Baseline Fits):** [README](v5/stage1-bench/README.md) · [Results](v5/stage1-bench/RESULTS.md) · [Mathematics](v5/stage1-bench/MATHEMATICS.md) · [Research](v5/stage1-bench/research.md)
- **`v4.0` (Real Macro-Scale Hybrid Refinement & Chirality):** [README](v4/README.md) · [Results](v4/RESULTS_THETA_V4.md) · [Mathematics](v4/MATHEMATICS_THETA_V4.md) · [Figures](v4/figures/) · [Archive Notes](v4/GIT_ARCHIVE_NOTES.md)
- **`v3.0` (Two-Tile `16 MiB` Metal Arena & `10.48M` Generated-Graph Scaling):** [README](v3/README.md) · [Results](v3/RESULTS_THETA_V3.md) · [Mathematics](v3/MATHEMATICS_THETA_V3.md) · [Figures](v3/figures/) · [Archive Notes](v3/GIT_ARCHIVE_NOTES.md)
- **`v1.0 & v2.0` (Original Two-Level `16`-Slot Schur & Reversible Integer Shears):** [README](v1-v2/README.md) · [v2 Results](v1-v2/RESULTS_THETA_V2.md) · [v2 Math](v1-v2/MATHEMATICS_THETA_V2.md) · [v1 Results](v1-v2/RESULTS_THETA.md) · [v1 Math](v1-v2/MATHEMATICS_THETA.md) · [Figures](v1-v2/figures/)
- **Complete Historical Figure Index (`v1.0` through `v5.0`):** [`figures/archive/README.md`](figures/archive/README.md)

---

> **Mandatory Scope, Audit & Scientific Limitations Disclosure (Read First)**
>
> `Θ-Net v5.0` was built directly in response to a hostile architectural audit of `Θ-Net v1.0 – v4.0`. Every confirmed capability and every open scientific boundary is stated explicitly up front:
>
> 1. **Why `v5.0` was necessary (`v1–v4` audit findings):** In `v1–v4`, classical geometry initializers and post-processors (spectral MDS, SMACOF range stress, bond templates, and density expansion) accounted for **`>98%` of reported 3D reconstruction accuracy** (verified by `v4`'s zero-correction ablation), `v1–v2` silently fell back to dense $N \times N$ matrices for $N \le 80$, wall-clock `60–90 s` training budgets gave $O(N^3)$ dense baselines fewer gradient updates, and the classical initializers masked a **0-hop bug** in the learned trunk (`factor.cpp` sampled pivots from only 16 sites and `1×1` row MLPs never passed messages across non-pivot sites).
> 2. **What `Θ-Net v5.0` proves (`base = 0`, `controls = 0`, `dense_threshold = 0`):** Every classical initializer, post-solver, and dense fallback is deleted (`w = 0 => output = 0` identically). Across **`750,657` exact matched parameters** and **`4,000` identical AdamW gradient updates** (same SHA-256 exposure digest across all 18 model families) trained strictly on $N \in \{512, 1024, 2048\}$ crops, **`Θ-Net v5.0` beats `Dense-TriMul`, `Pairmixer`, `PaiNN`, `GeoLinAttn`, `Point-FNO-3D`, and `v5-Stage1/Stage2` on both scalar potential and 3D vector force across all `16 / 16` held-out test cases (`512` to `142,090`-atom `7K00` ribosome) plus the `1,048,576`-site 3D scan**:
>    - **vs. `Dense-TriMul` (`6` shared cases, $N \le 2,048$):** **`94.89%` lower potential error** (`0.01551` vs. `0.30370`), **`96.50%` lower 3D force error** (`0.02153` vs. `0.61479`), **`0.99844` force cosine**, and **`4.5×–67.1×` faster training steps** (`Dense-TriMul` hits the `8.00 GB` Metal heap wall above `4,392` FP32 forward / `2,728` training sites).
>    - **Full 16-case zero-shot extrapolation (`512` to `142,090` heavy atoms):** **`0.05239` potential error** and **`0.02594` 3D force error** (`0.99806` force cosine, `0.04453` conservation residual on `v5.0-32`), versus `PaiNN`'s `0.47142` potential / `0.35554` force / `0.84300` conservation residual.
>    - **`1,048,576`-site 3D scan (`97.99%` nearest neighbors `< 0.4 Å`, `549.76B` pairs):** **`0.04469` potential error** and **`0.05327–0.05351` 3D force error** (`0.9908` cosine) in **`0.642 GB` flat active Metal RAM** (`3.15–3.35 GB` combined), versus `PaiNN` (`1.00865` force error, worse than zero) and `v5-Stage2` (`2.23848` force error from `< 0.4 Å` $1/r^2$ overshoot).
> 3. **What `Θ-Net v5.0` does NOT do (open boundaries):**
>    - **3D coordinate operator, not 1D sequence-to-3D folding:** `v5.0` takes existing 3D coordinates $\mathbf{x}_i \in \mathbb{R}^3$ (plus charges $q_i$ and screening $\kappa_i$) and predicts 3D potentials and 3D forces. It does **not** fold 1D RNA or protein letter sequences (`A,C,G,U`) from scratch; zero-MSA `R1` tertiary RNA contact recovery remains **`0 / 42`** across `v2–v4`.
>    - **Streamed `40 Å` spatial cell work vs. pure-pivot `v5-Stage2` speed:** To capture `< 40 Å` screened decay without storing any pair matrix, `v5.0` augments site-based Schur pivots with `8` compact ball-overlap channels ($R \in \{1..40\}\text{ Å}$) streamed across `3×3×3` `40 Å` spatial cells. Active Metal RAM stays flat at **`642.3 MB`**, but on dense macro systems each chunk visits `30,474` mean candidates/row (`7K00` `142k`) and `58,689` candidates/row (`5.597%` of $N^2$, `61.54B` directed candidates on `scan_1048576`). Consequently, `1.05M`-site forward execution takes **`18.67–27.20 s`** (`39.61–49.79 s` supervised step) in `v5.0`, versus **`3.107 s`** forward (`16.510 s` step, `258.8 MB` active Metal RAM) in pure pivot-only `v5-Stage2`.
>    - **Middle `1,024`-site tier is unnecessary:** Controlled ablation `TwoLevelNoMeso-v3-16` (`12` global + `4` leaf pivots, `0` mesoscopic pivots) matched or slightly beat 3-tier `v5.0-32` (`12` global + `12` meso + `8` leaf) across the 16-case suite (`0.05239` vs. `0.05249` potential; `0.05327` vs. `0.05351` 1M scan force) in **`31%` less scan forward time** (`18.67 s` vs. `27.20 s`). Increasing global pivots from `6` to `12` drove the `0.1234 → 0.0533` 1M-scan gain, and early development decomposition (`v5/research.md`) showed the `8` localized spatial channels dominate initial readout amplitude.
>    - **Approximate finite-step conservation & prescribed physics:** Exact $-\nabla_{(\mathbf{x},\boldsymbol{\kappa})}\widehat{E}$ cut 16-case finite-difference conservation residual `19×` (`0.8661 → 0.0445`), but discrete `16`-NN / deterministic pivot rebuilds and the estimated screening adjugate $\widehat{\nabla\kappa}_i$ leave `0.050–0.188` residuals on `6 / 16` large cases. In addition, `N2` uses a prescribed double-precision screened-Coulomb law rather than quantum DFT labels, and `SM75` CUDA sources remain unexecuted on physical NVIDIA hardware.

---

## 1. Visual Overview (`Θ-Net v5.0` Pure-Vector Editorial Plates)

All four plates below are rendered directly from sealed CSV/JSON records and seed-13 field predictions with **zero embedded raster bitmaps** in the vector PDFs (`pdfimages -list` count = `0`, embedded `Helvetica Neue`, 300-DPI light and dark PNGs). All historical `v1.0–v4.0` plates remain archived in [`figures/archive/README.md`](figures/archive/README.md).

| Plate | Topic | Light PNG | Dark PNG | Vector PDF |
|---:|---|---|---|---|
| **01** | Three-stage `v5` architecture (`Stage1 → Stage2 → v5.0`), 4,000-step validation convergence & 6-case head-to-head vs. `Dense-TriMul` | [PNG](figures/fig1_v5_architecture_and_convergence_light.png) | [PNG](figures/fig1_v5_architecture_and_convergence_dark.png) | [PDF](figures/fig1_v5_architecture_and_convergence_light.pdf) |
| **02** | Zero-shot extrapolation across all `16` held-out cases (`512` to `142,090` `7K00`) & `1,048,576`-site `< 0.4 Å` 3D scan | [PNG](figures/fig2_v5_head_to_head_and_million_scan_light.png) | [PNG](figures/fig2_v5_head_to_head_and_million_scan_dark.png) | [PDF](figures/fig2_v5_head_to_head_and_million_scan_light.pdf) |
| **03** | Energy-force conservation residual (`19×` cut), step/memory scaling to `1,048,576` sites & streamed `40 Å` cell disclosure | [PNG](figures/fig3_v5_conservation_scaling_and_disclosures_light.png) | [PNG](figures/fig3_v5_conservation_scaling_and_disclosures_dark.png) | [PDF](figures/fig3_v5_conservation_scaling_and_disclosures_light.pdf) |
| **04** | Pure-vector orthographic potential & 3D force-error maps on `7K00` (`142,090` heavy atoms) & `1,048,576`-site Dragon scan | [PNG](figures/fig4_v5_ribosome_and_scan_fields_light.png) | [PNG](figures/fig4_v5_ribosome_and_scan_fields_dark.png) | [PDF](figures/fig4_v5_ribosome_and_scan_fields_light.pdf) |

![Plate 1 — Theta-Net v5.0 architecture, 4,000-step convergence, and 6-case Dense-TriMul comparison](figures/fig1_v5_architecture_and_convergence_light.png)

![Plate 2 — Full 16-case zero-shot extrapolation and 1,048,576-site 3D scan](figures/fig2_v5_head_to_head_and_million_scan_light.png)

![Plate 3 — Energy-force conservation, million-site memory plateau, and streamed 40 A cell disclosure](figures/fig3_v5_conservation_scaling_and_disclosures_light.png)

![Plate 4 — Pure-vector orthographic potential and 3D force-error maps on 7K00 (142,090) and 1,048,576-site scan](figures/fig4_v5_ribosome_and_scan_fields_light.png)

---

## 2. How `Θ-Net` Evolved From `v1.0` to `v5.0` (And Why We Stripped Every Classical Solver)

Across `v1.0` (`2026`, `32k` sites) through `v4.0` (`1.05M` real scan vertices, `142k/208k`-atom ribosomes, `1M`-locus genome), `Θ-Net` coupled a linear-memory reversible Schur neural trunk to classical domain-specific geometry solvers. When we ran the `v4` zero-correction audit (setting the neural output to identically zero), the classical initializers already delivered `>98%` of the final 3D accuracy—and hid defects inside the learned operator itself.

To establish what the neural operator actually learns on its own, **`Θ-Net v5`** removed 100% of classical solvers (`base = 0`, `controls = 0`), removed all small-$N$ dense fallbacks (`dense_threshold = 0`), locked every competing architecture to **`750,657` exact trainable scalars** (`±0` vs. `Dense-TriMul`) and **`4,000` identical AdamW minibatch updates** (`24` real training crops at $N \in \{512, 1024, 2048\}$), and progressed through three sealed stages on the `N2` many-body 3D screened-Coulomb benchmark (`53` double-precision direct-summation reference fields spanning `256` to `1,048,576` sites, `1.22 trillion` pair interactions):

### Stage 1 — [`v5/stage1-bench`](v5/stage1-bench/README.md) (`SchurOp-v1`, Exposing the 0-Hop Trunk Bug)
Running the raw `v1–v4` neural trunk completely naked (`base = 0`) confirmed the audit's exact diagnosis:
1. `factor.cpp` sampled candidate pivots from only `min(N, 16)` sites instead of gathering across all $N$ sites.
2. The `1×1` reversible row shears mixed channels *within* each row $i$ independently without passing messages across neighbor rows.
3. Scalar-only pair projections discarded directional 3D dipole vectors $\mathbf{x}_i - \mathbf{x}_p$.
Result: `v5-Stage1` plateaued at `0.0671–0.0723` validation MSE and **`0.916–0.944` held-out 3D force error** (nearly a zero-field prediction), while `PaiNN` reached `0.3555` and `Dense-TriMul` reached `0.6148` (on $N \le 2,048$ before exhausting the `8.00 GB` Metal heap above `4,392` sites).

### Stage 2 — [`v5/stage2-multipole`](v5/stage2-multipole/README.md) (`SchurOp-v2`, Pure Pivot-Only $O(N)$ Multipole Fast Path)
Rebuilding the operator around (1) deterministic all-$N$ stratified spatial pivot selection + global/leaf monopole & 3D dipole moments $(M_p^{(0)}, \mathbf{M}_p^{(1)})$, (2) 4-layer `16`-NN cross-site message passing (`4`-hop exact radius), and (3) $O(3)$-equivariant vector states $\mathbf{V}_i \in \mathbb{R}^{3 \times 16}$ cut validation loss by **`88.07%`** (`0.06711 → 0.00801`), **beat `Dense-TriMul` on `6 / 6` shared test cases** (`0.1912` vs. `0.6148` force error, **`68.9%` reduction**, `53×–145×` faster), and executed **`1,048,576`-site inference in `3.107 s`** (`16.510 s` supervised update) inside **`258.8 MB` flat active Metal RAM** (`813 / 813` identical replay digests).
However, Stage 2 exposed two remaining physics bugs at extreme scale:
- **`< 0.4 Å` short-range singularity overshoot on `scan_1048576`:** On the `1,048,576`-site 3D scan (`600 Å` bounding box), `97.99%` of nearest neighbors lie closer than `0.4 Å` (vs. a `1.008 Å` training minimum). Stage 2's hard-clamped $1 / \max(r, 0.06)^2$ radial basis exploded up to `277×` outside its training domain, pushing `scan_1048576` force error to `2.2385`.
- **Extensive monopole perimeter drift & non-conservative readout:** Stage 2 passed extensive raw charge sums into nonlinear gates (including an asymmetric $c_2 G^2 M^{(0)}$ term in `core.py`), causing `32k–142k` force error (`0.3374` 16-case mean) to trail `PaiNN` (`0.3555` overall, `0.3277` on `7K00 142k`), while direct vector prediction left an energy-force conservation residual of `0.8661`.

### Stage 3 — [`v5/`](v5/README.md) (`Θ-Net v5.0` / `SchurOp-v3`, Conservative Softened Scalar-Energy Operator)
`Θ-Net v5.0` resolves every remaining defect from Stages 1 and 2 while keeping `base = 0`, `controls = 0`, `dense_threshold = 0`, `750,657` exact scalars, and `4,000` matched updates:
1. **Bounded softened Plummer/Yukawa multipole kernels:** Replaces singular $1/\max(r, 0.06)^2$ with multi-scale softened potentials $\phi_m(r) = (\epsilon_m^2 + r^2)^{-1/2} e^{-\bar{\kappa} r}$ ($\epsilon_m \in [0.25, 16.0]\text{ Å}$), whose exact radial derivative $-r(\epsilon_m^2 + r^2)^{-3/2}(1 + \bar{\kappa}\sqrt{\epsilon_m^2 + r^2})e^{-\bar{\kappa}r}$ **vanishes smoothly linearly in $r$ as $r \to 0$** (`0` sub-`0.4 Å` singularity spikes) and tapers smoothly to zero at each row's 16th neighbor via a $C^1$ cosine window.
2. **Strictly linear extensive fields & exact origin-shift cancellation:** Keeps extensive monopole/dipole sums outside bounded SiLU gates (which receive only intensive ratios and local $O(1)$ neighborhood differences), subtracts exact self and 16-NN pivot overlaps to eliminate double-counting, cancels origin shifts $\mathbf{x} \mapsto \mathbf{x} + \mathbf{c}$ identically via $(M^{(0)}\mathbf{x}_i - \mathbf{M}^{(1)})$, and augments site-based Schur pivots (`12` global + `4` leaf in `TwoLevel-16`, or `12+12+8` in `v5.0-32`) with `8` compactly supported `40 Å` ball-overlap channels $B(\| \mathbf{x}_i - \mathbf{x}_j \| / R_b)$.
3. **Differentiable GPU Newton–Schulz Schur inverse & exact conservative gradient $\widehat{\mathbf{F}}_i = -\nabla_{\mathbf{x}_i}\widehat{E}$:** Predicts total system scalar energy $\widehat{E}(\mathbf{x}, \mathbf{q}, \boldsymbol{\kappa}) = \sum_{i=1}^N q_i \widehat{u}_i$, evaluates inverse pivot Gram matrices via a 2-step GPU Newton–Schulz iteration (avoiding CPU-only `linalg::inv` while keeping pivot weights smooth), estimates the $O(3)$-equivariant $3 \times 3$ screening-gradient adjugate $\widehat{\nabla\kappa}_i$ for inhomogeneous $\kappa(\mathbf{x}_i)$, and computes 3D forces as an **exact total derivative** via tiled Pearlmutter forward-over-reverse (`JVP + VJP`) differentiation (`1.15e-7` relative parity against full unsliced reverse-mode autograd).

---

## 3. Exact Mathematical Formulation of `Θ-Net v5.0`

Given $N$ three-dimensional sites with positions $\mathbf{x}_i \in \mathbb{R}^3$, prescribed charges $q_i \in \mathbb{R}$, and spatially varying screening $\kappa_i = \kappa(\mathbf{x}_i) \ge 0$, the exact double-precision reference potential $u_i$ and conservative force $\mathbf{F}_i = -\nabla_{\mathbf{x}_i} E$ are defined by

$$E(\mathbf{x}, \mathbf{q}, \boldsymbol{\kappa}) = \frac{1}{2} \sum_{i=1}^N \sum_{j \neq i} q_i q_j \frac{\exp\!\big(-\tfrac{1}{2}(\kappa_i + \kappa_j)\, r_{ij}\big)}{r_{ij}}, \qquad u_i = \sum_{j \neq i} q_j \frac{\exp(-\bar{\kappa}_{ij} r_{ij})}{r_{ij}}, \qquad r_{ij} = \|\mathbf{x}_i - \mathbf{x}_j\|_2,$$

so that inhomogeneous screening contributes both the direct pair derivative and the screening-gradient term $-\frac{1}{2} q_i (\nabla_{\mathbf{x}_i}\kappa_i) \sum_{j \neq i} q_j \exp(-\bar{\kappa}_{ij} r_{ij})$. The neural operator receives **only** $(\mathbf{x}_i, Z_i, q_i, \kappa_i)$ and has zero hard-coded knowledge of the Coulomb constant or analytic functional form (`w = 0 => u_hat = 0, F_hat = 0`).

1. **$C^1$-Windowed Local `16`-NN Basis & Equivariant Screening Adjugate:** For each site $i$ and its `16` nearest neighbors $\mathcal{N}_{16}(i)$ (ordered by distance $r_{i(1)} \le \dots \le r_{i(16)}$), a $C^1$ cosine cutoff $w_{ij} = \frac{1}{2}[1 + \cos(\pi (r_{ij} - r_{i(12)})/(r_{i(16)} - r_{i(12)}))]$ on $[r_{i(12)}, r_{i(16)}]$ weights softened multipole channels $\phi_m(r_{ij}) = (\epsilon_m^2 + r_{ij}^2)^{-1/2} e^{-\bar{\kappa}_{ij} r_{ij}}$ and estimates the local screening gradient via the damped $3 \times 3$ adjugate solver

$$\widehat{\nabla\kappa}_i = \left(\sum_{j \in \mathcal{N}_{16}(i)} \tilde{w}_{ij}\,\mathbf{d}_{ij}\mathbf{d}_{ij}^\top + \lambda_\kappa I_3\right)^{-1} \sum_{j \in \mathcal{N}_{16}(i)} \tilde{w}_{ij}(\kappa_j - \kappa_i)\mathbf{d}_{ij}, \qquad \mathbf{d}_{ij} = \mathbf{x}_j - \mathbf{x}_i.$$

2. **Differentiable Schur Pivot Projection & Overlap-Subtracted Linear Multipoles:** Across global pivots $P_G$ (and optional mesoscopic/leaf pivots $P_M, P_L$), softened Gram matrices $K_{PP}$ are inverted directly on Metal GPU via two Newton–Schulz iterations $X_{t+1} = X_t (2 I - A X_t)$ initialized from $X_0 = A^\top / (\|A\|_F^2 + \varepsilon)$, yielding smooth partition-of-unity assignment weights $\boldsymbol{\alpha}_i$ that sum source monopoles $M_p^{(0)} = \sum_j \alpha_{jp} q_j$ and dipoles $\mathbf{M}_p^{(1)} = \sum_j \alpha_{jp} q_j (\mathbf{x}_j - \mathbf{x}_p)$ across all $N$ sites. Self and 16-NN contributions already handled by the exact local graph are subtracted linearly, and `8` compact polynomial ball-overlap channels $B(r_{ij}/R_b) = (1 - \rho)^4(1 + 4\rho + \tfrac{25}{3}\rho^2 + 6\rho^3)$ ($R_b \le 40\text{ Å}$) are accumulated by streaming `3×3×3` `40 Å` spatial cells in `4,096`-row chunks without storing a pair tensor.
3. **4-Layer Equivariant Reversible Trunk & Exact Pearlmutter `JVP + VJP` Force Differentiation:** Four equivariant message-passing + reversible scalar/vector mixing layers produce per-site intensive gates that modulate the strictly linear extensive potential basis $\widehat{u}_i$, defining scalar energy $\widehat{E} = \sum_{i=1}^N q_i \widehat{u}_i$. Forces are evaluated by differentiating $\widehat{E}$ with respect to both $\mathbf{x}_i$ and $\kappa_i$ (chain-ruled through $\widehat{\nabla\kappa}_i$):

$$\widehat{\mathbf{F}}_i = -\frac{\partial \widehat{E}}{\partial \mathbf{x}_i} - \frac{\partial \widehat{E}}{\partial \kappa_i}\,\widehat{\nabla\kappa}_i,$$

and during training the force MSE loss $\mathcal{L}_F(\theta) = \|\widehat{\mathbf{F}}(\theta) - \mathbf{F}\|_2^2 / \|\mathbf{F}\|_2^2$ is differentiated with respect to all `750,657` weights $\theta$ in $O(1)$ tiled memory (`642.3 MB` active Metal RAM at $N = 1,048,576$) via Pearlmutter's exact identity $\nabla_\theta \langle \mathbf{v}, \nabla_{\mathbf{x}}\widehat{E}(\mathbf{x};\theta)\rangle = \nabla_\theta \big(D_{\mathbf{x}}\widehat{E}(\mathbf{x};\theta)[\mathbf{v}]\big)$.

---

## 4. Complete Measured Benchmark Results (`Θ-Net v5.0` vs. All 18 Baselines & Ablations)

All `19` model families below share **`750,657` exact trainable parameters** (except `ZeroControl-16`, `724,993` params), **`0` auxiliary control scalars**, **`0` classical pre/post-solvers**, and the **exact same `4,000`-step minibatch exposure schedule** across seeds `13`, `29`, and `53` on `24` real training crops (`7K00`, `4V88`, `a-Si` at $N \in \{512, 1024, 2048\}$). Every held-out structure above $N = 2,048$ is evaluated **zero-shot**.

### 4.1 Matched Validation Loss & Held-Out Accuracy (`6` Shared Small Cases vs. Full `16`-Case Suite)

| Model Family | Precision / Mode | Val MSE (`6` crops) ↓ | `6`-Case Potential `u` ↓ (`≤ 2,048`) | `6`-Case 3D Force `F` ↓ (`≤ 2,048`) | `16`-Case Potential `u` ↓ (`512–142k`) | `16`-Case 3D Force `F` ↓ (`512–142k`) | `16`-Case Force Cosine ↑ | `16`-Case Conserv. Res. ↓ |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `Point-FNO-3D` | FP32 | `0.06579291` | `0.556744` | `0.985525` | `0.735615` | `0.993957` | `0.097253` | `0.959710` |
| `Pairmixer` (`O(N^2)`) | FP32 (`≤ 5,336`*) | `0.04800289` | `0.365225` | `0.768104` | *OOM > 5,336* | *OOM > 5,336* | — | — |
| `GeoLinAttn` | FP32 | `0.03830520` | `0.340850` | `0.665456` | `0.475280` | `0.672133` | `0.543548` | `0.913895` |
| `Dense-TriMul` (`O(N^3)`) | FP32 (`≤ 4,392`*) | `0.03531274` | `0.303700` | `0.614785` | *OOM > 4,392* | *OOM > 4,392* | — | — |
| `PaiNN` (`4`-hop `16`-NN) | FP32 | `0.03475813` | `0.326458` | `0.348668` | `0.471418` | `0.355538` | `0.828059` | `0.842998` |
| `v5-Stage1-16` (`SchurOp-v1`, 0-hop) | FP32 | `0.07228726` | `0.483123` | `0.946266` | `0.633152` | `0.944468` | `0.214315` | `0.971841` |
| `v5-Stage1-32` (`SchurOp-v1`, 0-hop) | FP32 | `0.06711384` | `0.435790` | `0.929972` | `0.590717` | `0.915731` | `0.278201` | `0.968149` |
| `v5-Stage2-16` (`SchurOp-v2`, pure $O(N)$) | FP32 | `0.01025378` | `0.159268` | `0.210236` | `0.611982` | `0.337062` | `0.918287` | `0.880550` |
| `v5-Stage2-32` (`SchurOp-v2`, pure $O(N)$) | FP32 | `0.00800946` | `0.130196` | `0.191158` | `0.445520` | `0.337373` | `0.916322` | `0.866101` |
| `v5-DirectForce-16` *(no $-\nabla\widehat{E}$)* | FP32 ablation | `0.00341302` | `0.025818` | `0.100516` | `0.057596` | `0.476255` | `0.946572` | `0.328564` |
| **`Θ-Net v5.0-16`** | **FP32** | `0.00009383` | `0.015514` | **`0.021528`** | `0.052562` | **`0.025935`** | `0.998063` | `0.076056` |
| **`Θ-Net v5.0-BF16`** | **BF16 compute** | **`0.00009379`** | **`0.015513`** | `0.021529` | `0.052548` | **`0.025935`** | `0.998063` | `0.075878` |
| **`Θ-Net v5.0-Det16`** | **64-bit det. int** | `0.00009383` | `0.015514` | **`0.021528`** | `0.052562` | **`0.025935`** | `0.998063` | `0.076056` |
| **`Θ-Net v5.0-TwoLevel-16`** | **12G + 4L (no meso)** | `0.00009404` | `0.015574` | `0.021588` | **`0.052393`** | `0.025942` | `0.998062` | `0.047419` |
| **`Θ-Net v5.0-32`** | **12G + 12M + 8L** | `0.00009464` | `0.015572` | `0.021652` | `0.052494` | `0.025999` | **`0.998074`** | **`0.044529`** |

*\*Under the guarded `8.00 GB` Metal heap policy, `Dense-TriMul` fails allocation above `4,392` sites in FP32 (`6,280` in BF16; `2,728` in 8-buffer FP32 training) and `Pairmixer` fails above `5,336` sites in FP32 (`7,648` in BF16; `2,728` in FP32 training). On the `6` common cases, `Dense-TriMul` conservation residual is `0.900096` and force cosine is `0.653730`.*

### 4.2 Macro-Scale Zero-Shot Extrapolation (`142,090`-Atom `7K00` Ribosome & `1,048,576`-Site 3D Scan)

| Model / Variant | `7K00` (`142,090`) Potential `u` ↓ | `7K00` (`142,090`) Force `F` ↓ | `7K00` Fwd / Step (s) | `1,048,576` Scan Potential `u` ↓ | `1,048,576` Scan Force `F` ↓ | `1M` `< 0.4 Å` / `≥ 0.4 Å` `F` ↓ | `1M` Prep / Fwd / Step (s) | `1M` Active / Comb. GB |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `Dense-TriMul` (`O(N^3)`) | *OOM* | *OOM* | *OOM* | *OOM* | *OOM* | *OOM* | *OOM* | *`> 8.00 GB` @ `4,393`* |
| `GeoLinAttn` | `0.50670` | `0.57302` | `0.36 / 1.07` | `0.81658` | `1.00333` | `1.0034 / 0.9964` | `0.98 / 3.92 / 14.33` | `1.883 / 5.318` |
| `PaiNN` (`16`-NN) | `0.50475` | `0.32774` | `1.48 / 8.51` | `0.98646` | `1.00865` | `1.0088 / 0.9966` | `1.73 / 29.47 / 107.02` | `2.341 / 4.225` |
| `v5-Stage1-32` (`0`-hop) | `0.54463` | `0.78998` | `0.26 / 1.18` | `0.79325` | `1.00376` | `1.0039 / 0.9912` | `2.80 / 2.05 / 9.77` | `2.011 / 5.137` |
| `v5-Stage2-32` **(Fast pure $O(N)$)** | `0.37121` | `0.41653` | **`0.46 / 2.17`** | `0.85600` | `2.23848` | `2.2449 / 1.0235` | **`1.22 / 3.11 / 16.51`** | **`0.259`** / `6.040` |
| `v5-DirectForce-16` *(no $-\nabla\widehat{E}$)* | `0.09536` | `0.48320` | `2.45 / 4.49` | `0.05660` | `0.77286` | `0.7745 / 0.6290` | `4.06 / 16.67 / 32.37` | `0.277 / 3.049` |
| **`Θ-Net v5.0-TwoLevel-16`** | `0.09089` | **`0.02713`** | `2.65 / 5.11` | `0.04481` | **`0.05327`** | **`0.0531 / 0.0628`** | `3.62 / 18.67 / 39.61` | `0.642 / 3.345` |
| **`Θ-Net v5.0-16` / `Det16`** | `0.09103` | `0.02777` | `3.50 / 6.23` | `0.05295` | `0.12340` | `0.1236 / 0.1079` | `4.26 / 25.35 / 46.34` | `0.642 / 3.183` |
| **`Θ-Net v5.0-32`** | `0.09103` | `0.02720` | `3.53 / 6.29` | **`0.04469`** | `0.05351` | `0.0534 / 0.0633` | `6.37 / 27.20 / 49.79` | `0.643 / 3.151` |

*For `Θ-Net v5.0-Det16` (deterministic 64-bit integer tile reductions), `1,048,576`-site forward/step times are `26.91 s / 49.59 s` (`0.702 GB` active, `3.203 GB` combined), with **`0` changed output bytes across tile widths `{64, 256, 1024, 4096}`** and **`2.58 ppm` maximum discrepancy** against independent MLX CPU and PyTorch CPU execution.*

---

## 5. Complete `Θ-Net` Version Lineage (`v1.0` → `v5.0`)

| Version | Subfolder | Regime & Classical Prior Status | Key Architectural Change | Headline Accuracy | Headline M4 Pro Scaling & Parity | Principal Limitation |
|---|---|---|---|---|---|---|
| **`v1.0`** | [`v1-v2/`](v1-v2/README.md) | Hybrid (`MDS` / `SMACOF` init; `N <= 80` dense fallback) | Dual spectral QR seed, rigid stem welds, `int64` reversible coupling | `A`: `4.266 Å`; `D`: `0.2320`; `R2`: `0.0146 Å` | `32,768` fwd `641.9 ms` (`8.23 GB`); `5.86 ppm` | `N <= 80` dense fallback; classical prior dominance |
| **`v2.0`** | [`v1-v2/`](v1-v2/README.md) | Hybrid (`MDS` / `SMACOF` init; `N <= 80` dense fallback) | Two-level global+leaf Schur (`16` slots), row-tiled streaming | `A`: `4.212 Å`; `D`: **`0.2304`**; `R2`: `0.0118 Å` | `32k` fwd `134.2 ms` (`1.29 GB`); `262k` fwd `1.04 s` | `0/42` `R1` contacts; `187/188` dup trap label |
| **`v3.0`** | [`v3/`](v3/README.md) | Hybrid (`N <= 512`) + generated graph (`N > 512`) | Two-tile `16 MiB` Metal arena, `int32` shears, FP16 sliced matmul, `SM75` CUDA | `A`: **`4.205 Å`** (`#1/13`); `R2`: `0.00783 Å` | `1.05M` step `649.2 ms` (`1.12 GB`); **`10.48M` fwd `2.26 s`** | `10.48M` on generated graph; `R1` `65.7%` reflections |
| **`v4.0`** | [`v4/`](v4/README.md) | Hybrid real macro-datasets (`>98%` classical init on `M1–M4`) | Per-site fluctuations (`81,920` rank LB), covalent dihedral chirality | `R1` refl. **`18.63%`**; `R2` **`0.00664 Å`**; `7K00` `2.704 Å` | `1.05M` real scan step **`0.542 s` (`42.5 MB` buf.)**; `1.53 ppm` | Classical init did `>98%` of `M1–M4` work; `R1` `0/42` |
| **`v5-Stage2`** | [`v5/stage2-multipole/`](v5/stage2-multipole/README.md) | **100% Naked (`base = 0`, `dense_threshold = 0`)** | All-$N$ gather, 4-layer `16`-NN passing, $O(3)$ vector dipoles (pure $O(N)$) | Beat `Dense` `6/6` (`0.191` vs `0.615` `F`); `88.1%` val drop | **`1.05M` fwd `3.11 s`, step `16.51 s`, `259 MB` active**; `1.63 ppm` | `< 0.4 Å` $1/r^2$ overshoot on `1.05M` scan (`2.238` `F`) |
| **`v5.0`** | [`v5/`](v5/README.md) | **100% Naked (`base = 0`, `dense_threshold = 0`, conservative)** | Softened $(\epsilon^2+r^2)^{-1/2}$, GPU NS2 Schur inverse, `40 Å` ball stream, exact $-\nabla\widehat{E}$ | **Won `16 / 16` + `1.05M` scan** (`0.0259` `16`-case `F`; `0.0533` `1M` `F`) | `1.05M` fwd `18.7–27.2 s`, step `39.6–49.8 s`, **`642 MB` flat active** | Streamed `40 Å` cells (`5.6%` of $N^2$ @ `1M`); given 3D $\mathbf{x}_i$ only |

---

## 6. Verification, Reproducibility & Directory Map

Every `v5` release passed pre-enrollment custody checks, numerical parity checks across Metal GPU / MLX CPU / PyTorch CPU, corruption trap rejection suites, and deterministic post-lock replay at `$0.00` external cloud spend on an Apple M4 Pro (`24 GB`):

- **`v5/` (`Θ-Net v5.0`):** `12` formal `--precheck` stages (`O(3)` equivariance `< 4.4e-7`, intensive/extensive scaling, Pearlmutter `JVP+VJP` `1.15e-7`, `Det16` `0` changed bytes across `{64, 256, 1024, 4096}`, `2.58 ppm` CPU parity), **`414 / 414` identical prediction digests** on `./verify_release.py --replay`, and **`297 / 297` verified release files** (`RELEASE.sha256`: `22b05ff5063e5c94...`).
- **`v5/stage2-multipole/` (`Θ-Net v5-Stage2`):** `694 / 694` unique corruption traps rejected, `1.633 ppm` worst CPU parity, **`813 / 813` identical prediction digests** on `./verify_release.py --replay`, and **`487 / 487` verified files** (`RELEASE.sha256`: `bed013c1baa77499...`).
- **`v5/stage1-bench/` (`Θ-Net v5-Stage1`):** `1,328` arithmetic checks (`1.18 ppm` core parity), `746 / 746` unique corruption traps rejected, and `53` exact binary64 reference sums verified against finite-difference derivatives to `6.9e-12`.

```text
results/engineering/theta-net/
├── README.md                         # Master Theta-Net v5.0 documentation & v1.0-v5.0 index
├── figures/                          # Flagship Theta-Net v5.0 pure-vector PDFs & 300-DPI light/dark PNGs
│   └── archive/README.md             # Complete index to all preserved v1-v2, v3, v4, and v5 native diagrams
├── v5/                               # Latest: Theta-Net v5.0 conservative softened 3D operator
│   ├── GIT_ARCHIVE_NOTES.md          # Sealed SHA-256 digests, omitted .npz/.work note, and disclosures
│   ├── RESULTS.md, COMPARISONS.md, MATHEMATICS.md, research.md, handoff.md, RELEASE.sha256
│   ├── src/, native/, scripts/, tests/, protocol/, results/, presentation/plates/
│   ├── stage2-multipole/             # Theta-Net v5-Stage2 pure pivot-only O(N) fast operator (3.11 s @ 1.05M)
│   └── stage1-bench/                 # Theta-Net v5-Stage1 initial naked N2 benchmark & 36 baseline fits
├── v4/                               # Preserved: Theta-Net v4.0 real macro-scale benchmarks & chirality
├── v3/                               # Preserved: Theta-Net v3.0 two-tile 16 MiB Metal arena & 10.48M scaling
└── v1-v2/                            # Preserved: Theta-Net v1.0 & v2.0 complete source, checkpoints & figures
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
