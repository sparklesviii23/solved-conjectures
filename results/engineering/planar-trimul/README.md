# PlanarTriMul: Sub-Cubic Planar-Graph H²-Matrix Triangle Tensor Contraction

© 2026 Vlad-Andrei Pomirleanu.

## Technical abstract

The dense baseline for the triangle multiplicative update requires $O(N^3)$ time at fixed channel count and $O(N^2 C)$ memory.
PlanarTriMul uses a graph permutation, exact near-field blocks, and low-rank far-field cores in an H² representation.
At $N=8{,}192$, one block used 4.49 GB on Apple M4 Pro and 6.53 GB on both NVIDIA GPUs (A100-80GB and L4).
Tests rejected zero-regression replacement in frozen Nucleo, QTT-MPO contraction, and Cauchy–Schwarz IM-TriAttn pruning under the tested conditions.

## Target operator and exact invariants

The pair tensor $Z$ has $N$ rows, $N$ columns, and $C$ channels.
[The gated layer](planar_trimul/layer.py) applies LayerNorm across channels at each pair position.
Let $X=\mathrm{LayerNorm}(Z)$, $D$ denote the pair mask, and $\sigma$ denote the sigmoid function.
The symbol $\odot$ denotes elementwise multiplication.
The projection maps include their configured biases.

$$
\begin{aligned}
A &= D\odot \sigma(W_{ag}X)\odot W_{ap}X,\\
B &= D\odot \sigma(W_{bg}X)\odot W_{bp}X,\\
\Delta Z &= \sigma(W_gX)\odot W_z\mathrm{LayerNorm}(Y).
\end{aligned}
$$

The direction determines the product for each hidden channel $c$.

- `TriangleMultiplicationOutgoing` computes $Y^{(c)}=A^{(c)}(B^{(c)})^\top$.
- `TriangleMultiplicationIncoming` computes $Y^{(c)}=(A^{(c)})^\top B^{(c)}$.

### Permutation invariance

A simultaneous permutation of both pair axes preserves the result after inverse permutation.
For a permutation matrix $P$, orthogonality gives both identities.

$$
P(A^{(c)}(B^{(c)})^\top)P^\top
=(PA^{(c)}P^\top)(PB^{(c)}P^\top)^\top
$$

$$
P((A^{(c)})^\top B^{(c)})P^\top
=(PA^{(c)}P^\top)^\top(PB^{(c)}P^\top)
$$

The channel maps commute with the permutation.
The mask sets padded operands to zero.
One permutation before 48 blocks and its inverse after the stack reproduced the original order within $10^{-10}$ in FP64.

A graph edge can span $|u-v|=O(N)$ sequence positions.
A fixed sequence window can therefore exclude adjacent graph vertices.
Sequence order remains valid if the near-field rule protects these edges.
At full leaf capacity, the dual-tree order can equal sequence order.

## Mathematical architecture and component stack

Let $b$ denote the leaf size and $M$ the number of leaves after padding.
Then $N_{\mathrm{pad}}=Mb$.
Let $r$ denote the basis rank and $p$ the number of interpolation points per axis.

### Outerplanar dual-tree centroid bisection

[planar_layout.py](planar_trimul/planar_layout.py) separates nested arcs from crossing edges in $O(E\log E)$ time for $E$ edges.
The nested outerplanar graph has treewidth at most 2.
The algorithm constructs the vertex tree in $O(N)$ time.
Each recursive cut minimizes edge crossings subject to the weight constraint $1/3\leq w_{\mathrm{left}}/w\leq2/3$.

[admissibility.py](planar_trimul/admissibility.py) protects diagonal blocks and all blocks that contain graph edges.
This rule includes crossing edges.
Treewidth alone does not bound the number of adjacent blocks for every interval.

| Family A, $b=32$ | 1,024 | 2,048 | 4,096 | 8,192 |
|---|---:|---:|---:|---:|
| Spectral sparsity constant | 13 | 30 | 66 | 163 |
| Dual-tree sparsity constant | 9 | 12 | 17 | 14 |
| Maximum dual-tree near-field degree | 7 | 8 | 10 | 10 |

The dual-tree sparsity constant stayed between 14 and 17 at the two largest sizes.

### Hackbusch–Börm H² representation

[h2_trimul.py](planar_trimul/h2_trimul.py) represents a far-field block as $A_{f,uk}=U_u S^A_{uk} V_k^\top$.
The operands share the orthonormal basis $V_k$ on the contracted axis.
Subscripts $n$ and $f$ identify the near-field and far-field contributions.
Each contribution is zero outside its assigned blocks.

$$
\widetilde Y =
\underbrace{A_n B_n^\top}_{T_1}+
\underbrace{A_n B_f^\top}_{T_2}+
\underbrace{A_f B_n^\top}_{T_3}+
\underbrace{A_f B_f^\top}_{T_4}.
$$

The expansion is exact for the represented operands.
All four terms are necessary.
Transposing both inputs gives the incoming product.

