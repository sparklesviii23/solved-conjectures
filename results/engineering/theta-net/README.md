# Θ-Net (v1.0) — Linear-Scaling Reversible Pair Geometry & Two-Scale Decorated Chain Solver

**Vlad-Andrei Pomirleanu** · `(c) 2026 Vlad-Andrei Pomirleanu`

**Architecture Lineage:** [1. PlanarTriMul](../planar-trimul/README.md) → [2. GMT-v1 & BMH-Net](../gauge-multipole-tensor/README.md) → [3. KBC-Net](../kbc-net/README.md) → [4. Ω-Net](../omega-net/README.md) → [5. Ω²-Net](../omega2-net/README.md) → [6. Ξ-Net](../xi-net/README.md) → [7. Σ-Net](../sigma-net/README.md) → **[8. Θ-Net (v1.0)](README.md)**

[Complete Results & Decision Table](RESULTS_THETA.md) · [Mathematical Specification](MATHEMATICS_THETA.md) · [Development Trials & Diagnostics](research.md) · [Handoff & Next Steps](handoff.md) · [Aggregate Data (`theta_measurements.json`)](results/theta_measurements.json)

---

## 1. What This Project Does and Why the Problem Is Difficult

This directory contains the complete code, mathematical derivations, pre-run SHA-256 source lock, raw per-seed measurement logs, and vector figures for **Θ-Net (`v1.0`)**.

Θ-Net studies a foundational geometric problem. Given an ordered or bonded system of $N$ sites—observed only through noisy pairwise correlation matrices, a four-symbol linear sequence (`A`, `C`, `G`, `U`) without multiple-sequence alignments, or a covalent molecular graph—predict consistent three-dimensional coordinates $X \in \mathbb{R}^{N \times 3}$ and recover long-range spatial contacts ($|i - j| \ge 12$, Euclidean distance $< 8.0\text{ Å}$).

Standard geometric deep learning splits into two incompatible regimes on this task:

1. **Dense quadratic pair models (`Dense`, `Pairmixer`) are accurate at small $N$ but hit a severe memory and runtime wall.** To enforce three-dimensional triangle consistency across triples $(i, k, j)$, a dense pair network stores an $N \times N \times c_z$ tensor ($\Theta(N^2)$ memory) and runs triangle multiplication updates ($\Theta(N^3)$ arithmetic operations). On a local Apple M4 Pro under a `10.5 GB` combined memory ceiling, a 6-block `Dense` baseline (`~762k` parameters) takes **`97.587 s` and `7.807 GB`** for one forward pass at $N = 2,048$. It fails preflight memory checks before $N = 4,096$. For full supervised training steps, `Dense` stops at $N = 256$ (`804.220 ms`, `2.903 GB`) and `Pairmixer` stops at $N = 512$ (`1,729.823 ms`, `5.104 GB`).
2. **Pure local $O(N)$ message-passing models (`EGNN`) scale to large $N$ but lose global metric consistency.** Local equivariant graph convolutions update each site only from its immediate neighborhood. At $N = 32,768$, `EGNN` completes a forward pass in `452.256 ms` (`3.186 GB`). However, without global pairwise triangulation or spectral distance projection, local coordinate nudges cannot resolve long-range frustration across a 30-unit domain (`7.512 Å` RMSD on `Benchmark A` versus `4.665 Å` for `Dense`; `0.39208` relative distance error on the 10-dimensional non-Euclidean projection test `Falsifier D`).

Θ-Net (`749,184` trainable neural parameters; `749,245` total scalars including all `61` fixed calibration and control constants) was built to bridge these two regimes on a single consumer workstation (**Apple M4 Pro**, `$0.00` external cloud expenditure) while enforcing **bit-exact cross-backend repeatability** and **part-per-million (`< 10 ppm`) forward and gradient agreement** across GPU and CPU arithmetic paths.

### Summary of Locked Outcomes (`55 PASS`, `13 FAIL`)

We evaluate Θ-Net honestly against every preregistered threshold in [`protocol/criteria.json`](protocol/criteria.json) before inspecting any held-out test coordinate. Where an idea worked, we report the exact gain. Where an idea fell short or failed, we keep the failure in the table and trace why it happened.

| Evaluation Domain | Primary Metric (`3` seeds unless noted) | Θ-Net (`v1.0`) Result | Comparison / Rank | Registered Verdict |
|---|---|---:|---|---|
| **Benchmark A** (`N = 64..256` frustrated 3D ensembles) | 3D RMSD / Distance agreement | **`4.26610 ± 0.01197 Å`** / `0.48322` | **`#1` of `11`** on RMSD (`Dense` `4.66460`, `Ω-Net` `4.41987`) | **PASS** (`a_prior >= 0.485` **FAIL**) |
| **10D Falsifier D** (`rank-12` metric projection to $\mathbb{R}^3$) | Relative distance error / Rank-5 violations | **`0.232022 ± 0.000175`** / **`0`** | **`#1` of `11`** (`Dense` `0.39806`, `Pairmixer` `0.40734`, `Σ-Net` `0.23211`) | **PASS** (`0` floor violations) |
| **R1-Scratch** (`21` distinct 4-symbol chains, `N = 42..267`) | Proper $\mathrm{SO}(3)$ RMSD / Reflections | **`19.9682 ± 0.0566 Å`** / **`26.09%`** | **`#1` of `5`** on RMSD, agreement (`0.4039`), bond MAE (`0.5219 Å`), reflections | **PASS** |
| **R1-Scratch Contacts** (`< 8.0 Å`, $\|i - j\| \ge 12$, zero alignment) | Grouped hits / Micro-F1 | **`30` hits** (`8.40` uniform) / **`0.01206`** | **`#1` of `5`** on F1 (`3.57×` uniform; coaxial welds `14.71%` precision, `53.23×` uniform) | **PASS** (`raw hits > 65` **FAIL**) |
| **R1 Historical Split** (`9` short 4-symbol chains, `N = 45..52`) | Grouped hits / Proper $\mathrm{SO}(3)$ RMSD | **`0` hits** (`0.205` uniform) / `16.0297 Å` | `#3` of `5` on RMSD (`Σ-Net` `15.4395 Å`), `45.10%` reflections | **FAIL** (`9` `R1` checks failed) |
| **R2 Molecular Graphs** (`500` held-out `QM9` test molecules) | Proper $\mathrm{SO}(3)$ RMSD / Bond MAE | **`1.17932 Å`** / **`0.014616 Å`** | `#2` of `5` (`Σ-Net` `1.17827 Å` / `0.014599 Å`; `Dense` `1.1840 Å` / `0.27846 Å`) | **PASS** value (`#1` rank **FAIL**) |
| **Linear Scaling** (`N = 256` to `32,768`, eager FP32) | Forward latency / Full Adam+EMA update | **`641.896 ms`** / **`2,404.331 ms`** | Log-log slopes **`1.0081`** (fwd) and **`0.9829`** (step); `2,506×` faster than `Dense` at `2,048` | **PASS** (`3.551 GB` fwd / `8.231 GB` step) |
| **Numerical Verification** (Metal GPU, MLX CPU, PyTorch CPU) | `144` directional checks / Subnormals | **`5.86 ppm`** out / **`4.70 ppm`** grad | **`675 / 675` tests**, `16,777,214` subnormals (`0` bit errors), `3,009 / 3,009` byte replays | **PASS** |

---

## 2. Where We Started and What Changed Across 11 Architectures

Θ-Net was not designed in a single jump. Beginning from low-rank planar triangle multiplication ([`PlanarTriMul`](../planar-trimul/README.md)), it is the eighth 3D coordinate architecture in an eleven-model benchmark sequence (`3` external baselines + `8` successive mathematical iterations), all tested on the same frozen data splits and parameter scale (`~746k–764k` parameters). Understanding what failed in each earlier model explains why every piece of Θ-Net exists:

1. **External Baselines (`Dense`, `Pairmixer`, `EGNN`):**
   - `Dense` (`O(N^3)` explicit triangle updates + spectral MDS readout) established the dense pair baseline (`4.665 Å` on `A`, `17.795 Å` on `R1`, `1.184 Å` on `R2`), but failed on `10D Falsifier D` (`0.39806`) and exhausted memory after $N = 2,048$ (forward) and $N = 256$ (training update).
   - `Pairmixer` improved `A` RMSD to `4.442 Å` and reduced `N = 2,048` forward latency to `11.954 s`, yet still scaled super-quadratically, failed `Falsifier D` (`0.40734`), and stopped training updates after $N = 512$.
   - `EGNN` gave true linear forward speed (`30.023 ms` at $N = 2,048$; `452.256 ms` at $N = 32,768$), but lacked global distance triangulation (`7.512 Å` on `A`, `#11` of `11`).
