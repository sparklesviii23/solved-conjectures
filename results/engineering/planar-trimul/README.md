# PlanarTriMul: Sub-Cubic Planar-Graph H²-Matrix Triangle Tensor Contraction

Vlad-Andrei Pomirleanu · © 2026 Vlad-Andrei Pomirleanu

**Two experiments answer different questions.** On an A100-80GB, the packed rank-12 block ran **7.84× faster** than eager dense PyTorch at N = 4,096. On frozen Nucleo v1.0.4, rank 16 gave the closest compressed folds to stock, yet four matched draws gained clashes. The timing result applies to an isolated block. The folding experiment measures structural fidelity.

[CUDA and M4 Pro](#hardware-scaling-a100-80gb-vs-l4-vs-apple-m4-pro-fp16) · [Frozen Nucleo](#zero-shot-real-weight-evaluation-on-frozen-nucleo-v104-155-structures) · [Full evaluation](real-eval/RESULTS_REAL_EVAL.md) · [Synthetic engine](RESULTS_V5.md)

**Problem.** The triangle multiplicative update acts on a pair representation $z \in \mathbb{R}^{N \times N \times C}$. For each channel $c$ it forms $Y^{(c)} = A^{(c)} (B^{(c)})^\top$ (outgoing) or $(A^{(c)})^\top B^{(c)}$ (incoming). Here $A$ and $B$ are gated linear maps of the normalized state. Done densely, the update costs $O(N^3 C)$ time and $O(N^2 C)$ memory. The dense MLX benchmark exceeded its launch budget at $N = 4{,}096$ and $C = 128$.

**Persistent v2–v5 representation.** The pair state lives on the interaction graph. On planar and outerplanar graphs, the graph is ordered first, by a spectral or dual-tree order. The state $z$ is then stored as an $\mathcal{H}^2$ matrix: exact near-field blocks, plus far-field blocks in nested low-rank cluster bases. The contraction, LayerNorm, gating and basis update all operate on this compressed state. The dense $N \times N \times C$ tensor is never formed.

**Synthetic benchmark (Apple M4 Pro, 24 GB, MLX + native Metal `simdgroup_matrix` kernels, fp16, $C = 128$).**
- `v5A` reproduces the dense block exactly at full rank. Its error is $\le 1.3 \times 10^{-7}$ in fp32.
- At $N = 4{,}096$, one `v5A` block runs in 565 ms with a 1.71 GB peak. Dense needs at least 16 GB.
- At $N = 8{,}192$, one `v5A` block runs in 1,759 ms with a 4.49 GB peak. Dense needs at least 64 GB.
- The native Level-2 variant `v5B` runs at $N = 16{,}384$ in 2.1 s with a 7.29 GB peak. `v5B` is a different model, not a drop-in replacement for dense.
- Many speed and memory targets set for the project were **not** met. [Scope and limitations](#scope-limitations-and-negative-findings) lists them.

## Hardware scaling: A100-80GB vs. L4 vs. Apple M4 Pro (FP16)

At **N = 4,096** on the A100-80GB, rank-12 packed H² reduced median time from 499.50 to 63.69 ms and peak allocation from 34.39 to 2.50 GB. This gives a **7.84× speedup and 92.73% less allocated memory**. On both CUDA devices, **N = 1,024** was the first tested size at which rank 12 beat dense on both measures.

Each cell gives **median milliseconds / peak GB** for one outgoing block with 128 channels and 64-residue leaves. CUDA measurements use two warm-ups and ten synchronized trials. CUDA reports peak allocated memory and Metal reports peak active memory.

| N | A100 dense | A100 rank 12 | L4 rank 12 | M4 Pro v5A-fast |
|---:|---:|---:|---:|---:|
| 1,024 | 29.94 / 2.18 | 15.68 / 0.53 | 31.79 / 0.53 | 78 / 0.41 |
| 2,048 | 123.72 / 8.62 | 27.83 / 1.18 | 82.72 / 1.18 | 215 / 0.74 |
| 4,096 | 499.50 / 34.39 | **63.69 / 2.50** | 207.13 / 2.50 | 565 / 1.71 |
| 8,192 | OOM | 145.90 / 6.53 | **529.91 / 6.53** | 1,759 / 4.49 |
| 16,384 | OOM | **435.31 / 22.70** | OOM | — (v5B alone: 2,100 / 7.29) |

At 8,192 and 16,384 the dense implementation exhausted A100 memory. The packed block completed both sizes. On the L4, dense first exhausted memory at 4,096. The [complete measurements](real-eval/RESULTS_REAL_EVAL.md#q4--cuda-scaling) include both precisions, rank 16, wall times and throughput.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/a100_l4_m4_benchmark_dark.png">
  <img src="figures/a100_l4_m4_benchmark_light.png" alt="Latency, memory, speedup and BF16 stack time on A100 and L4 with M4 Pro reference measurements" width="100%">
</picture>

**Scope of the comparison.** The CUDA benchmark starts from fixed-basis packed H² on synthetic family A layouts. The Nucleo wrapper materializes full pair tensors and estimates bases from current inputs. The [M4 Pro implementation](RESULTS_V5.md) also uses different basis updates and kernels. These results establish neither a whole-model speedup nor a pure hardware comparison.

**Numerical stability.** Eleven FP16 stack configurations returned nonfinite outputs. In paired repeats with fresh inputs, ten of eleven failed without rescaling and all eleven stayed finite after rescaling. Accuracy after rescaling remains unverified. At N = 8,192 the rank-12 BF16 stack completed 48 outgoing and incoming pairs in 17.058 s on A100 and 54.682 s on L4.

## Zero-shot real-weight evaluation on frozen Nucleo v1.0.4 (155 structures)

The folding experiment replaced both TriMul directions in all 48 Pairformer blocks without retraining. Five draws for each of six RNAs and five main arms yielded 150 structures. Five additional full-rank controls on 10ZT brought the total to **155**. Corresponding arms used identical initial diffusion noise, verified by SHA-256.

**Full-rank gate on 10ZT.** At r = b = 32, maximum FP32 errors were 7.63e−6 outgoing, 1.91e−5 incoming and 9.77e−4 for final Z₄₈. The matched structure scored **1.00000 TM and 0.000145 Å C1′ RMSD** against stock. Both FP16 directions passed the revised relative Frobenius criterion. The [gate record](real-eval/results/gate.json) retains the original absolute errors.

<details>
<summary>Full-rank tolerances and drift over ten recycles</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/exactness_gate_dark.png">
  <img src="figures/exactness_gate_light.png" alt="Single-layer tolerance ratios and final pair tensor errors for each recycle of 10ZT" width="100%">
</picture>

</details>

The first two columns compare with native structures. The final two compare each prediction with the corresponding stock draw. Each row averages 30 structures.

| Arm | Native TM | Native lDDT | TM vs stock | C1′ RMSD vs stock |
|---|---:|---:|---:|---:|
| Stock | 0.42211 | 0.62520 | 1.00000 | 0.000 Å |
| **Rank 16** | **0.41705** | **0.62460** | **0.97003** | **0.945 Å** |
| Rank 12 | 0.41175 | 0.62367 | 0.94450 | 1.572 Å |
| Rank 8 | 0.37175 | 0.60683 | 0.84691 | 6.497 Å |
| Adaptive | 0.40832 | 0.62217 | 0.94023 | 1.875 Å |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/end2end_3d_retention_dark.png">
  <img src="figures/end2end_3d_retention_light.png" alt="Pair drift, paired native TM and lDDT differences, and agreement with stock by RNA" width="100%">
</picture>

**NO-GO for a zero-regression drop-in.** Rank 16 changed mean native TM by −0.00506 (paired 95% bootstrap interval −0.01646 to +0.00042). Four draws gained clashes. The worst 9YN7 draw scored 0.598 TM against stock. The two shortest RNAs had no admissible far tiles. Across the four targets with compression, rank-16 agreement averaged 0.95504 TM and 1.41725 Å C1′ RMSD.

**Later layers are harder to compress.** On five inputs spanning 100–1,024 residues, mean dual-tree rank-12 update error rose from **10.89% in blocks 0–23 to 27.96% in blocks 24–47**. This reverses the pattern motivating the synthetic dense-first schedule. That schedule compressed the more sensitive half and trailed uniform rank 12. Higher rank in blocks 24–47 is the next experiment to test.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/real_nucleo_spectra_dark.png">
  <img src="figures/real_nucleo_spectra_light.png" alt="Singular spectra and rank-dependent TriMul error by layer and ordering on frozen RNA inputs" width="100%">
</picture>

At rank 12, the dual-tree basis captured 99.694% of pair-tensor energy, yet the complete gated update had 19.424% mean error. Spectral ordering reduced whole-update error while keeping more tiles exact. The [ordering comparison](real-eval/RESULTS_REAL_EVAL.md#q1--frozen-pair-representations) does not establish an advantage at equal far-field coverage.

## Falsifier results: QTT-MPO and Cauchy–Schwarz IM-TriAttn

**IM-TriAttn · NO-GO as proposed.** On frozen Nucleo triangle attention, Cauchy–Schwarz interval bounds left **84.44% of starting-node and 79.10% of ending-node** far-field query–head–node triples requiring exact refinement. At leaf size 32, tail gap 8 and spread limit 1, the bounded-spread case certified zero triples in either orientation. Even with 24 pivots per axis selected from the true outputs, far-field interpolation errors reached 14.89% and 18.61%. [Full attention verdict](real-eval/PHASE1_IM_TRIATTN_VERDICT.md)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/im_triattn_audit_dark.png">
  <img src="figures/im_triattn_audit_light.png" alt="Attention output rank, interpolation errors, exponential bias spectra and exact refinement fractions" width="100%">
</picture>

**QTT-MPO · NO-GO for these pair tensors.** At tolerance 0.01, the QTT bond dimension grew approximately as $N^{0.75}$ on synthetic families A and B. At N = 8,192 the observed bond dimension was 680, versus a break-even value near 59. The product representation requires the square of the bond dimension. [QTT measurements](RESULTS_V4.md)

![QTT bond dimension against N for synthetic graph families](figures/v4_qtt_entanglement.png)

## Mathematical formulation

**Exact permutation invariance.** For any permutation matrix $P$,
$$P\,\bigl(A^{(c)} (B^{(c)})^\top\bigr) P^\top = (P A^{(c)} P^\top)(P B^{(c)} P^\top)^\top .$$
LayerNorm, the gates and the channel projections act entrywise in $(i, j)$, so they commute with $P$. Reordering the graph therefore changes cost and compressibility, never the result ([RESULTS.md](RESULTS.md), Theorem 1).

**Outerplanar dual-tree centroid bisection.** For outerplanar graphs (treewidth $\le 2$), the nested-chord structure defines a dual vertex tree. Its preorder is bisected recursively, with each cut within $1/6$ of the weighted centroid. The sparsity constant $C_{sp}$ (family A, $b = 32$) is:

| N | 1,024 | 2,048 | 4,096 | 8,192 |
|---|---:|---:|---:|---:|
| 2D spectral order (v1) | 13 | 30 | 66 | 163 |
| dual-tree order (v2) | 9 | 12 | 17 | 14 |

The bound is empirical. At most 10 near blocks per row were measured for $N \le 8{,}192$. Treewidth $\le 2$ bounds the separators, but it does not by itself give $O(1)$ interfaces for every interval cluster ([RESULTS_V2.md](RESULTS_V2.md), Upgrade 1).

**Hierarchical $\mathcal{H}^2$ decomposition.** The representation follows Hackbusch and Börm. Split $A = A_{\text{near}} + \tilde A_{\text{far}}$ and $B$ the same way. The product then expands exactly into four terms, $Y = T_1 + T_2 + T_3 + T_4$:
- $T_1$: near × near;
- $T_2$, $T_3$: the two cross terms, through $r \times r$ cores;
- $T_4$: far × far, in nested bases.

All four terms are needed: removing any one fails an independent float64 check. In `v5`, one $(Mr) \times (Mr)$ GEMM per channel chunk produces $Z$, which serves both far and near outputs. An exact correction removes the near-pair overcount:
$$T_{4,c} = Z[u, v] - Q_u^\top M_2 - M_3 Q_v - \textstyle\sum R_A R_B^\top .$$
At $r = p = b$ the result equals the dense block to $7.6 \times 10^{-8}$ to $1.3 \times 10^{-7}$ in fp32. This holds for all three graph families and both directions ([RESULTS_V5.md](RESULTS_V5.md), §1 and §4).

**Oversampled QDEIM cross interpolation.** The method follows Drmač and Gugercin. The nonlinearity $\Phi$ (LayerNorm, gating) is evaluated only on $p \times p$ skeletons $Y[I_u, I_v]$. The skeleton is lifted with the output basis: $\tilde S = P_u\, Y[I_u, I_v]\, P_v^\top$, with $P = E^{+}$. This gives
$$\|Y - W_u \tilde S W_v^\top\|_F \le (1 + \|P_u\|_2 \|P_v\|_2)\,\|R\|_F ,$$
where $R$ is the best-approximation residual in the bases $W_u, W_v$. The map is exact at $p = r = b$.

Shared pivots across channel groups need oversampling of about $p \approx 1.5\,r$. The median $\kappa(E)$ was 1.0–2.9 over 78 ablation runs. No $N \times N$ evaluation of $\Phi$ is performed ([RESULTS_V3.md](RESULTS_V3.md), Theorem 1).

**Cross-fiber basis update.** Each new cluster basis is fitted to output fibers sampled exactly at $s$ far partners. Evaluation costs $O(M s b p C^2)$, linear in $N$. A randomized Rayleigh–Ritz step follows. This is one augment-and-truncate step in the spirit of the BUG integrator for dynamical low-rank approximation (Koch–Lubich; Ceruti–Lubich). It is **not** a Galerkin BUG step: each block is a fresh nonlinear map, and no tangent-space ODE is integrated. Over 48 stacked blocks the bases evolve without materializing an $N \times N$ slice ([RESULTS_V3.md](RESULTS_V3.md), Proposition 2).

**Alpert multiwavelet native Level-2 formulation (`v5B`).** `v5B` uses fixed, orthonormal piecewise-Legendre (Alpert) bases. The measured orthonormality error is $\le 4.4 \times 10^{-16}$. It needs no fiber passes and no host eigensolves, and it uses $C_h = 32$ hidden channels, rank $r = 8$ and int8 near blocks. `v5B` defines its own model: it is not dense-equivalent ([RESULTS_V4.md](RESULTS_V4.md), [RESULTS_V5.md](RESULTS_V5.md) §7).

**Falsifier: quantics tensor trains.** The QTT route was tested with an exact TT-SVD and an MPO × MPO contraction. At an untruncated bond, the relative error is $\le 6.9 \times 10^{-7}$. On outerplanar and genus-1 graphs at $\varepsilon = 10^{-2}$, the bond dimension grows as $\chi \sim N^{0.75}$, reaching 680 at $N = 8{,}192$. On the 2D grid, the Delaunay family and white noise it sits at the rank bound $4^{L/2}$.

The $A B^\top$ MPO needs bond $\chi^2$ ($4.6 \times 10^5$ at $N = 8{,}192$), while break-even is $\chi^\ast \approx 59$. On these planar interaction graphs, $\mathcal{H}^2$ dominates QTT ([RESULTS_V4.md](RESULTS_V4.md), T4).

## Results (Apple M4 Pro, fp16, $C = 128$, family A)

**Measured roofline** (`experiments/exp13_roofline_probe.py`):
- MLX fp16 GEMM: 6.06 TFLOPS at $4096^3$, 4.06 TFLOPS at $1024^3$.
- bf16 GEMM: 5.96 TFLOPS. fp32 GEMM: 5.37 TFLOPS.
- Memory: 217 GB/s DRAM copy, 308 GB/s fp16 add.

Dense, v3, v4 and v5 come from one benchmark run with the same 1 GB allocator-cache cap.

| Method, one block | $N = 2{,}048$ | $N = 4{,}096$ | $N = 8{,}192$ | $N = 16{,}384$ | 48-block drift |
|---|---|---|---|---|---|
| dense MLX | 728 ms · 6.32 GB | cannot run (≥ 16 GB) | cannot run (≥ 64 GB) | cannot run (≥ 256 GB) | 0 |
| v2 persistent, $r = 8$ | 1,904 ms · 2.03 GB | 7,185 ms · 5.57 GB | — | — | 5.5% (RESULTS_V2 setting) |
| v3-fast | 365 ms · 0.74 GB | 1,099 ms · 2.17 GB | 3,568 ms · 6.85 GB | — | 9.95% ($b = 64$) |
| v4-fast | 341 ms · 0.81 GB | 903 ms · 1.76 GB | 2,697 ms · 5.21 GB | — | 9.95% ($b = 64$) |
| **v5A-fast** | **215 ms · 0.74 GB** | **565 ms · 1.71 GB** | **1,759 ms · 4.49 GB** | not launched (est. 18–83 GB) | **9.94%** |
| v5A-accurate (full cores) | 1,960 ms · 1.94 GB | 7,253 ms · 7.81 GB | not run (est. > 8 GB) | — | **0.47%** |
| **v5B** (own model) | **53 ms · 0.79 GB** | **137 ms · 1.69 GB** | **391 ms · 3.38 GB** | **2.1 s · 7.29 GB** | n/a |

- **v5A vs v4.**
  - Speed: 1.60× faster at $N = 4{,}096$, 1.53× at $8{,}192$.
  - Hardware use: 20–22% of the measured fp16 GEMM roofline, counting useful work only (695 GFLOP per block at $4{,}096$). v4 reached 13%.
  - Without the 1 GB cache cap the $4{,}096$ block runs in 475 ms, but uses about 7 GB of allocator cache.
- **48-block stacks.**
  - v5A-fast-q8: 31.7 s at $4{,}096$ and 99 s at $8{,}192$ (5.35 GB peak).
  - v5B: 9.2 s and 25.4 s.
  - All stacks stayed finite after every block.
- **v5B against dense.** 13.7× faster at $N = 2{,}048$.
- **Verification.**
  - 126 of 126 tests pass (v1 48, v2 18, v3 17, v4 22, v5 21).
  - $\texttt{mx.all(mx.isfinite(.))}$ was asserted on every benchmarked output.
  - Every run had a 5 ms / 10.5 GB memory watchdog, and an 8 GB footprint estimate ran before every launch.

## Benchmark figures

All panels are drawn from the recorded JSON results by `experiments/make_figures_benchmarks.py`, in light and dark variants.

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/bench_latency_dark.png"><img src="figures/bench_latency_light.png" alt="One-block latency against N for dense, v3, v4, v5A and v5B" width="100%"></picture>

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/bench_memory_dark.png"><img src="figures/bench_memory_light.png" alt="Peak active GPU memory against N, with the dense lower bound, the 10.5 GB watchdog and the 24 GB machine limit" width="100%"></picture>

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/bench_n4096_dark.png"><img src="figures/bench_n4096_light.png" alt="At N = 4096: one-block latency and 48-block stack time for v3, v4, v5A and v5B" width="100%"></picture>

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/bench_pareto_dark.png"><img src="figures/bench_pareto_light.png" alt="Latency at N = 2048 against 48-block drift for the fast and accurate configurations" width="100%"></picture>

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/bench_stages_dark.png"><img src="figures/bench_stages_light.png" alt="Per-stage time of one block at N = 4096, v4 against v5A" width="100%"></picture>

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/bench_cache_dark.png"><img src="figures/bench_cache_light.png" alt="Effect of the MLX allocator cache cap on v5A latency and on active plus cache memory at N = 4096" width="100%"></picture>

## Report figures

![Measured roofline and per-stage time breakdown, v4 against v5A](figures/v5_roofline_and_breakdown.png)

![Speed-up and peak memory against N, all methods from one run](figures/v5_speedup_and_vram.png)

![Dual-tree partition scaling, family A](figures/v2_familyA_dualtree_scaling.png)

## Scope, limitations and negative findings

- **Synthetic v1–v5 experiments.** The original benchmarks use four synthetic graph families: outerplanar (A), genus-1 (B), 2D grid / Delaunay (C) and a white-noise falsifier. The separate frozen-weight study uses RNA inputs and Nucleo v1.0.4.
- **The fast setting is lossy at $b = 64$.**
  - `v5A-fast` drifts 9.9% after 48 blocks at $b = 64$, the block size of every speed benchmark. The 3.93% figure holds at $b = 32$.
  - The settings that keep drift at or below 0.5% take 7–10 s per block at $N = 4{,}096$.
- **Factored far cores do not rescue the accurate setting.**
  - Rank 2 drifts 8.2% after 48 blocks; rank 4 drifts 2.2%.
  - The accurate setting fits at $N = 4{,}096$ but not at $8{,}192$ (estimate 14.7 GB).
- **Missed targets.**
  - Speed: 4–8× over v4 at $N = 4{,}096$ (FAIL; 1.60× measured).
  - Memory: ≤ 650–900 MB at $N = 4{,}096$ (FAIL; 1.71 GB).
  - Memory: ≤ 1.8 GB at $N = 8{,}192$ (FAIL; 4.49 GB).
  - $N = 16{,}384$ fits only with `v5B` under the M4 Pro watchdog.
- **`v5B` is a native architecture.** It does not reproduce a dense layer.
- **Forward inference only on MLX/Metal.** The MLX/Metal path (v2–v5) runs forward inference only. Gradients are verified in the v1 PyTorch implementation: `gradcheck` passes in float64, and over 48 blocks the weight gradients have cosine ≥ 0.9999998 with dense.
- **Where dense still wins.**
  - At $N = 512$, dense takes 27 ms and `v5A` 32 ms.
  - At $N = 1{,}024$, v3 and v4 are at parity with dense (132–134 ms vs 136 ms); `v5A` is faster (78 ms).
  - In the original synthetic tests, for a random ordering or white-noise input there is no admissible low-rank far field, so the hierarchical formats give no advantage.
- **M4 Pro measurement conditions.** The v5 timings are from one machine with a load average of 2.2–2.9. One external CPU-bound process ran throughout.
- **No formal verification.** The exactness statements are proved in the RESULTS reports and checked numerically. They are not formalized in Lean.

## Repository map

```
planar-trimul/
├── planar_trimul/   source: layouts, H² operators, v2–v5 engines, Metal kernels (v5_metal.py)
├── tests/           126 tests: exactness, drift, complexity slopes, falsifiers
├── experiments/     experiment, figure and table scripts (exp1–exp14, make_figures_*)
├── real-eval/       frozen RNA study, CUDA benchmarks, scripts and compact evidence
├── figures/         synthetic and frozen-weight figures, including theme variants
├── results/         compact JSON results and Markdown tables
├── RESULTS.md       v1: flat H² and H-tree, theorems, spectral order
├── RESULTS_V2.md    v2: dual-tree partition, persistent H² state, Metal kernels
├── RESULTS_V3.md    v3: QDEIM skeletons, cross-fiber bases, grouped H²
├── RESULTS_V4.md    v4: drift and quantization, QTT falsifier, Alpert bases
├── RESULTS_V5.md    v5: roofline, fused Metal near output, single far GEMM
└── requirements.txt
```

## Reproduction

[Real-weight study and CUDA verification](real-eval/RESULTS_REAL_EVAL.md#reproduction-and-data-provenance) · [Compact evidence](real-eval/results/)

Requirements: macOS on Apple Silicon and Python 3.12. Run the commands from the repository root.

```bash
cd results/engineering/planar-trimul
python3.12 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python -m pytest tests/ -q
```

The test run takes several minutes and prints `126 passed`. The v5 measurements are replayed with:

```bash
.venv/bin/python experiments/exp13_roofline_probe.py
.venv/bin/python experiments/exp14_v5_benchmark.py
.venv/bin/python experiments/make_figures_v5.py
.venv/bin/python experiments/make_figures_benchmarks.py
```

Each benchmark point runs in its own subprocess under the 10.5 GB watchdog (`experiments/memguard.py`). Points estimated above 8 GB are skipped. Earlier stages are replayed with the commands in the *Reproduce* section of each RESULTS file.

## References

- W. Hackbusch, *Hierarchical Matrices: Algorithms and Analysis*, Springer, 2015.
- S. Börm, *Efficient Numerical Methods for Non-local Operators: $\mathcal{H}^2$-Matrix Compression, Algorithms and Analysis*, EMS, 2010.
- Z. Drmač and S. Gugercin, A new selection operator for the discrete empirical interpolation method, *SIAM J. Sci. Comput.* 38 (2016).
- O. Koch and C. Lubich, Dynamical low-rank approximation, *SIAM J. Matrix Anal. Appl.* 29 (2007).
- G. Ceruti and C. Lubich, An unconventional robust integrator for dynamical low-rank approximation, *BIT* 62 (2022).
- B. Alpert, A class of bases in $L^2$ for the sparse representation of integral operators, *SIAM J. Math. Anal.* 24 (1993).