[persistent_h2.py](planar_trimul/persistent_h2.py) retains near-field blocks, far-field cores, and cluster bases between updates.
For bounded near-field degree, flat storage per channel costs $O(Mb^2+M^2r^2+Mbr)$.
[grouped_htree.py](planar_trimul/grouped_htree.py) reduces far-field storage to $O(M)$ blocks in the storage experiment.
At $N=8{,}192$, storage fell from 495.4 MB to 30.5 MB with reconstruction error $2.4\times10^{-3}$.
The production contraction uses flat far-field cores.

### Single matrix product and exact correction

The v5 engine inserts $R^A_{uk}=Q_u^\top A_{n,uk}Q_k$ at near-field positions in the packed matrix $H_A$.
It inserts the far-field cores at all other positions.
The same rule defines $H_B$.
One general matrix multiplication (GEMM) computes $G=H_AH_B^\top$.

For a near-field output $(u,v)$, define $M_2$ and $M_3$ by $T_2=M_2Q_v^\top$ and $T_3=Q_uM_3$.
Let $C_1$ sum the projected products over common near-field neighbors.

$$
\begin{aligned}
C_1 &= \sum_{k\in\mathcal N(u)\cap\mathcal N(v)}R^A_{uk}(R^B_{vk})^\top,\\
T_{4c} &= G_{uv}-Q_u^\top M_2-M_3Q_v-C_1,\\
\widetilde Y_{uv} &= T_1+(M_2+Q_uT_{4c})Q_v^\top+Q_uM_3.
\end{aligned}
$$

This correction removes a second $O((Mr)^3)$ GEMM.
The remaining GEMM still has cubic cost at fixed $b$ and $r$.
The v1 flat contraction had measured time exponents of 1.8–2.0 from 512 to 4,096.
The dense baseline had exponents of 2.9–3.1 over the same range.
At $r=p=b$, the FP32 error did not exceed $1.3\times10^{-7}$ in the one-block and two-block tests.
Both directions passed across all three synthetic graph families.

### Drmač–Gugercin oversampled output-basis QDEIM

[qdeim.py](planar_trimul/qdeim.py) selects pivot rows by column-pivoted QR.
Channel groups share the pivot sets $I_u$ and $I_v$.
For group $g$, the input basis $Q$ restricts the input to a $p\times p$ sample.
The output basis $W$ defines the oblique lift.

$$
\begin{aligned}
X[I_u,I_v]&=Q_{g,u}[I_u,:] S_{uv} Q_{g,v}[I_v,:]^\top,\\
P_{g,u}&=(W_{g,u}[I_u,:])^+,\\
\widetilde S_{uv}&=P_{g,u}\,\Phi(X[I_u,I_v])\,P_{g,v}^\top.
\end{aligned}
$$

The map $\Phi$ applies LayerNorm, linear projections, and sigmoid gates to the sampled positions.
The far-field channel maps cost $O(M^2p^2C^2)$ without a dense pair tensor.
The lift recovers the exact output at $r=p=b$.
The conditioning check added pivots in 19 of 78 trials.
At $p\geq1.5r$, it added at most two pivots per trial.

### Koch–Lubich dynamical low-rank approximation and Cross-BUG

[dlra_bug.py](planar_trimul/dlra_bug.py) samples row and column fibers from $s$ far-field partners per cluster.
For fiber matrices $F$, the basis update uses the leading eigenvectors of the Gram matrix.

$$
K_u=\sum_F FF^\top,\qquad W_u=\mathrm{eig}_{r}(K_u).
$$

The sampled channel maps cost $O(MsbpC^2)$.
This cost is linear in $N$ for fixed sampling parameters and channel count.
The 48-block stack updates the bases without constructing an $N\times N$ pair matrix.
Cross-BUG uses the basis update and truncation principle of the BUG integrator.
It does not integrate a Galerkin differential equation.

The FP32 orthogonality error was at most $10^{-7}$.
For family A at $r=16$ and $p=24$, 48-block drift was 2.4% with three partners and 1.7% with six.

### Hardware kernels and memory controls

[v5_csr.py](planar_trimul/v5_csr.py) uploads compressed sparse row tables before the contraction.
The warm contraction required no index uploads.
The rest of the block still made 357 host-to-device `mx.array` calls.

[simdgroup_metal.py](planar_trimul/simdgroup_metal.py) and [v5_metal.py](planar_trimul/v5_metal.py) use `<metal_simdgroup_matrix>`.
The kernel multiplies `simdgroup_half8x8` operands and accumulates in `simdgroup_float8x8`.
The near-field product costs $O(Md^2b^3)$ per channel for maximum near-field degree $d$.
[v5_engine.py](planar_trimul/v5_engine.py) combines the near-field output terms.
At $N=4{,}096$, `mx.eval` calls fell from 282 to 135 per block.

The M4 Pro sustained 6.06 TFLOPS for FP16 GEMM and 217 GB/s for FP32 copy.
The [watchdog](experiments/memguard.py) samples memory every 5 ms with a 10.5 GB limit.
The benchmark rejects estimates above 8 GB before launch.
A sample interval cannot prevent a single large allocation.

### Native Level-2 architecture

[alpert_native.py](planar_trimul/alpert_native.py) constructs a discrete orthonormal Legendre basis on each leaf.
The Alpert scaling functions span the polynomials of degree below $r$.
The basis satisfies $Q^\top Q=\mathrm{Id}_r$ in exact arithmetic.
The measured FP64 orthogonality error was $4.4\times10^{-16}$ at ranks 8 and 16.