2. **`GMT-v1` (Gauge Multipole Tensor v1 — `6.781 Å` on `A`, `19.073 s` at $N = 32,768$, [`../gauge-multipole-tensor`](../gauge-multipole-tensor/README.md)):**
   - *What we tried:* Replaced the $N \times N$ pair matrix with k-d tree multipole expansions, associative fiber couplings, and local coordinate steps.
   - *What broke:* Three bottlenecks emerged. First, checking pairwise correlations one isolated site at a time drowned weak segment-level contact signals under per-site noise (`49%` contact recovery vs. `98%` for `Dense`). Second, small local coordinate nudges (`0.25` units per block) could not transport rigid segments across a 30-unit box. Third, rebuilding k-d trees on the CPU inside the forward pass broke gradients and inflated the scaling exponent to `1.250`.
3. **`BMH-Net` (Bose–Minkowski Holographic Tensor — `6.400 Å` on `A`, `3.663 s` at $N = 32,768$, [`../gauge-multipole-tensor`](../gauge-multipole-tensor/README.md)):**
   - *What changed:* Moved all locality-sensitive hashing, neighbor-of-neighbor expansion, and kernel interactions onto the GPU (`forward slope 0.927`, `5.2×` faster at $N = 32,768$).
   - *What broke:* Random-feature coordinate forces caused gradient spikes unless detached, and local updates still missed global distance geometry (`6.400 Å` on `A`, `0.39353` on `D`).
4. **`KBC-Net` (Krein–Schoenberg Bipartite Cross Network — `4.510 Å` on `A`, `0.24028` on `D`, [../kbc-net](../kbc-net)):**
   - *What changed:* Represented the implicit pair matrix through `8` shared pivot rows, `8` shared pivot columns, and sparse dynamic residual edges, paired with closed-form gather adjoints for restricted triangle contractions and global Guttman stress majorization.
   - *What worked and what broke:* `KBC-Net` cut `Benchmark A` RMSD from `6.400 Å` to `4.510 Å` (`#1` agreement at `0.49507`) and cut `Falsifier D` error from `0.39353` to `0.24028`. However, it still trailed `Pairmixer` on `A` RMSD (`4.442 Å`), failed strict cross-hardware FP32 gradient parity (`0.202` max relative gradient discrepancy caused by ill-conditioned pivot matrix inversion and non-associative floating-point reductions), and recovered `0 / 52` long-range contacts on `R1`.
5. **`Ω-Net` (Dyadic Common-Grid & Reversible Integer Shears — `4.420 Å` on `A`, `15.678 Å` on `R1`, `1.183 Å` on `R2`, [`../omega-net`](../omega-net/README.md)):**
   - *What changed:* Replaced floating-point reductions with order-independent **30-bit dyadic integer grid sums**, replaced activation-storing residual layers with **algebraically reversible shears over $\mathbb{Z}/2^{64}\mathbb{Z}$**, stabilized small-matrix solves via explicit **augmented Householder QR**, added signed-volume chirality checks, and preconditioned chain backbones with an $O(N)$ tridiagonal-Woodbury solver.
   - *What worked and what broke:* Reached `4.41987 Å` on `Benchmark A` and passed initialized/fitted GPU parity, yet drifted to `0.25549` on `Falsifier D` and remained at `0` excess grouped hits on `R1`.
6. **`Ω²-Net` (Capped Sinkhorn Transport & Exact Integer Interval Proof — `4.699 Å` on `A`, `1.668 s` at $N = 32,768$, [`../omega2-net`](../omega2-net/README.md)):**
   - *What changed:* Introduced low-rank Sinkhorn valence transport for contact pairing. During verification, an exact $10^{30}$-scale integer interval proof uncovered a counterexample showing that four raw Sinkhorn iterations can exceed a `0.5` site capacity bound (`0.519844 > 0.5`). We derived a symmetric double-sided diagonal cap (`S' = T S T`) that guarantees `<= 0.5` (`0.484204` on the counterexample) in linear time.
   - *What broke:* Simplifying the pair update by removing explicit triangle contractions and spectral seeding degraded `A` RMSD to `4.699 Å` and `D` error to `0.36617`.
7. **`Ξ-Net` (Nilpotent Jet & Ihara Cycle Trunk — `4.845 Å` on `A`, `0.23365` on `D`, `964.671 ms` at $N = 32,768$, [`../xi-net`](../xi-net/README.md)):**
   - *What changed:* Restored eigenvalue shrinkage on `D` (`0.23365`) and pushed $N = 32,768$ forward inference below `1.0 s` (`964.671 ms`) with full 32,768-site training steps (`3.954 s`, `8.491 GB`).
   - *What broke:* Splitting the fixed `~750k` parameter budget across multi-component jet channels starved the primary pair representation on `Benchmark A` (`4.845 Å`).
8. **`Σ-Net` (Sub-Millisecond C++ Stack Partition, Fatgraph Cohomology & 4-Sheet Rigid Cylinder Origami — `4.421 Å` on `A`, `0.23211` on `D`, `15.440 Å` on `R1`, `1.178 Å` on `R2`, [`../sigma-net`](../sigma-net/README.md)):**
   - *What changed:* Unified the reversible 32-slot pair sheaf with a `< 0.7 ms` compiled C++ cooperative stack partition, planar fatgraph boundary cycles, unimodular dual-cut cohomology ($B R^\top = I_m$), a 4-sheet rigid Cayley cylinder origami solver, and 4-frame James–Stein shrunk spectral majorization.
   - *What worked and what still failed:* `Σ-Net` ranked `#1` on `Falsifier D` (`0.23211`), `#1` on `R1` RMSD (`15.440 Å`), `#1` on `R2` RMSD (`1.17827 Å`) and bond MAE (`0.01460 Å`, `19×` lower bond error than `Dense`), and ran $N = 32,768$ forward in `713.274 ms`. Yet it missed `#1` on `Benchmark A` by `0.00085 Å` (`4.42072` vs. `4.41987`) and still scored `0 / 52` on `R1` long-range contacts (`5` hits vs. `9.31` uniform expected on `R1-Scratch`).
   - *Diagnostic autopsy of `Σ-Net`:* Auditing the contact shortlist revealed four structural bugs:
     1. Restricting candidates to same-face planar (`genus = 0`) pairs banned stem-to-stem contacts (`~50%` of real 3D tertiary contacts).
     2. Pulling antiparallel duplex centers (`15.15 Å` apart across the double helix) toward a `5.8 Å` contact target fought helical geometry (`0%` of Watson–Crick base pairs lie below `8.0 Å`; actual `< 8.0 Å` contacts sit shifted `5'` by half a helical pitch across the major groove).
     3. Enforcing vertex-disjoint single-edge selection threw away 2D shared-vertex contact clusters.
     4. Sixty of the 64 sequence fluctuation modes were deterministic discrete-cosine waves rather than sequence-driven thermodynamic modes.
9. **`Θ-Net` (`v1.0`, this release):**
   - Introduces a **dual Krein–Schoenberg Householder-QR + polar-aligned spectral seed** for `Benchmark A` (`4.26610 Å`, `#1` of `11`), retains **4-frame shrunk covariance majorization** on `D` (`0.23202`, `#1` of `11`), and replaces planar single-edge chain rules with **two-scale decorated Teichmüller–Thurston geometry**: $\mathrm{SE}(3)$ flush coaxial cylinder welds, soft hyperbolic face laminations, chiral $5'$ half-pitch major-groove projection, a full-rank (`rank 64`) sequence fluctuation ensemble, a two-chart proper $\mathrm{SO}(3)$ handedness vote, and 2D Ising $3 \times 3$ contact plaquettes.

![11-Generation Accuracy and Latency Pareto Frontier](figures/fig1_lineage_pareto_light.png)
*Plate 1 — Eleven-architecture accuracy and speed frontier on Apple M4 Pro. Formats: [Light PNG (300 DPI)](figures/fig1_lineage_pareto_light.png) · [Dark PNG (300 DPI)](figures/fig1_lineage_pareto_dark.png) · [Vector PDF](figures/fig1_lineage_pareto_light.pdf).*

---

## 3. How Θ-Net Works Under the Hood (Step-by-Step Mathematical Walkthrough)