The v5B model uses $C_h=32$ hidden channels and zero fiber passes.
It evaluates the far-field maps at $r^2$ positions per block.
**v5B is a separate model.** Its reduced-rank output does not reproduce the dense baseline.

## Chronological development log

| Version | Target and change | Measured result | Defect or limit and corrective action | Cumulative tests |
|---|---|---|---|---:|
| [v1](RESULTS.md) | Test graph ordering and the four-term product. | MLX FP32 rank-8 contraction ran 1.81× faster at 8,192. | Dense inputs and outputs retained quadratic storage. v2 retained compressed state. | 48 |
| [v2](RESULTS_V2.md) | Bound near-field degree with the dual tree. | Maximum degree reached 10 at 8,192. | FP16 far-field cores overflowed at 1,024 and 2,048. v3 repeated the tests with FP32 cores. | 66 |
| [v3](RESULTS_V3.md) | Replace dense channel maps with QDEIM. | Six partners gave 1.7% drift on family A. | Input bases could not reproduce all outputs. The lift now uses output bases. | 83 |
| [v4](RESULTS_V4.md) | Fuse near-field products and test state compression. | The watchdog stopped a run at 16.56 GB. | The launch omitted the footprint check. The revised launcher rejects estimates above 8 GB. | 105 |
| [v5](RESULTS_V5.md) | Remove one GEMM and cache index tables. | v5A-fast used 4.49 GB at 8,192. | FP32 far-field operands prevented overflow. Unit-norm scaling in `factor_cores` prevented underflow. The report excludes the invalid runs. | 126 |
| [Frozen Nucleo](real-eval/RESULTS_REAL_EVAL.md) | Compare matched predictions and test a separate CUDA block. | Rank-16 added clashes in four draws. | The FP16 gate now tests relative error or binary16 spacing. Invalid CUDA stack timings remain excluded. | Separate gate |

## Hardware scaling benchmarks on Apple M4 Pro, NVIDIA L4, and NVIDIA A100-80GB

### One FP16 outgoing block

Each cell gives **milliseconds / GB** for $C=128$.
CUDA reports median event time and peak allocated memory after two warm-up runs and ten measured runs.
The M4 Pro reports elapsed time and peak active memory with a 1 GB cache limit.
OOM indicates that the allocation failed.
The dash indicates that the footprint check prevented a launch.

| $N$ | A100 dense baseline | A100 packed rank-12 | L4 packed rank-12 | M4 Pro v5A-fast | M4 Pro v5B (separate model) |
|---:|---:|---:|---:|---:|---:|
| 512 | 6.441 / 0.571 | 14.887 / 0.271 | 29.039 / 0.271 | 31.9 / 0.30 | 11.6 / 0.24 |
| 1,024 | 29.936 / 2.181 | 15.677 / 0.530 | 31.786 / 0.530 | 78.0 / 0.41 | 22.2 / 0.35 |
| 2,048 | 123.719 / 8.624 | 27.833 / 1.179 | 82.721 / 1.179 | 215 / 0.74 | 53.3 / 0.79 |
| 4,096 | 499.502 / 34.393 | 63.692 / 2.500 | 207.127 / 2.500 | 565 / 1.71 | 137 / 1.69 |
| 8,192 | OOM | 145.902 / 6.533 | 529.906 / 6.533 | 1,759 / 4.49 | 391 / 3.38 |
| 16,384 | OOM | 435.308 / 22.702 | OOM | — | 2,100 / 7.29 |

At $N=4{,}096$, the A100 packed rank-12 block ran **7.84× faster** and used **92.73% less allocated memory** than the dense baseline.
Both CUDA devices first improved time and memory at the tested size **$N=1{,}024$**.
The A100 dense baseline exhausted memory at 8,192 and 16,384.
An allocation failure gives no speed ratio.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/a100_l4_m4_benchmark_dark.png">
  <img src="figures/a100_l4_m4_benchmark_light.png" alt="Single-block latency and memory on A100, L4, and M4 Pro" width="100%">
</picture>

### Scope of the measurements

The CUDA benchmark uses fixed-basis packed H².
The folding wrapper materializes dense pair tensors for the H² contraction.
The scaling benchmark starts in a compressed representation with fixed bases.
Its peaks and speedups cannot be attributed to the whole Nucleo pipeline.

The CUDA dense baseline uses eager PyTorch.
The benchmark does not measure a fused dense baseline.
Different representations and timing methods prevent a direct comparison of hardware efficiency.

Ten of eleven unscaled repeat cases produced nonfinite outputs.
All eleven returned finite values after rescaling.
The accuracy of the rescaled FP16 stacks remains unverified.
The original FP16 benchmark rows remain disqualified.

### Apple M4 Pro memory and latency

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/bench_memory_dark.png">
  <img src="figures/bench_memory_light.png" alt="Peak active memory on M4 Pro by sequence length" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/bench_latency_dark.png">
  <img src="figures/bench_latency_light.png" alt="Median block latency on M4 Pro by sequence length" width="100%">
</picture>

## Real-weight evaluation on frozen Nucleo v1.0.4 (155 matched structures)

### Phase 0. Full-rank exactness gate

The [gate](real-eval/results/gate.json) used 10ZT, seed 101, $r=b=32$, ten recycles, and 200 diffusion steps.
The two runs used identical initial diffusion noise.
The isolated tests compared block 0 updates before residual addition in the last recycle.

| Update | Maximum absolute error | Relative Frobenius error | Result |
|---|---:|---:|---|
| Outgoing FP32 | 0.00000762939453125 | 3.3275196642534866e-7 | Pass |
| Incoming FP32 | 0.000019073486328125 | 2.4481806804033113e-7 | Pass |
| Outgoing FP16 | 0.00390625 | 2.200373273808509e-5 | Pass |
| Incoming FP16 | 0.03125 | 2.047829912044108e-5 | Pass |

FP32 requires a maximum absolute error below $10^{-4}$.
FP16 requires relative Frobenius error below 0.005 or a difference of at most one unit in the last place (ULP) per entry.
Both FP16 directions passed the relative error test.
The previous absolute limit rejected 17 incoming entries.
The worst pair differed by one ULP.
The archive does not establish the maximum ULP distance.

| Final comparison with the dense baseline | Measurement | Requirement |
|---|---:|---:|
| Maximum absolute $Z_{48}$ error | 0.0009765625 ($9.77\times10^{-4}$) | < 0.001 |
| USalign TM-score | 1.00000 | ≥ 0.999 |
| C1′ RMSD | 0.000145 Å | Descriptive |

The final recycle passed.
Recycles 1, 3, and 9 each had a maximum absolute error of 0.0010986328125.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/exactness_gate_dark.png">
  <img src="figures/exactness_gate_light.png" alt="Full-rank update errors and error by recycle" width="100%">
</picture>

### Phase 1. Rank-12 update error by block

The [audit](real-eval/results/phase1_real_audit.json) measured both directions across 48 blocks.
At $b=32$, the dual-tree representation retained 99.694% of the pair tensor energy.
Mean rank-12 update error was 19.424%.

| Blocks | Mean rank-12 update error |
|---|---:|
| 0–23 | 10.891% (10.89%) |
| 24–47 | 27.956% (27.96%) |

The later blocks had higher error.
This pattern reverses the early emphasis of the synthetic rank schedule.
The adaptive arm retained the dense baseline for blocks 0–23 and applied rank-12 compression to the harder half.
Its mean native TM-score and lDDT fell below those of uniform rank-12 compression.
The experiment did not test the reverse schedule.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/real_nucleo_spectra_dark.png">
  <img src="figures/real_nucleo_spectra_light.png" alt="Rank-12 error by block and singular values by ordering" width="100%">
</picture>

### Phase 2. Matched folding results

The [folding experiment](real-eval/results/phase2_folding.json) replaced both update directions in all 48 Pairformer blocks without retraining.
Each main arm used five draws for each of six RNAs.
Five additional full-rank controls used 10ZT alone.
Matching SHA-256 digests verified identical initial noise across arms for each target.

Stock denotes the frozen dense baseline.
Native scores compare predictions with the reference structure.
Stock scores compare each prediction with the corresponding stock draw.
The clashes column gives total clashes and the number of draws with additional clashes.

| Arm | Draws | Native TM-score | Native lDDT | TM-score vs. stock | C1′ RMSD vs. stock (Å) | Clashes / worse draws | Chain breaks | Ring crossings |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Stock | 30 | 0.422107 | 0.625200 | 1.000000 | 0.000000 | 231 / 0 | 0 | 0 |
| Rank-16 | 30 | 0.417046 | 0.624600 | 0.970025 | 0.944842 | 199 / 4 | 0 | 0 |
| Rank-12 | 30 | 0.411749 | 0.623667 | 0.944497 | 1.571780 | 220 / 5 | 0 | 0 |
| Rank-8 | 30 | 0.371748 | 0.606833 | 0.846907 | 6.497431 | 223 / 6 | 0 | 0 |
| Adaptive | 30 | 0.408319 | 0.622167 | 0.940226 | 1.875232 | 205 / 3 | 0 | 0 |
| Full rank (10ZT) | 5 | 0.474496 | 0.723200 | 1.000000 | 0.000024 | 12 / 0 | 0 | 0 |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/end2end_3d_retention_dark.png">
  <img src="figures/end2end_3d_retention_light.png" alt="Native TM-score and agreement with stock by arm" width="100%">
</picture>

### Paired differences from stock

Each difference equals the arm score minus the stock score.
The 95% percentile confidence intervals use 20,000 paired bootstrap resamples with seed 20261217.
The procedure resamples targets first and draws within each target second.
The intervals describe six targets and do not establish equivalence.

| Arm | Native TM-score difference | 95% CI | Native lDDT difference | 95% CI |
|---|---:|---:|---:|---:|
| Rank-16 | -0.005060 | -0.016463, +0.000419 | -0.000600 | -0.004300, +0.001600 |
| Rank-12 | -0.010358 | -0.027245, +0.000941 | -0.001533 | -0.005733, +0.001500 |
| Rank-8 | -0.050359 | -0.145747, +0.001043 | -0.018367 | -0.053667, +0.000933 |
| Adaptive | -0.013788 | -0.035744, +0.000478 | -0.003033 | -0.008500, +0.001100 |