Every formula below corresponds directly to an executable module in [`src/theta/`](src/theta/) and [`core/src/omega/`](core/src/omega/). Full proofs and finite-precision error bounds appear in [`MATHEMATICS_THETA.md`](MATHEMATICS_THETA.md).

### 3.1 Sparse 32-Slot Pair Sheaf & Restricted Triangle Contractions ([`src/theta/sheaf.py`](src/theta/sheaf.py), [`core/src/omega/linalg.py`](core/src/omega/linalg.py))

Instead of allocating an $N \times N \times 64$ pair array, Θ-Net represents pairwise state in two regimes:

- **Small graphs ($N \le 80$):** Uses an exact dense pair quotient so small molecules (`R2`, $N = 16..24$) and short chains incur zero sparse-indexing overhead.
- **General graphs ($N > 80$):** Assigns each site $i \in \{0, \dots, N-1\}$ a fixed budget of **`32` directed pair slots** across `64` channels (`shape = (N, 32, 64)`, only `268.4 MB` in FP32 at $N = 32,768$):
  - `8` **pivoted-Cholesky Schur anchor columns** selected from the input Gram/correlation field,
  - `8` **symmetric transpose anchor rows**, and
  - `16` **symmetric local and dynamic top-residual neighbor slots** (including covalent backbone neighbors and shortlisted contact candidates).

To propagate triangle consistency across $(i, k, j)$ in $\Theta(N)$ time, restricted triangle products contract active neighbor slots and low-rank pivot factors through a regularized $8 \times 8$ anchor block $W$. Because $W$ can become nearly singular during training, naive `float32` Cholesky or LU inversion amplifies rounding noise. Θ-Net instead solves the damped least-squares system

$$\min_{Z} \left\| \begin{pmatrix} W \\ \sqrt{\lambda}\, I_8 \end{pmatrix} Z - \begin{pmatrix} I_8 \\ 0 \end{pmatrix} \right\|_F^2, \qquad \lambda = 4 \times 10^{-4}\left(\frac{\|W\|_F^2}{8} + 10^{-9}\right),$$

using explicit **Householder reflectors** followed by symmetrization $\tfrac{1}{2}(Z + Z^\top)$. Every pivot eigenvalue $t$ receives the smooth bounded multiplier $t / (t^2 + \lambda)$ with magnitude at most $1 / (2\sqrt{\lambda})$.

### 3.2 Exact 30-Bit Dyadic Common-Grid Reductions & Reversible $\mathbb{Z}/2^{64}\mathbb{Z}$ Trunk ([`src/theta/trunk.py`](src/theta/trunk.py), [`src/theta/metal.py`](src/theta/metal.py), [`core/src/omega/dyadic.py`](core/src/omega/dyadic.py))

Floating-point addition $(a + b) + c \neq a + (b + c)$ depends on GPU thread scheduling. Across `6` trunk blocks, tiny thread-order differences ordinarily cascade into `10^-2`–`10^-1` gradient drift between Apple Metal and CPU execution. Θ-Net eliminates order dependence through two mechanisms:

1. **Order-independent 30-bit dyadic integer common-grid readout ([`core/src/omega/grid_word.py`](core/src/omega/grid_word.py)):** For any live block of finite `binary32` values, compute the shared block exponent $e = 1 + \lfloor \log_2 \max |x| \rfloor$ and grid quantum $\Delta = 2^{e - 30}$ (with $e = 0$ for an all-zero block). Truncate each entry to a signed integer $a = \operatorname{trunc}(x / \Delta)$ satisfying $|a| < 2^{30}$. For up to $m < 2^{33}$ terms, the 64-bit integer sum $\sum a$ never overflows $2^{63}$ and is **strictly associative and independent of summation order**. Rounding the integer mean to nearest-even and scaling by $\Delta$ preserves every single one of the **`16,777,214` signed nonzero `binary32` subnormal bit patterns** across all `23` mantissa bands with **`0` bit errors** on Metal GPU, MLX CPU, and PyTorch CPU.
2. **Reversible Hamiltonian shears over $\mathbb{Z}/2^{64}\mathbb{Z}$ ([`src/theta/trunk.py`](src/theta/trunk.py), [`core/src/omega/flow.py`](core/src/omega/flow.py)):** Each trunk stage splits the `64` pair channels into two 32-channel halves $(u, v)$ quantized onto a fixed integer ring and applies four alternating additive shear couplings:

   $$u' = u + F_1(v), \qquad v' = v + G_1(u'), \qquad u'' = u' + F_2(v'), \qquad v'' = v' + G_2(u'').$$

   Inverting the four steps in reverse order ($v' = v'' - G_2(u'')$, $u' = u'' - F_2(v')$, etc.) recovers the input algebraically. Custom fused Metal gather and transpose-gather kernels ([`src/theta/metal.py`](src/theta/metal.py)) evaluate sparse neighbor contractions and their closed-form backward adjoints without slow atomic scatter bottlenecks.

### 3.3 Dual Krein–Schoenberg Spectral Seed & Tethered Elastic Flow for `Benchmark A` ([`src/theta/spectral.py`](src/theta/spectral.py), [`src/theta/flow.py`](src/theta/flow.py))

On `Benchmark A`, an ensemble correlation matrix encodes noisy pairwise affinities across rigid helical segments connected by nested chords. Starting relaxation solely from a local covariance scaffold (`X_initial`) traps longer structures in compressed local minima. Θ-Net resolves global placement before local spring relaxation:

1. **Double-centered Krein–Schoenberg operator:** Given predicted pairwise distances $D_0$ and centering projector $J = I - \tfrac{1}{N}\mathbf{1}\mathbf{1}^\top$, form the Schoenberg operator $B = -\tfrac{1}{2} J D_0^{\circ 2} J$. For exact Euclidean distances, $B = X X^\top$ is positive semidefinite of rank at most `3`; for noisy neural predictions, $B$ is an indefinite symmetric operator on a Krein space.
   - For $N \le 512$, $B$ acts directly.
   - For $N > 512$ (up to $N = 32,768$), Θ-Net never materializes $D_0^{\circ 2}$. Using `8` anchor columns $C \in \mathbb{R}^{N \times 8}$, their regularized Householder inverse $W_\lambda^\dagger$,factor $H = C W_\lambda^\dagger$, and sparse neighbor residuals $E_{ij} = D_{0,ij}^2 - (H C^\top)_{ij}$, the operator acts on any 3-column frame $v \in \mathbb{R}^{N \times 3}$ in **$\Theta(N)$ time and memory**:

     $$B_{\mathrm{rep}} v = -\tfrac{1}{2} J \bigl( H (C^\top J v) + E J v \bigr).$$

2. **Two shifted Householder-QR subspace steps with quadratic defect cancellation:** Starting from $Q_0 = J X_{\mathrm{initial}}$, apply two thin Householder-QR iterations on $(B + \rho I) Q_k$ with shift $\rho = 0.16 \|Q_0\|_F^2$, followed by Newton–Schulz orthonormal polishing $Q \leftarrow Q + \tfrac{1}{2} Q(I - Q^\top Q)$ (which cancels first-order FP32 orthogonality error $E = Q^\top Q - I$, leaving $-\tfrac{3}{4} E^2 + \tfrac{1}{4} E^3$) and smooth positive Rayleigh scaling.
3. **Five Frobenius-balanced polar alignment steps:** To blend the spectral frame $X_{\mathrm{spec}}$ with $X_{\mathrm{initial}}$ without mirror reflections or frame rotation mismatch, adjust the third column sign so $\det(Q_0^\top X_{\mathrm{spec}}) > 0$ and run `5` scaled inverse-transpose polar steps (Higham, 1986):

   $$M_{k+1} = \frac{1}{2}\left(g_k M_k + \frac{1}{g_k} M_k^{-\top}\right), \qquad g_k = \left(\frac{\|M_k^{-\top}\|_F}{\|M_k\|_F}\right)^{1/2}.$$

   This converges quadratically to the proper rotation $R \in \mathrm{SO}(3)$ aligning $X_{\mathrm{spec}}$ to $Q_0$, yielding the blended frame $X_{\mathrm{seed}} = X_{\mathrm{initial}} + \alpha (X_{\mathrm{spec}} R^\top - Q_0)$ (`3` learned log-radius scalars calibrate initial scale vs. $N$).
4. **Tethered screened relaxation:** Four tridiagonal-Woodbury screened displacement sweeps with bounded rational force $(u - 1)/(0.82 u + 1.18)$ for $u = (d_0^2 + 1)/(r^2 + 1)$, followed by two local spring sweeps, refine final 3D coordinates.

### 3.4 Four-Frame Shrunk Covariance Majorization for `10D Falsifier D` ([`src/theta/priors.py`](src/theta/priors.py), [`src/theta/model.py`](src/theta/model.py))

`Falsifier D` tests whether a model genuinely projects high-dimensional non-Euclidean metric observations onto $\mathbb{R}^3$ rather than memorizing 3D templates. Targets are generated in $\mathbb{R}^{10}$, so their squared-distance matrices $Y$ have rank `12`, whereas any $N$ points in $\mathbb{R}^3$ have squared-distance matrix $b\mathbf{1}^\top + \mathbf{1}b^\top - 2 X X^\top$ of **rank at most `5`**. By the Eckart–Young–Mirsky theorem, every 3D coordinate predictor must obey the strict per-target relative squared-distance floor

$$\frac{\|Y - F\|_F}{\|Y\|_F} \ge \frac{\left(\sum_{j > 5} \sigma_j(Y)^2\right)^{1/2}}{\|Y\|_F} \approx 0.1786.$$

Θ-Net extracts the top `10` covariance eigenpairs of the observed mode field, applies James–Stein-style finite-sample eigenvalue shrinkage with weight $h = N / (N + 208)$:

$$\tilde{\lambda}_k = \max\bigl((1 - h)(s_k - 0.09) + h N / 10,\ 10^{-5}\bigr),$$

initializes `4` candidate 3D frames across distinct angular powers, runs `12` Guttman stress majorization updates with exact closed-form scale dilation $a = \langle D, Y \rangle_F / \|D\|_F^2$ on each frame, and selects the frame of lowest observed stress residual—without ever peeking at the target distances.

### 3.5 Two-Scale Decorated Teichmüller–Thurston Chain Geometry (`R1` and `R1-Scratch`)

For four-symbol linear chains (`A`, `C`, `G`, `U`, zero alignment input), Θ-Net models folding at two coupled geometric scales: **rigid Euclidean duplex cylinders** ($K = 0$) joined across **negatively curved hyperbolic junction faces** ($K < 0$).

1. **Sub-millisecond C++ cooperative stack partition & fatgraph cohomology ([`src/theta/partition.cpp`](src/theta/partition.cpp), [`src/theta/ribbon.py`](src/theta/ribbon.py)):**
   A compiled C++ dynamic program (`native/partition.dylib`, worst per-input median **`0.629 ms`**) computes cooperative base-stacking partition functions, marginal open probabilities $a_i$, and a planar secondary-structure skeleton $\mathcal{S}_0$ (`width-96` banded grammar for $N > 300$). Expanding sites into directed half-edges turns $\mathcal{S}_0$ into a ribbon fatgraph whose boundary cycles define open loop faces and whose spanning-tree complement defines a **unimodular dual-cut cohomology basis** ($B R^\top = I_m$).
2. **Flush $\mathrm{SE}(3)$ coaxial cylinder welds ([`src/theta/holonomy.py`](src/theta/holonomy.py)):**
   Each duplex stem of radius $r$, axial rise $p$, and twist $\omega$ is parameterized by the screw generator $T = (R_z(\omega), p e_z) \in \mathrm{SE}(3)$, whose intra-strand covalent step is

   $$s = \sqrt{4 r^2 \sin^2(\omega / 2) + p^2} \approx 5.90\text{ Å}.$$

   When two stems meet across an exterior or multi-branch face via a direct 1-step covalent bridge (`gap = 1`) on one strand, continuing the helical screw increment across the seam automatically places the **opposite junction strands** ($|i - j| \ge 12$) at distance $s \approx 5.90\text{ Å} < 8.0\text{ Å}$ while preserving every internal stem distance. An acyclicity check joins components along a spanning forest so rigid frames never over-constrain a closed loop.
3. **Soft hyperbolic face laminations & double-sided capped Sinkhorn transport ([`src/theta/teichmuller.py`](src/theta/teichmuller.py), [`src/theta/capacity.py`](src/theta/capacity.py)):**
   Inside each open loop face, unoccupied boundary sites are mapped to the ideal boundary of the Poincaré upper half-plane $(dx^2 + dy^2)/y^2$ ($K = -1$). A cyclic non-crossing dynamic program $F(l, r)$ selects soft intra-face chords $(a, b)$ whose Penner–Thurston decorated horocycle length is

   $$\ell_{ab} = \log \frac{(b - a)^2}{h_a h_b},$$

   inserting soft metric shortcuts $\ell_{ab} / 5.9$ without stiffening loop sites into fake rigid cylinders. Globally, unpaired site valence $u_i \in [0, 1/2]$ is transported across `8`-factor antiparallel pairing kernels $K = A B^\top$ using `4` factored Sinkhorn iterations followed by **symmetric double-sided diagonal capping** $S' = T S T$ with $t_i = \min(1, u_i / (\sum_j S_{ij} + 10^{-8}))$. Exact $10^{30}$-scale integer interval arithmetic ([`results/qualification.json`](results/qualification.json)) certifies that raw 4-step Sinkhorn violates the `0.5` bound (`0.519844 > 0.5`), whereas $S' = T S T$ strictly satisfies $\sum_j S'_{ij} \le u_i \le 0.5$ (`0.484204`) and matches the explicit dense reference within `4.66 × 10^-8`.
4. **Chiral $5'$ half-pitch screw offset & rank-64 fluctuation ensemble ([`src/theta/ensemble.py`](src/theta/ensemble.py)):**
   Across an antiparallel double helix, paired rung centers sit **`15.15 Å`** apart (`0%` lie below `8.0 Å`). True `< 8.0 Å` contacts occur across the major groove when two strands are shifted toward their $5'$ ends by roughly half a helical pitch. Θ-Net therefore reserves unshifted antiparallel duplex centers at target `15.15 Å`, and projects tertiary short-contact log-odds strictly through the chiral $5'$ offset lattice $\mathcal{G} = \{-1, -2\} \times \{-4, -5, -6\}$ across all four topological sectors (`terminal–terminal`, `stem–stem`, `stem–loop`, `loop–loop`). Simultaneously, `8` symmetric/antisymmetric pairing modes plus `8` sequence lags $(-5, -3, -1, 0, 1, 2, 4, 6) \times 7$ bilinear, phase-contrast, escort, face-occupancy, and normalized dual-cut channels construct a **`64`-mode fluctuation field of full matrix rank `64`** in **`0.861 ms`** (replacing `Σ-Net`'s rank-4 cosine stub).
5. **Two-chart proper $\mathrm{SO}(3)$ orientation vote & 4-sheet 2D Ising plaquettes ([`src/theta/chirality.py`](src/theta/chirality.py), [`src/theta/plaquette.py`](src/theta/plaquette.py), [`src/theta/origami.py`](src/theta/origami.py)):**
   Before relaxation, Θ-Net fits right-handed stem cylinders to both global handedness candidates ($X$ and $-X$) via proper Kabsch rotations ($\det R = +1$) and selects global chirality by combining pre-fit template residuals with local and stem-centroid signed tetrahedral volumes $(x_j - x_i) \cdot ((x_k - x_i) \times (x_l - x_i))$, evaluated via cancellation-free differences $(b - a)(b + a - 2p)$.
   For tertiary contact recruitment, single disjoint edges are replaced by **2D $3 \times 3$ Ising contact plaquettes**:

   $$\tilde{h}_{ij} = h_{ij} + J_\parallel \sum_{d = \pm 1} (v_{i+d, j+d} + v_{i+d, j-d}) + J_\square \sum_{|d| + |e| = 1} v_{i+d, j+e},$$

   allowing up to `9` cooperative contacts (`local degree <= 3`, verified on a planted 4-contact $2 \times 2$ fixture closed to `6.414 Å < 7.5 Å`). Four relaxation sheets (`Sheet m` activating the top $m \in \{0, 1, 2, 3\}$ plaques) solve the exact $r \times r$ ($r \le 27$) Schur complement $Z = Q^{-1} A (\eta I + A^\top Q^{-1} A)^{-1} b$ via `10`-step quadratic Newton–Schulz inversion, apply rigid-body Cayley rotations $R v = v + \tfrac{2}{1 + q^\top q}(C + C^2) v$ ($C v = q \times v$, $\det R = +1$) to stems, and pick the lowest-energy sheet.

![Teichmüller Contact Funnel, Chiral Screw Offset, and Bootstrap Intervals](figures/fig2_teichmuller_contacts_light.png)
*Plate 2 — Multi-stage long-range contact enrichment funnel, chiral $5'$ half-pitch offset and flush coaxial weld geometry, 5-method test F1, 95% cluster-bootstrap excess-hit intervals, and fixed-state validation ablations. Formats: [Light PNG (300 DPI)](figures/fig2_teichmuller_contacts_light.png) · [Dark PNG (300 DPI)](figures/fig2_teichmuller_contacts_dark.png) · [Vector PDF](figures/fig2_teichmuller_contacts_light.pdf).*

---

## 4. Complete Measured Results

All `23` locked evaluation jobs (`15` timed training runs across `5` tasks $\times$ `3` seeds + `8` scaling orders from $N = 256$ to $32,768$) ran sequentially in isolated single-device processes on an **Apple M4 Pro** (`FP32`, `$0.00` external compute) after locking the 316-file pre-run inventory (`032786fef8f99c27d76af89895498ebcd0db8833601cc10cac75e506ee90b265`).

### 4.1 Eleven-Architecture Joint Accuracy (`Benchmark A` and `10D Falsifier D`)

Wall-clock training budgets per seed are `600 s` on `Benchmark A` (`190` train / `48` val / `72` test graphs, $N = 64..256$) and `300 s` on `Falsifier D` (`128` train / `24` val / `32` test graphs, $N = 64..128$, target squared-distance rank `12`). Checkpoint selection maximizes unrounded validation distance agreement on `A` and minimizes validation relative distance error on `D`.

| Architecture | `A` Seeds | `A` 3D RMSD (Å) ↓ | `A` Rank | `A` Agreement ↑ | `D` Seeds | `D` Rel. Distance Error ↓ | `D` Rank | `D` Rel. Squared Error ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Θ-Net (`v1.0`)** | 3 | **`4.266102 ± 0.011969`** | **`1`** | `0.48322 ± 0.00281` | 3 | **`0.2320219 ± 0.0001752`** | **`1`** | `0.389155 ± 0.000348` |
| `Σ-Net` | 3 | `4.420723 ± 0.025032` | `3` | `0.48564 ± 0.00412` | 3 | `0.2321118 ± 0.0001917` | `2` | `0.389105 ± 0.000827` |
| `Ω-Net` | 3 | `4.419874 ± 0.032205` | `2` | `0.48099 ± 0.00256` | 3 | `0.2554927 ± 0.0007976` | `5` | `0.409012 ± 0.001647` |
| `Pairmixer` | 3 | `4.441626 ± 0.123986` | `4` | `0.44172 ± 0.00443` | 3 | `0.4073435 ± 0.0056150` | `11` | `0.584554 ± 0.006129` |
| `KBC-Net` | 3 | `4.509652 ± 0.060022` | `5` | **`0.49507 ± 0.00068`** | 3 | `0.2402789 ± 0.0003418` | `4` | **`0.382409 ± 0.000590`** |
| `Dense` | 3 | `4.664601 ± 0.233498` | `6` | `0.43857 ± 0.00202` | 3 | `0.3980561 ± 0.0259517` | `9` | `0.570117 ± 0.037165` |
| `Ω²-Net` | 3 | `4.699321 ± 0.022107` | `7` | `0.42753 ± 0.00261` | 3 | `0.3661728 ± 0.0120391` | `6` | `0.581383 ± 0.016779` |
| `Ξ-Net` | 3 | `4.845202 ± 0.132637` | `8` | `0.42418 ± 0.00529` | 3 | `0.2336532 ± 0.0001019` | `3` | `0.388950 ± 0.000179` |
| `BMH-Net` | 3 | `6.399805 ± 0.108521` | `9` | `0.37360 ± 0.02402` | 1 | `0.3935320` *(single)* | `8` | `0.628960` *(single)* |
| `GMT-v1` | 3 | `6.780747 ± 0.748673` | `10` | `0.36733 ± 0.05477` | 1 | `0.4013632` *(single)* | `10` | `0.670759` *(single)* |
| `EGNN` | 3 | `7.512172 ± 1.418795` | `11` | `0.31748 ± 0.05771` | 3 | `0.3920841 ± 0.0054381` | `7` | `0.637407 ± 0.016748` |

Every individual `Falsifier D` prediction across all three Θ-Net seeds (`4.2578 / 4.2607 / 4.2798 Å` on `A`; `0.23184 / 0.23204 / 0.23219` on `D`) exceeded the theoretical rank-5 Eckart–Young squared-distance floor (`mean floor 0.17859`, minimum positive margin `+0.18072`, **`0` rank-bound violations**).

### 4.2 Symmetric Public 3D Geometry (`R1`, `R1-Scratch`, and `R2`)

All five methods below were trained under an identical `60 s` wall-clock budget per seed (`3` seeds each) on Apple M4 Pro. Every reported RMSD on public benchmarks uses **proper $\mathrm{SO}(3)$ rotation** ($\det R = +1$, Kabsch alignment without mirror reflection). The reflection column records the fraction of test structures whose unrestricted orthogonal Procrustes fit had negative determinant ($\det = -1$, where `50%` indicates random global handedness).

| Benchmark (`Test Set`) | Method | Proper $\mathrm{SO}(3)$ RMSD (Å) ↓ | Rank | Distance Agreement ↑ | Pair MAE (Å) ↓ | Bond Length MAE (Å) ↓ | Steric Overlap ↓ | Mirror Reflections ↓ |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| **`R1`** (`34` entries, `9` distinct chains, $N = 45..52$) | `Dense` | `17.7949 ± 0.4509` | `5` | `0.2001 ± 0.0062` | `9.2455` | `2.31068` | `0.28%` | `75.49%` |
| | `Pairmixer` | `16.7200 ± 0.5708` | `4` | `0.2048 ± 0.0237` | `9.1569` | `2.35034` | `0.41%` | `35.29%` |
| | `Ω-Net` | `15.6779 ± 0.0244` | `2` | `0.3502 ± 0.0023` | `7.8651` | `1.31532` | `0.10%` | `51.96%` |
| | `Σ-Net` | **`15.4395 ± 0.0492`** | **`1`** | **`0.4791 ± 0.0012`** | **`6.6822`** | `0.52384` | **`0.04%`** | **`15.69%`** |
| | **Θ-Net** | `16.0297 ± 0.5138` | `3` | `0.4608 ± 0.0058` | `7.0366` | **`0.47986`** | `0.06%` | `45.10%` |
| **`R1-Scratch`** (`23` entries, `21` distinct chains, $N = 42..267$) | `Dense` | `22.6067 ± 0.3029` | `5` | `0.1990 ± 0.0046` | `13.5817` | `2.28831` | `0.23%` | `47.83%` |
| | `Pairmixer` | `22.5234 ± 0.0992` | `4` | `0.2059 ± 0.0039` | `13.4224` | `2.20782` | `0.22%` | `40.58%` |
| | `Ω-Net` | `21.2870 ± 0.1531` | `2` | `0.2846 ± 0.0085` | `12.7400` | `1.93371` | `0.30%` | `44.93%` |
| | `Σ-Net` | `21.4469 ± 0.0265` | `3` | `0.3966 ± 0.0003` | **`10.3496`** | `0.53421` | `0.05%` | `73.91%` |
| | **Θ-Net** | **`19.9682 ± 0.0566`** | **`1`** | **`0.4039 ± 0.0025`** | `10.4564` | **`0.52189`** | **`0.04%`** | **`26.09%`** |
| **`R2`** (`500` held-out `QM9` molecules, $N = 16..24$, zero shared scaffolds) | `Dense` | `1.1840 ± 0.0040` | `5` | `0.9160 ± 0.0010` | `0.3796` | `0.27846` | `3.92%` | `52.27%` |
| | `Pairmixer` | `1.1831 ± 0.0299` | `3` | `0.9170 ± 0.0023` | `0.3766` | `0.27641` | `3.88%` | `51.73%` |
| | `Ω-Net` | `1.1833 ± 0.0092` | `4` | `0.9217 ± 0.0012` | `0.3712` | `0.15445` | `0.01%` | `33.73%` |
| | `Σ-Net` | **`1.1783 ± 0.0042`** | **`1`** | **`0.9290 ± 0.00003`** | **`0.3057`** | **`0.01460`** | **`0.01%`** | **`30.67%`** |
| | **Θ-Net** | `1.1793 ± 0.0049` | `2` | `0.9289 ± 0.00010` | `0.3058` | `0.01462` | **`0.01%`** | `30.80%` |

![Public 3D Geometry Across R1, R1-Scratch, and R2](figures/fig3_public_geometry_light.png)
*Plate 3 — Symmetric 60-second public 3D geometry benchmarks (`R1`, `R1-Scratch`, `R2`) across five methods (`3` seeds each). Formats: [Light PNG (300 DPI)](figures/fig3_public_geometry_light.png) · [Dark PNG (300 DPI)](figures/fig3_public_geometry_dark.png) · [Vector PDF](figures/fig3_public_geometry_light.pdf).*

### 4.3 Five-Stage Long-Range Contact Audit (`< 8.0 Å`, $|i - j| \ge 12$)

To avoid inflating statistics when a single sequence has multiple experimental coordinate realizations, the primary audit **groups by distinct sequence digest** (`9` distinct test sequences in `R1`; `21` distinct test sequences in `R1-Scratch`), pooling counts across the `3` seeds and comparing against an exact hypergeometric finite-population uniform control matched to each prediction's call count $q$ over the $U = (N - 11)(N - 12)/2$ admissible pairs:

| Dataset & Method / Funnel Stage | Calls $q$ | True Pairs $P$ | True Hits $H$ | Uniform Expected $\mathbb{E}[H]$ | Enrichment $H / \mathbb{E}[H]$ | Precision | Recall | Micro-F1 | 95% Cluster-Bootstrap Excess Hits |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **`R1-Scratch` (`21` distinct inputs) — Final 3D Calls** | | | | | | | | | |
| `Dense` | `19,813` | `1,347` | `33` | `46.10` | `0.72×` | `0.17%` | `2.45%` | `0.00312` | `[-34.46, +8.15]` |
| `Pairmixer` | `17,487` | `1,347` | `37` | `41.31` | `0.90×` | `0.21%` | `2.75%` | `0.00393` | `[-24.74, +16.45]` |
| `Ω-Net` | `23,976` | `1,347` | `65` | `57.31` | `1.13×` | `0.27%` | `4.83%` | `0.00513` | `[-11.57, +30.21]` |
| `Σ-Net` | `3,949` | `1,347` | `5` | `9.31` | `0.54×` | `0.13%` | `0.37%` | `0.00189` | `[-11.35, +2.89]` |
| **Θ-Net (`v1.0`)** | **`3,628`** | **`1,347`** | **`30`** | **`8.40`** | **`3.57×`** | **`0.83%`** | `2.23%` | **`0.01206`** | **`[+0.18, +48.95]`** |
| *Θ-Net Stage 1: Positive proposals* | `548,682` | `1,347` | `1,329` | `1,320.89` | `1.01×` | `0.24%` | `98.66%` | `0.00483` | — |
| *Θ-Net Stage 2: Live 32-slot sheaf* | `95,097` | `1,347` | `303` | `281.77` | `1.08×` | `0.32%` | `22.49%` | `0.00628` | — |
| *Θ-Net Stage 3: Recruited Ising plaques* | `215` | `1,347` | `0` | `0.74` | `0.00×` | `0.00%` | `0.00%` | `0.00000` | — |
| *Θ-Net Coaxial weld proposals* | **`102`** | **`1,347`** | **`15`** | **`0.28`** | **`53.23×`** | **`14.71%`** | `1.11%` | **`0.02070`** | — |
| *Θ-Net Stage 4: Imposed & closed plaques* | `30` | `1,347` | `0` | `0.09` | `0.00×` | `0.00%` | `0.00%` | `0.00000` | — |
| **`R1` (`9` distinct short inputs, $N = 45..52$) — Funnel** | | | | | | | | | |
| *Θ-Net Stage 1: Positive proposals* | `17,556` | `42` | `42` | `38.65` | `1.09×` | `0.24%` | `100.00%` | `0.00477` | — |
| *Θ-Net Stage 2: Live 32-slot sheaf* | `17,520` | `42` | `42` | `38.61` | `1.09×` | `0.24%` | `100.00%` | `0.00478` | — |
| *Θ-Net Stage 3: Recruited Ising plaques* | **`287`** | **`42`** | **`4`** *(20 entry)* | **`0.65`** *(2.57)* | **`6.13×`** *(7.78×)* | **`1.39%`** | **`9.52%`** | **`0.02432`** | — |
| *Θ-Net Coaxial weld proposals* | `0` | `42` | `0` | `0.00` | — | — | `0.00%` | `0.00000` | — |
| *Θ-Net Stage 5: Final 3D calls* | `69` | `42` | **`0`** | `0.205` | `0.00×` | `0.00%` | `0.00%` | `0.00000` | `[-0.48, -0.01]` |

On `R1-Scratch`, every individual Θ-Net seed exceeded its exact finite-population uniform expectation (`9` vs. `2.67` at $p = 1.67 \times 10^{-3}$; `8` vs. `3.01` at $p = 1.18 \times 10^{-2}$; `13` vs. `2.71` at $p = 5.0 \times 10^{-6}$), and Θ-Net is the only evaluated model whose 5,000-draw 95% cluster-bootstrap interval for excess hits lies strictly above zero (`[+0.18, +48.95]`). Section 5 below examines why `R1` still collapsed to `0` final hits and why `R1-Scratch` hits came from coaxial welds rather than Ising plaques.

### 4.4 Linear $\Theta(N)$ Scaling to $N = 32,768$ & Cross-Backend Precision

Scaling sweeps run eager `FP32` execution on Apple M4 Pro (`1` warmup + `3` synchronized timed samples per order; `10.5 GB` combined resident + active + cached watchdog). Full update steps execute forward prediction, supervised analytic-helix loss, reverse differentiation, global gradient norm clipping, both Adam moment updates, and exponential moving-average weight updates:

| Graph Order $N$ | Θ-Net Prep (ms) | Θ-Net Forward (ms) | `Dense` Forward (ms) | `Pairmixer` Forward (ms) | Θ-Net Fwd Peak (GB) | `Dense` Fwd Peak (GB) | Θ-Net Full Step (ms) | Θ-Net Step Peak (GB) |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `256` | `8.677` | `10.331` | `236.181` | `143.985` | `0.119` | `0.164` | `30.009` | `0.199` |
| `512` | `24.545` | `17.082` | `1,272.534` | `568.510` | `0.229` | `0.529` | `53.861` | `0.527` |
| `1,024` | `14.257` | `23.463` | `8,400.578` | `2,384.766` | `0.419` | `2.005` | `90.508` | `0.555` |
| `2,048` | `27.353` | **`38.947`** | **`97,587.308`** | **`11,953.680`** | **`0.710`** | **`7.807`** | `159.557` | `1.103` |
| `4,096` | `56.103` | `74.232` | *ceiling* | *ceiling* | `1.366` | *ceiling* | `295.345` | `1.694` |
| `8,192` | `112.496` | `139.265` | *ceiling* | *ceiling* | `1.933` | *ceiling* | `566.622` | `2.602` |
| `16,384` | `232.095` | `295.981` | *ceiling* | *ceiling* | `2.319` | *ceiling* | `1,182.957` | `4.278` |
| `32,768` | `485.637` | **`641.896`** | *ceiling* | *ceiling* | **`3.551`** | *ceiling* | **`2,404.331`** | **`8.231`** |

- **Empirical log-log scaling exponents ($N = 2,048 \dots 32,768$):** Forward latency slope **`1.0081`** (`<= 1.08` gate), full Adam+EMA update slope **`0.9829`** (`<= 1.08` gate), forward peak memory slope **`0.5408`**, and update peak memory slope **`0.7135`**. At $N = 2,048$ (the largest order `Dense` can execute), Θ-Net is **`2,505.6×` faster** (`38.947 ms` vs. `97,587.308 ms`) and uses **`11.0×` less memory** (`0.710 GB` vs. `7.807 GB`).
- **Cross-backend numerical parity (`144` directional checks across `M4 Pro Metal`, `MLX CPU`, and `PyTorch CPU`):** Evaluated at both initialized weights and a `160`-step multitask fitted checkpoint (`40` updates each on `A`, `D`, `R1`, `R2`) across `12` test probes (`N = 64..600`, including rank-deficient challenge probes and all `5` task types). Every tensor comparison $\|a - b\|_\infty / \|a\|_\infty$ across all `38` parameter tensors passed under the `10.0 ppm` (`10^-5`) ceiling: maximum forward output discrepancy **`5.861 ppm`**, maximum parameter-gradient discrepancy **`4.705 ppm`**, and **`0` byte differences** across three repeated evaluations per backend.

![Linear Scaling to N = 32,768 and Cross-Backend Parity](figures/fig4_scaling_parity_light.png)
*Plate 4 — Log-log forward latency, supervised Adam+EMA update time, peak memory allocation (including `Dense` and `Pairmixer` preflight ceilings), and part-per-million cross-backend GPU/CPU parity. Formats: [Light PNG (300 DPI)](figures/fig4_scaling_parity_light.png) · [Dark PNG (300 DPI)](figures/fig4_scaling_parity_dark.png) · [Vector PDF](figures/fig4_scaling_parity_light.pdf).*

---

## 5. Limitations, Negative Results, and Unresolved Bottlenecks

A useful engineering record must state what did not work as clearly as what succeeded. Out of `68` registered checks in [`RESULTS_THETA.md`](RESULTS_THETA.md), **`13` checks failed**:

1. **Unresolved Zero Final Contact Recovery on Short `R1` Chains (`9` failed checks):**
   On the historical `R1` test split (`34` entries across `9` distinct short chains of length $N = 45..52$, whereas `R1` training has $N = 53..128$ and `R1` validation has $N = 161..267$), Θ-Net recorded **`0` final `< 8.0 Å` hits** in `69` grouped calls (`0.205` expected uniformly), trailed `Σ-Net` on `R1` proper RMSD (`16.0297 Å` vs. `15.4395 Å`, rank `#3` of `5`) and agreement (`0.4608` vs. `0.4791`, rank `#2`), and suffered `45.10%` mirror reflections (`<= 20%` target).
   - *What the 5-stage diagnostic funnel reveals:* Unlike `Σ-Net`, Θ-Net's Stage 1–2 sheaf retained **`100%` of true `R1` contacts** (`156 / 156` entry pairs; `42 / 42` grouped pairs), and Stage 3 Ising plaquettes successfully recruited **`20` true entry hits** (`7.78×` uniform; `4` grouped hits at `6.13×` uniform). However, two failure modes erased those `20` hits during Stage 4–5 relaxation: (a) none of the `9` short `45–52`-site structures contained an eligible multi-stem flush junction (`0` coaxial weld proposals), and (b) when Sheets `1..3` pulled 9-edge Ising plaques together, uncompensated spring competition caused the internal sheet energy selector to prefer **Sheet 0 (`0` active plaques)** on most inputs, discarding the recruited hits before final output. Also, incorporating unstructured loop centroids into the coarse handedness star destabilized mirror selection on short single-stem hairpins (`45.10%` reflections vs. `26.09%` on `R1-Scratch`).
2. **Mechanism of `R1-Scratch` Contacts (`1` raw-hit check failed + causal attribution caveat):**
   On `R1-Scratch` (`21` distinct test sequences across all four length strata $N = 42..267$), Θ-Net led all five methods on contact micro-F1 (`0.01206`, `30` hits in `3,628` calls), proper RMSD (`19.9682 Å`), agreement (`0.4039`), bond MAE (`0.5219 Å`), and low reflection rate (`26.09%`). However:
   - Its `30` raw hits are fewer than `Ω-Net`'s `65` raw hits (`scratch_best_hits` FAIL), because `Ω-Net` emitted `23,976` contact calls (`6.6×` more calls at `0.27%` precision, whose 95% excess-hit interval `[-11.57, +30.21]` spans zero) whereas Θ-Net emitted `3,628` calls (`0.83%` precision, excess-hit interval `[+0.18, +48.95]`).
   - Crucially, **`0` of Θ-Net's `30` `R1-Scratch` hits came from imposed Ising patches** (`Stage 3` recruited `0` hits on `R1-Scratch`). Instead, **`15` of the `30` hits came directly from flush $\mathrm{SE}(3)$ coaxial cylinder welds** (`15 / 102` calls = **`14.71%` precision, `53.23×` uniform enrichment**), and the remaining `15` hits closed through background ribbon relaxation. All `30` hits occurred across `5` of the `21` distinct test sequences. Furthermore, fixed-state validation ablations (evaluating the same trained checkpoint with individual non-weld terms zeroed out; Plate 2 Panel E) did not degrade validation F1 except when removing coaxial welds on `R1` validation (`1.24%` $\to$ `0.96%`). Thus, coaxial screw holonomy is a verified high-precision mechanism, whereas 2D Ising plaque recruitment remains causally unvalidated on held-out coordinates.
3. **Historical Sequence Overlap in `R1-Scratch`:**
   When screening the `257` complete chains in the local archive under the `<= 40%` cross-split sequence-identity constraint, no disjoint unseen holdout pool remained outside historical `R1`. `R1-Scratch` therefore partitions a registered length-stratified pool (`34` train / `29` val / `23` test entries, `<= 40%` identity across its own splits) and trains every model from scratch, but `9` of its `21` distinct test sequences also appear in historical `R1` (`12` were absent from `R1`).
4. **Earlier `Benchmark A` Agreement Target (`1` fail) & Narrow `#2` Ranks on `R2` (`2` fails):**
   - On `Benchmark A`, validation agreement peaked near `90 s` (`~3,550` updates) before mild overfitting; the selected checkpoints achieved `#1` test RMSD (`4.26610 Å`) and passed the registered `> 0.480` agreement gate (`0.48322`), but missed the stricter historical `>= 0.485` target (`a_prior` FAIL).
   - On `R2` (`QM9`), Θ-Net passed both registered accuracy thresholds (`1.17932 <= 1.185 Å` RMSD; `0.014616 <= 0.016 Å` bond MAE) and matched `Σ-Net`'s `19×` bond-error reduction over `Dense`, but ranked `#2` behind `Σ-Net` by `0.00105 Å` on RMSD and `0.000017 Å` on bond MAE.
5. **Remaining Memory & Host-Preparation Bottlenecks at $N = 32,768$ (`Targets for v2`):**
   - *Un-tiled activation checkpointing (`8.231 GB` update peak):* Even though the `32,768 × 32 × 64` FP32 pair sheaf occupies only `268.4 MB`, `trunk.py` wraps full stages in `mx.checkpoint`, re-materializing un-tiled `(32,768, 32, 224)` projections and four shear states simultaneously during backpropagation, while `core/src/omega/flow.py` accidentally routes Apple Metal down the un-tiled `PyTorch` branch (`chunk` is applied only when `device == "cpu"`).
   - *Dense 4-sheet pairwise distances in `origami.py` and `485.6 ms` host preparation:* The $N = 32,768$ scaling sweep exercises the `Benchmark A` solver path because `origami.py` still forms `(4, N, N, 3)` sheet displacement arrays on sequence tasks, and single-threaded CPU pivot/tree preprocessing takes `485.637 ms` before GPU execution begins.

---

## 6. Repository Structure

```text
results/engineering/theta-net/
├── README.md                         # Overview, 11-model history, math walkthrough, results, and limits
├── RESULTS_THETA.md                  # Complete generated report and 68-row registered decision table
├── MATHEMATICS_THETA.md              # Formal proofs, error bounds, and 10^30 integer interval certificate
├── research.md                       # Development pilots, calibration ledger, and failed trial notes
├── handoff.md                        # Concise engineering handoff and next falsifiable tests
├── RELEASE.sha256                    # SHA-256 manifest of every file in this published directory
├── verify_published.py               # Standalone clean-checkout verifier (zero external archives needed)
├── verify_release.py                 # Full multi-workspace provenance & byte-for-byte checkpoint replay
├── figures/                          # 12 DeepMind-style plates (4 light PNG, 4 dark PNG, 4 vector PDF)
├── src/theta/                        # Θ-Net v1.0 architecture
│   ├── sheaf.py                      # 32-slot pivot/neighbor pair sheaf & Householder triangle products
│   ├── trunk.py                      # 6-block reversible pair trunk (749,184 neural parameters)
│   ├── metal.py                      # Custom Apple Metal gather & closed-form transpose-gather kernels
│   ├── spectral.py                   # Dual Krein–Schoenberg Householder-QR + polar-aligned spectral seed
│   ├── flow.py                       # Anchored O(N) operator action (N > 512) & tethered elastic sweeps
│   ├── partition.cpp / partition.py  # Sub-millisecond C++ cooperative stack partition (< 0.63 ms)
│   ├── ribbon.py                     # Planar fatgraph boundary faces & unimodular dual-cut cohomology
│   ├── holonomy.py                   # Flush SE(3) coaxial cylinder welds across stem junctions
│   ├── teichmuller.py                # Cyclic non-crossing face matching & hyperbolic horocycle shortcuts
│   ├── capacity.py                   # Double-sided symmetric capped Sinkhorn valence transport
│   ├── ensemble.py                   # Chiral 5' half-pitch major-groove shift & rank-64 mode ensemble
│   ├── chirality.py                  # Two-chart proper SO(3) template & signed-volume handedness vote
│   ├── plaquette.py                  # 2D 3x3 Ising shared-vertex contact plaquette recruitment
│   ├── origami.py                    # 4-sheet Newton–Schulz Schur pull & rigid-stem Cayley solver
│   ├── priors.py / observations.py   # 4-frame shrunk D majorization, R2 covalent geometry, data views
│   └── model.py / loss.py / training.py
├── core/src/omega/                   # Shared exact 30-bit dyadic common-grid & reversible arithmetic core
├── native/partition.dylib            # Compiled macOS arm64 shared library for partition.cpp
├── analysis/                         # Programmatic report & DeepMind-style figure generators
├── protocol/                         # Preregistered thresholds, split digests, lineage & scan rules
├── scripts/                          # Qualification, execution, corruption-audit, and artifact checks
├── tests/ & core/tests/              # 225 mathematical, numerical, and invariant unit tests (x3 backends)
└── results/
    ├── theta_measurements.json       # Complete machine-readable aggregate of all runs, slopes & intervals
    ├── qualification.json            # Phase 1 parity (144 checks), subnormal scan & integer interval proof
    ├── replay.json                   # Byte-for-byte prediction restore receipts (3,009 arrays)
    ├── theta_code_lock/              # Pre-run SHA-256 source lock (032786fe...) recorded prior to test runs
    ├── development/                  # Pre-lock training/validation pilots and 5-fold chain calibrations
    ├── phase/                        # Saved cross-backend parity tensors and challenge probe states
    └── locked/                       # All 15 trained model checkpoints (.npz), per-seed JSONs, and scaling logs
```

---

## 7. Reproducible Verification

### 7.1 Standalone Verification From a Clean Git Clone (Any macOS / Linux Machine)

You can verify every SHA-256 file digest, pre-run source lock entry, mathematical recomputation, decision verdict, figure specification, relative link, and vocabulary rule directly from a fresh clone of this repository—**without** needing the external raw benchmark `.pkl` archives or sibling workspace directories:

```bash
cd results/engineering/theta-net
shasum -a 256 -c RELEASE.sha256
python3 -B verify_published.py
```

`verify_published.py` performs six independent checks using Python (`numpy`, `Pillow`) and Poppler (`pdffonts`, `pdfinfo`, `pdfimages`, `pdftotext` when installed):

1. Verifies the SHA-256 digest of every file listed in [`RELEASE.sha256`](RELEASE.sha256).
2. Verifies every frozen implementation, checkpoint, and measurement hash against the pre-run lock [`results/theta_code_lock/sha256_before_runs.txt`](results/theta_code_lock/sha256_before_runs.txt) (`310 / 316` byte-identical to pre-run enrollment; explicitly auditing the `6` documentation, figure-layout, and portable-path files updated for repository publication).
3. Verifies the exact $10^{30}$-scale integer interval proof in [`results/qualification.json`](results/qualification.json) confirming both the raw 4-step Sinkhorn violation (`> 0.5`) and the symmetric double-sided cap (`<= 0.5`), plus all `144` cross-backend parity ceilings (`< 10 ppm`) and `16,777,214` subnormal bit checks (`0` errors).
4. Recomputes rankings, scaling log-log slopes, contact enrichment ratios, and all `68` registered `PASS`/`FAIL` verdicts (`55 PASS`, `13 FAIL`) from [`results/locked/`](results/locked/) and [`results/theta_measurements.json`](results/theta_measurements.json), confirming exact consistency with [`RESULTS_THETA.md`](RESULTS_THETA.md).
5. Validates all `12` publication figures (`300 DPI` dimensions, `#141618` dark / `#FFFFFF` light canvas pixels, embedded non-Type-3 vector PDF fonts, `0` embedded raster objects in PDFs, and copyright metadata) and checks every relative Markdown link in `README.md`.
6. Scans every text file, filename, `.npz` archive comment, and binary library against [`protocol/scan.json`](protocol/scan.json) (`0` prohibited terms, `0` local user paths).

To also run the `165` standalone mathematical, arithmetic, and geometric unit tests that execute without external `.pkl` benchmark archives, or to regenerate all `12` figures in a temporary folder:

```bash
PYTHONPATH=scripts:src:core/src:core/protocol:controls:analysis python3 -B -m pytest -q core/tests tests/test_certificate.py tests/test_partition.py tests/test_ribbon.py tests/test_mechanics.py tests/test_theta_geometry.py tests/test_theta_spectral.py -k "not target_invariance and not development_stream"

MPLCONFIGDIR=/tmp/mpl_theta PYTHONPATH=scripts:src:core/src:core/protocol:controls:analysis python3 -B -c '
import json
from pathlib import Path
import figures
d = json.loads(Path("results/theta_measurements.json").read_text())
figures.render(d, Path("/tmp/theta_figures_check"))
'
```

### 7.2 Full Multi-Workspace Checkpoint Replay on Apple M4 Pro

When the frozen raw dataset archives (`A.pkl`, `D.pkl`, `R1.pkl`, `R2.pkl`, `holdout.pkl`) and sibling historical release trees are mounted at their registered relative paths on an Apple M4 Pro with the local MLX/PyTorch environment, running:

```bash
.cache/env/bin/python -B verify_release.py --replay
```

executes the full `675`-test suite across Metal GPU, MLX CPU, and PyTorch CPU, rejects `105` deliberate in-memory record corruptions, reloads all `15` locked `.npz` checkpoints in isolated subprocesses, and verifies that all **`3,009` predicted 3D coordinate arrays reproduce byte for byte (`0` changed bytes)**.

---

## 8. Mathematical References

1. **Metric Double-Centering & Indefinite Krein Projections:** I. J. Schoenberg, *Remarks to Maurice Fréchet's Article "Sur la définition axiomatique d'une classe d'espaces distanciés vectoriellement applicable sur l'espace de Hilbert"*, Annals of Mathematics **36**(3), 724–732 (1935); G. Young and A. S. Householder, *Discussion of a Set of Points in Terms of Their Mutual Distances*, Psychometrika **3**(1), 19–22 (1938).
2. **Stress Majorization & Rank-Constrained MDS:** J. de Leeuw, *Applications of Convex Analysis to Multidimensional Scaling*, in Recent Developments in Statistics, 133–145 (1977); C. Eckart and G. Young, *The Approximation of One Matrix by Another of Lower Rank*, Psychometrika **1**(3), 211–218 (1936).
3. **Householder Orthogonalization, Woodbury Identities & Scaled Polar Iteration:** A. S. Householder, *Unitary Triangularization of a Nonsymmetric Matrix*, Journal of the ACM **5**(4), 339–342 (1958); M. A. Woodbury, *Inverting Modified Matrices*, Memorandum Report 42, Statistical Research Group, Princeton University (1950); N. J. Higham, *Computing the Polar Decomposition—with Applications*, SIAM Journal on Scientific and Statistical Computing **7**(4), 1160–1174 (1986).
4. **Proper Orthogonal Alignment & Cayley Rotations:** W. Kabsch, *A Solution for the Best Rotation to Relate Two Sets of Vectors*, Acta Crystallographica Section A **32**(5), 922–923 (1976); A. Cayley, *Sur quelques propriétés des déterminants gauches*, Journal für die reine und angewandte Mathematik **32**, 119–123 (1846).
5. **Cooperative Polymer Stack Partition & Decorated Teichmüller Fatgraphs:** J. S. McCaskill, *The Equilibrium Partition Function and Base Pair Binding Probabilities for RNA Secondary Structure*, Biopolymers **29**(6–7), 1105–1119 (1990); R. C. Penner, *The Decorated Teichmüller Space of Punctured Surfaces*, Communications in Mathematical Physics **113**(2), 299–339 (1987).
6. **Diagonal Matrix Scaling, Covariance Shrinkage & Symplectic Shear Flows:** R. Sinkhorn, *Diagonal Equivalence to Matrices with Prescribed Row and Column Sums*, American Mathematical Monthly **74**(4), 402–405 (1967); W. James and C. Stein, *Estimation with Quadratic Loss*, Proceedings of the Fourth Berkeley Symposium on Mathematical Statistics and Probability **1**, 361–379 (1961); E. Hairer, C. Lubich, and G. Wanner, *Geometric Numerical Integration: Structure-Preserving Algorithms for Ordinary Differential Equations*, 2nd ed., Springer (2006) *(reversible shear couplings adapted here to exact dyadic integer rings over $\mathbb{Z}/2^{64}\mathbb{Z}$)*.