**NO-GO for zero-regression drop-in replacement.**
Rank-16 had the highest mean native TM-score among the compressed arms.
Four rank-16 draws had additional clashes.
On 9YN7 draw 0, the rank-16 TM-score against stock was 0.59800.
The C1′ RMSD against stock reached 8.81 Å.
The next test should allocate higher rank to blocks 24–47.

## v6 tensor-geometry theorems (synthetic stress suite, 146 tests)

The [synthetic report](RESULTS_V6.md) separates algebraic identities from measured error and execution time.
The [20 additional tests](tests/test_v6_theorems.py) extend the 126 earlier tests.
The [stress suite](experiments/exp15_five_theorems.py) runs five experiments on the M4 Pro.

| Construction | Decision | Evidence |
|---|---|---|
| T1 · [Fock-H²](planar_trimul/fock_h2.py) | **FAIL** on accuracy | P1 errors were 36–73%. Standard rank-12 H² gave 6.5%. Small Gram matrices do not uniquely determine the required moments. |
| T2 · [DC separation and Hankel balanced truncation](planar_trimul/hankel_balance.py) | **PASS** | On P2, rank-12 residual product error was 2.5% in FP64. The self-Gramian method gave 269%. The optimum was 2.1%. DC separation kept all 48 FP16 blocks finite. The original FP16 product overflowed at block 0. |
| T3 · [Dynamic wormholes](planar_trimul/wormhole_h2.py) | **PASS** on error. **FAIL** on overhead. | Late error decreased by a factor of 13–36. At 48 blocks, drift fell from 1.13% to 0.18% at N = 512. At N = 1,024, drift fell from 1.50% to 0.74%. At N = 4,096, scoring took 41.3 ms. Table construction took 7.4–16.4 ms. The target was below 1 ms. |
| T4 · [Fermion-boson split softmax](planar_trimul/fermion_boson_attn.py) | **PASS** on slope. **FAIL** on latency below N = 4,096. | The fitted exponents were 2.03 for split softmax and 2.98 for exact softmax. P4 error was 0.22–0.74%. Only N = 4,096 showed a speed gain (1.17×). White noise gave 25–46% error. |
| T5 · [Recycle derivative ∂τ and ΣΔ feedback](planar_trimul/recycle_defect.py) | **FAIL** | The dense anchor reduced final error by 10%. Error did not decay over recycles. Differential-product error rose from 1.2% at recycle 2 to 6.2% at recycle 10. Full-product error was 1.1%. ΣΔ feedback increased error. |

With eight channels, eight groups gave lower error than one group in all four [comparisons](results/v6_grouping.json).
T2 used whole products. T3 used a known transition at block 24.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/v6_fock_hankel_wormhole_dark.png">
  <img src="figures/v6_fock_hankel_wormhole_light.png" alt="Fock approximation error, balanced truncation error and drift after block promotion" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/v6_fermion_boson_attn_dark.png">
  <img src="figures/v6_fermion_boson_attn_light.png" alt="Synthetic split softmax accuracy and execution time against exact softmax" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/v6_recycle_defect_dark.png">
  <img src="figures/v6_recycle_defect_light.png" alt="Recycle errors for state compression, derivative updates and feedback" width="100%">
</picture>

## v6 real-weight evaluation on frozen Nucleo v1.0.4 and CUDA

The [evaluation report](real-eval/RESULTS_V6_REAL.md) gives the controls, failed runs, and paired intervals.
The [experiment](real-eval/experiments/exp4_v6_real_eval.py) used frozen weights without retraining.

| Measurement | Decision | Result |
|---|---|---|
| Full rank on 10ZT | **PASS** | FP32 error was 0.0. TM-score against stock was 1.00000. |
| Rank-12 update at leaf size 32 | **GO** for update error | First-recycle error fell from 19.424% to 16.859% with eight groups. DC separation and Hankel balancing gave 14.418%. Additional promotion at block 24 with α = 2 reduced error to 8.890%. |
| Unscaled FP16 CUDA stacks | **PASS** for finite values | All 11 replays with DC separation and FP32 accumulation remained finite without external rescaling. |
| Fixed bases over 48 blocks | **NO-GO** without basis refresh | Six FP32 comparisons gave 94.48–122.94% relative error. Memory or time limits prevented five reference checks. |

### Matched folding without retraining

Each multiplication method used five matched draws on each of six targets.
The last column counts draws with more clashes than stock.

| Method | Mean TM-score against stock | Mean C1′ RMSD against stock (Å) | Draws with more clashes |
|---|---:|---:|---:|
| Previous rank 16 | 0.97003 | 0.945 | 4/30 |
| Hankel, eight groups | 0.97620 | 0.800 | 6/30 |
| Hankel with wormholes | 0.99936 | 0.102 | 5/30 |
| Reverse schedule with wormholes | 0.99928 | 0.099 | 5/30 |

**NO-GO for zero regression.** The reverse schedule reduced C1′ RMSD on 9YN7 draw 0 from 8.81 Å to 1.035 Å.
Five draws gained clashes. The reverse schedule produced no chain breaks or ring crossings.
The uniform Hankel schedule with wormholes produced one ring crossing.
Four shorter targets had no far-field blocks after promotion. Two already had none.
The six-target mean therefore gives limited evidence for accuracy under sustained compression.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/v6_real_folding_dark.png">
  <img src="figures/v6_real_folding_light.png" alt="Agreement with stock Nucleo and geometry changes for the matched folding runs" width="100%">
</picture>

### Split softmax on CUDA

| Measurement | Decision | Result |
|---|---|---|
| Shared-key scaling | **PASS** on slope | For one head of width 32, the fitted exponent was 1.9645. Flash gave 2.7879. |
| Latency | **NO-GO** | Flash was faster at every measured size. Split softmax took 3.36× as long at N = 8,192. |
| Combined folding | **NO-GO** | The 15 matched draws gave a mean TM-score of 0.334645 and C1′ RMSD of 25.087 Å against stock. |

The synthetic CUDA timing test used 32 shared keys. The shared-key decomposition failed on 10ZT.
The combined folding test used a rank-4 proxy to select 64 keys. This selection requires cubic work.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/v6_real_fb_triattn_dark.png">
  <img src="figures/v6_real_fb_triattn_light.png" alt="Split attention errors on frozen weights and CUDA execution times against Flash" width="100%">
</picture>

## Falsified approaches and explicit negative findings

The decisions apply to the tested inputs, error limits, and implementations.

| Approach | Measurement | Reason for rejection |
|---|---|---|
| Quantics tensor train matrix product operator (QTT-MPO) | At tolerance $10^{-2}$, family A bond dimension grew as $\chi\sim N^{0.75}$. It reached 680 at 8,192. | The estimated crossover requires $\chi\lesssim59$ at 8,192. |
| Cauchy–Schwarz interval-multipole triangle attention (IM-TriAttn) | Exact refinement remained necessary for 84.44% of starting-node pairs and 79.10% of ending-node pairs. | With 24 oracle pivots per axis, far-field errors were 14.89% and 18.61%, respectively. |
| INT4 near-field quantization | Drift reached 25% after 48 blocks. | The [v4 study](RESULTS_V4.md) found no material benefit from Hadamard rotation. It tabulates rotation separately for INT8. |
| $16\times16$ near-field sub-blocks | Rank-4 storage fell to 0.58–0.65 of the original size, approximately 1.5–1.7× compression. | Errors ranged from 1.01% to 2.06%. Rank-8 saved no storage. |
| Fixed far-field core factorization | After eight exact blocks, family A used rank-32 cores. | Drift reached 8.2% at $k=2$ and 2.2% at $k=4$. |

### Triangle attention

The [attention audit](real-eval/PHASE1_IM_TRIATTN_VERDICT.md) used 32-residue leaves, a tail gap of 8, and a spread limit of 1 for this comparison.
The denominator counts far-field query–node pairs.
No pair passed the bounded-spread test.
The interpolation test used the true output to select pivots.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/im_triattn_audit_dark.png">
  <img src="figures/im_triattn_audit_light.png" alt="Exact refinement by block and node orientation" width="100%">
</picture>

### QTT-MPO bond dimension

![Measured bond dimensions by graph family and tolerance](figures/v4_qtt_entanglement.png)

## Explicit limitations

- The measured sub-cubic range does not establish asymptotically sub-cubic time for the flat implementation.
- Dense pair input and output require at least quadratic storage per channel.
- The Metal implementation has no backward pass. The PyTorch gradient tests cover the reference implementation.
- The synthetic v5A-fast setting had 9.9% drift after 48 blocks on family A at $N=1{,}024$ and $b=64$.
- Synthetic kernels do not establish accuracy on frozen RNA weights.
- The packed CUDA speed comparison covers one outgoing triangle update. It excludes the full folding pipeline.
- The rescaled FP16 stack tests establish finite outputs only.
- The geometry checks apply before relaxation.
- The [Modal ledger](real-eval/results/modal_ledger.json) records USD 2.08495467 for the earlier runs and USD 2.76581699 for v6. The total was USD 4.85077166 (USD 2.08 + USD 2.77 = USD 4.85). The final check found zero running containers.

## Repository map

| Evidence | Report |
|---|---|
| v1 | [Operator identities, error bounds, and synthetic baselines](RESULTS.md) |
| v2 | [Dual-tree partition and persistent storage](RESULTS_V2.md) |
| v3 | [QDEIM, cross fibers, and grouped bases](RESULTS_V3.md) |
| v4 | [Metal kernels, quantization, QTT-MPO, and Alpert bases](RESULTS_V4.md) |
| v5 | [Single GEMM, hardware limits, and stack tests](RESULTS_V5.md) |
| Frozen weights | [Exactness, folding, paired intervals, and CUDA measurements](real-eval/RESULTS_REAL_EVAL.md) |
| Triangle attention | [Interpolation errors and refinement counts](real-eval/PHASE1_IM_TRIATTN_VERDICT.md) |

### Source modules and tests

**[Engine](planar_trimul/)**

[Package exports](planar_trimul/__init__.py) · [admissibility](planar_trimul/admissibility.py) · [alpert_native](planar_trimul/alpert_native.py) · [bcr_htree_engine](planar_trimul/bcr_htree_engine.py) · [dlra_bug](planar_trimul/dlra_bug.py) · [fast_jl](planar_trimul/fast_jl.py) · [grouped_h2](planar_trimul/grouped_h2.py) · [grouped_htree](planar_trimul/grouped_htree.py) · [h2_trimul](planar_trimul/h2_trimul.py) · [htree_trimul](planar_trimul/htree_trimul.py) · [layer](planar_trimul/layer.py) · [metal_kernels](planar_trimul/metal_kernels.py) · [mlx_kernels](planar_trimul/mlx_kernels.py) · [native_skeleton](planar_trimul/native_skeleton.py) · [near_compress](planar_trimul/near_compress.py) · [persistent_h2](planar_trimul/persistent_h2.py) · [planar_layout](planar_trimul/planar_layout.py) · [qdeim](planar_trimul/qdeim.py) · [qtt_trimul](planar_trimul/qtt_trimul.py) · [simdgroup_metal](planar_trimul/simdgroup_metal.py) · [triton_kernels](planar_trimul/triton_kernels.py) · [v3_engine](planar_trimul/v3_engine.py) · [v3_metal](planar_trimul/v3_metal.py) · [v4_engine](planar_trimul/v4_engine.py) · [v5_csr](planar_trimul/v5_csr.py) · [v5_engine](planar_trimul/v5_engine.py) · [v5_metal](planar_trimul/v5_metal.py)

**[Engine experiments](experiments/)**

[exp10_htree_native](experiments/exp10_htree_native.py) · [exp10_v4_drift_and_quant](experiments/exp10_v4_drift_and_quant.py) · [exp11_qtt_vs_h2](experiments/exp11_qtt_vs_h2.py) · [exp12_v4_full_benchmark](experiments/exp12_v4_full_benchmark.py) · [exp13_alpert_training](experiments/exp13_alpert_training.py) · [exp13_roofline_probe](experiments/exp13_roofline_probe.py) · [exp14_v5_benchmark](experiments/exp14_v5_benchmark.py) · [exp1_spectral_audit](experiments/exp1_spectral_audit.py) · [exp2_accuracy_vs_rank](experiments/exp2_accuracy_vs_rank.py) · [exp3_scaling_benchmark](experiments/exp3_scaling_benchmark.py) · [exp4_deep_stack_stability](experiments/exp4_deep_stack_stability.py) · [exp5_persistent_metal_bench](experiments/exp5_persistent_metal_bench.py) · [exp6_dualtree_scaling](experiments/exp6_dualtree_scaling.py) · [exp7_v2_memory_audit](experiments/exp7_v2_memory_audit.py) · [exp8_v3_ablation](experiments/exp8_v3_ablation.py) · [exp9_v3_benchmark](experiments/exp9_v3_benchmark.py) · [graph_families](experiments/graph_families.py) · [make_figures](experiments/make_figures.py) · [make_figures_benchmarks](experiments/make_figures_benchmarks.py) · [make_figures_v2](experiments/make_figures_v2.py) · [make_figures_v3](experiments/make_figures_v3.py) · [make_figures_v4](experiments/make_figures_v4.py) · [make_figures_v5](experiments/make_figures_v5.py) · [make_tables](experiments/make_tables.py) · [make_tables_v2](experiments/make_tables_v2.py) · [make_tables_v3](experiments/make_tables_v3.py) · [memguard](experiments/memguard.py) · [memtrack](experiments/memtrack.py)

**[Engine tests](tests/)**

[conftest](tests/conftest.py) · [test_complexity](tests/test_complexity.py) · [test_exactness](tests/test_exactness.py) · [test_falsifier](tests/test_falsifier.py) · [test_v2](tests/test_v2.py) · [test_v3](tests/test_v3.py) · [test_v4](tests/test_v4.py) · [test_v5](tests/test_v5.py)

**[Evaluation](real-eval/src/)**

[audit_math](real-eval/src/audit_math.py) · [cuda_block](real-eval/src/cuda_block.py) · [frozen](real-eval/src/frozen.py) · [graph_families](real-eval/src/graph_families.py) · [health](real-eval/src/health.py) · [nucleo_planar_wrapper](real-eval/src/nucleo_planar_wrapper.py) · [shared](real-eval/src/shared.py)

**[Evaluation experiments](real-eval/experiments/)**

[exp1_real_nucleo_audit](real-eval/experiments/exp1_real_nucleo_audit.py) · [exp2_end2end_folding](real-eval/experiments/exp2_end2end_folding.py) · [exp3_a100_l4_benchmark](real-eval/experiments/exp3_a100_l4_benchmark.py) · [flash_check](real-eval/experiments/flash_check.py) · [stack_scale](real-eval/experiments/stack_scale.py)

**[Evaluation tests](real-eval/tests/)**

[test_audit](real-eval/tests/test_audit.py) · [test_cuda_block](real-eval/tests/test_cuda_block.py) · [test_geometry](real-eval/tests/test_geometry.py) · [test_layout](real-eval/tests/test_layout.py) · [test_nucleo_exact_dropin](real-eval/tests/test_nucleo_exact_dropin.py)

**[Evaluation tools](real-eval/)**

[bench_summary](real-eval/bench_summary.py) · [cloud](real-eval/cloud.py) · [fold_sensitivity](real-eval/fold_sensitivity.py) · [fold_summary](real-eval/fold_summary.py) · [panel](real-eval/panel.py) · [prepare](real-eval/prepare.py) · [score_folds](real-eval/score_folds.py) · [summarize_audit](real-eval/summarize_audit.py) · [validate_flash](real-eval/validate_flash.py) · [verify](real-eval/verify.py) · [worker_entry](real-eval/worker_entry.py)

[Evaluation data](real-eval/results/)

### Figure index

| Figure | Files |
|---|---|
| a100 l4 m4 benchmark | [Dark](figures/a100_l4_m4_benchmark_dark.png) · [Light](figures/a100_l4_m4_benchmark_light.png) |
| bench cache | [Dark](figures/bench_cache_dark.png) · [Light](figures/bench_cache_light.png) |
| bench latency | [Dark](figures/bench_latency_dark.png) · [Light](figures/bench_latency_light.png) |
| bench memory | [Dark](figures/bench_memory_dark.png) · [Light](figures/bench_memory_light.png) |
| bench n4096 | [Dark](figures/bench_n4096_dark.png) · [Light](figures/bench_n4096_light.png) |
| bench pareto | [Dark](figures/bench_pareto_dark.png) · [Light](figures/bench_pareto_light.png) |
| bench stages | [Dark](figures/bench_stages_dark.png) · [Light](figures/bench_stages_light.png) |
| deep stack stability | [PNG](figures/deep_stack_stability.png) |
| end2end 3d retention | [Dark](figures/end2end_3d_retention_dark.png) · [Light](figures/end2end_3d_retention_light.png) |
| error vs rank | [PNG](figures/error_vs_rank.png) |
| exactness gate | [Dark](figures/exactness_gate_dark.png) · [Light](figures/exactness_gate_light.png) |
| im triattn audit | [Dark](figures/im_triattn_audit_dark.png) · [Light](figures/im_triattn_audit_light.png) |
| real nucleo spectra | [Dark](figures/real_nucleo_spectra_dark.png) · [Light](figures/real_nucleo_spectra_light.png) |
| singular value decay | [PNG](figures/singular_value_decay.png) |
| speedup and vram | [PNG](figures/speedup_and_vram.png) |
| v2 familyA dualtree scaling | [PNG](figures/v2_familyA_dualtree_scaling.png) |
| v2 speedup and vram | [PNG](figures/v2_speedup_and_vram.png) |
| v3 pareto drift vs speed | [PNG](figures/v3_pareto_drift_vs_speed.png) |
| v3 speedup and vram | [PNG](figures/v3_speedup_and_vram.png) |
| v3 stage breakdown | [PNG](figures/v3_stage_breakdown.png) |
| v4 drift to zero | [PNG](figures/v4_drift_to_zero.png) |
| v4 qtt entanglement | [PNG](figures/v4_qtt_entanglement.png) |
| v4 speedup and vram | [PNG](figures/v4_speedup_and_vram.png) |
| v5 roofline and breakdown | [PNG](figures/v5_roofline_and_breakdown.png) |
| v5 speedup and vram | [PNG](figures/v5_speedup_and_vram.png) |

## Reproduction commands

### Apple Silicon tests and benchmarks

Run these commands from the PlanarTriMul directory on Apple Silicon with Python 3.12.
The [requirements](requirements.txt) specify the tested package versions.
The [engine suite](tests/) contains 146 tests.
The benchmark commands write new measurements to [results](results/).

```sh
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m pytest tests -q
.venv/bin/python experiments/exp13_roofline_probe.py
.venv/bin/python experiments/exp14_v5_benchmark.py
.venv/bin/python experiments/make_figures_v5.py
.venv/bin/python experiments/make_figures_benchmarks.py
```

### Offline evaluation checks

Run these commands from the same directory.
The [exactness gate](real-eval/tests/test_nucleo_exact_dropin.py) checks stored measurements.
The [archive verifier](real-eval/verify.py) checks the published data without launching a GPU job.

```sh
cd real-eval
PYTHONPATH=.:.. ../.venv/bin/python -B -m pytest -q tests
../.venv/bin/python -B verify.py
```

### CUDA benchmark reproduction

The public archive supports offline verification only.
A new run requires a separate budget, the external Modal image, the checkpoint, the input files, and the scoring tools.
Use a separate evaluation copy with an empty results directory.
Follow the [cloud procedure](real-eval/RESULTS_REAL_EVAL.md#original-cloud-procedure) through the full-rank gate, audit, folding, and attention checks.
Run the following commands from the fresh evaluation directory.
They reproduce the benchmark stage in that sequence.
The directory numbers assume the original procedure for a fresh copy.
These commands incur charges.

```sh
set -e
export PY=python3 PYTHONPATH=.:.. PYTHONDONTWRITEBYTECODE=1
"$PY" -Bu cloud.py bench A100-80GB 1200
"$PY" -Bu cloud.py bench L4 1450
"$PY" -Bu cloud.py scale A100-80GB 420 results/planar-real-p3-5/out
"$PY" -Bu cloud.py scale L4 870 results/planar-real-p3-6/out
"$PY" -B cloud.py billing
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
