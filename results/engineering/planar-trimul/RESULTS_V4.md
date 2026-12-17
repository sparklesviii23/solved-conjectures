# PlanarTriMul v4: simdgroup near kernel, resident quantization, QTT and Alpert bases

Pomirleanu Vlad-Andrei, 16 December 2026

Hardware: Apple M4 Pro (24 GB unified memory), MLX 0.32.5, native Metal through `mx.fast.metal_kernel`.
All runs are local. Unless noted: fp16 entries, C = 128, b = 64, family A (dual-tree order) for speed and
memory, all three families for drift. Every benchmarked output was checked with `mx.all(mx.isfinite(.))`.

## 1. Verdict against the v4 targets

| target | result | verdict |
|---|---|---|
| **T1a** v4A 2.5-3x faster than v3-fast at N = 4096 and 8192 | v4A-fast 936 vs 1,122 ms (**1.20x**) at 4096; 2,721 vs 3,718 ms (**1.37x**) at 8192 | **FAIL** |
| **T1b** v4A-fast / v4C 5-15x faster than dense at N = 2048-4096 | at 2048: v4A-fast **2.12x** (344 vs 728 ms), v4C r 8 **4.13x** (176 ms); dense cannot run at 4096 (state alone 4 GB, workspace > 10.5 GB) | **FAIL** (best 4.1x) |
| **T2a** N = 4096 peak <= 600 MB (stretch 400 MB) | v4C r 8 1.28 GB, v4A-fast 1.63 GB (state 0.27 GB) | **FAIL** (2.1x above) |
| **T2b** N = 8192 peak <= 1.8 GB | v4C r 8 3.20 GB, v4A-fast 5.21 GB | **FAIL** (1.8x above) |
| **T2c** N = 16384 runs under 10.5 GB | no engine launched: pre-launch estimates 12.5 GB (v4C r 8) to 131 GB | **FAIL** (not demonstrated) |
| **T3** 48-block drift <= 0.50% | 8 exact blocks then r 32, p 48, G 8 (N = 1024, b = 64): A **0.46%**, B **0.47%**, C **0.29%**; r 48 throughout: 0.34 / 0.33 / 0.29%; N = 512, b = 32: 8 exact then r 24: 0.29 / 0.29 / 0.21% | **PASS** at N <= 1024; this configuration does not fit the memory budget at N >= 4096 |
| **T4** honest QTT verdict | chi ~ N^0.75 (A, B, eps 1e-2: 680 at N = 8192); C and white noise sit at the rank bound 4^(L/2); the A B^T MPO needs bond chi^2 (4.6e5 at 8192) against a break-even chi* ~ 59 | **QTT does not apply** to these pair tensors (section 6) |
| v4A exact at r = p = b, no quantization | 1.15e-7 (fp32, all families, both directions, both near kernels); 2.0e-4 (fp16) | **PASS** (tests) |
| v4B exact at untruncated chi (N = 32, 64, 128) | 3.7e-7, 6.4e-7, 6.9e-7 | **PASS** (tests) |
| v4C 40-step training | loss 2.100 -> 0.369 (r 8), 2.141 -> 0.365 (r 16), finite throughout | **PASS** (converges) |
| 83 existing tests | 48 v1 + 18 v2 + 17 v3 + 22 v4 = **105 passing** | **PASS** |

**Operating points** (all in `experiments/exp12_v4_full_benchmark.py`):

| name | engine | configuration | 48-block drift (max of 3 families) |
|---|---|---|---|
| v3-fast | V3Engine | G 1, r 12, p 12 | 3.93% (N = 512, b = 32) |
| v4A-fast | V4Engine | G 1, r 12, p 12, simdgroup near kernel, bf16 far cores, int8 near store | 4.36% (family A only, N = 512, b = 32) |
| v4A-accurate | V4Engine | G 8, r 32, p 48 (timed in steady state, after the exact prefix) | 0.47% with 8 exact blocks (N = 1024, b = 64) |
| v4C r 8 / r 16 | AlpertNative | G 1, fixed Legendre bases, bf16 cores | not an approximation of the dense stack (34% at r 8); trained as its own model |

**Incidents** (memory; all reported, none hidden):
1. **Hard-ceiling breach.** v4A-accurate at N = 8192 was launched without a footprint pre-check. The
   watchdog sampled **16.56 GB**, above the 12 GB ceiling, and then terminated the process (exit 3).
   - Cause: compressing the state builds the far cores in fp32. At r = 32 that is 15,856 blocks x 128
     channels x 32^2 x 4 B = 8.3 GB, and `mx.concatenate` holds a second copy. One allocation of that
     size lands between two 5 ms samples, so a sampling watchdog cannot stop it.
   - The v3 benchmark had a footprint pre-check; the new v4 script did not.
   - Fix: `footprint_gb` (3 x near + 4 x fp32 cores + 1.5 GB) now runs before every launch, and points
     above 8 GB are not started. Every N = 16384 point was skipped this way.
   - The estimate is conservative: 0.6-0.8x of the measured peaks at N = 8192.
2. **Watchdog stops at 10.5-12 GB:**
   - v4A-accurate at N = 4096: 10.66 GB (the same configuration as the adaptive-rank probe in
     section 5);
   - the 40-step Alpert training with the complete basis (r = 32) under autograd: 10.58 GB.
3. **QTT experiment on the CPU.** `memguard` watches MLX memory only, and the QTT runs are numpy.
   - The first exp11 run reached about 8.6 GB resident. Its column-blocked Gram cast whole 4M-column
     blocks to float64. I stopped it.
   - Fixes: 64 MB blocks in `tt_svd`, plus a resident-memory guard (`ps`, every 50 ms, 10.5 GB).
   - That guard then stopped four runs: family A at N = 16384 (11.15 GB), family C at 8192
     (10.56 GB), white noise at 4096 (10.50 GB), and the MPO product at N = 128 (10.65 GB).
   - The last was a bug: the Gram-based TT-SVD kept round-off modes beyond the exact rank bound, so
     the bond reached 145 where 64 is the bound. Fixed in `tt_svd`. An earlier unguarded quick check
     of the same code at N = 128 completed; its peak was not recorded.

**Timing conditions.** Up to the profiling in section 5, five external CPU-bound processes (another
project) kept the load average at about 9. All benchmark timings in this report were taken after they
had finished: load 2.4-3.6, with one external process on one core. Dense fp16 at N = 2048 measured
728 ms here, against 873 ms in RESULTS_V3. Ratios in this report use same-session measurements
only.

## v1 -> v2 -> v3 -> v4A -> v4B -> v4C (C = 128, family A, one block)

| N = 2048, fp16 | latency | x dense | peak GB (incl. state) | 48-block drift |
|---|---|---|---|---|
| dense MLX | 728 ms | 1.00 | 6.32 | 0 |
| v1 flat H^2, dense state, r 8 | not run at 2048 (> 10.5 GB); 387 ms at 1024 (RESULTS_V3) | - | 3.29 at 1024 | 1.9% (r 8, family A) |
| v2 persistent, r 8, fp32 cores | 1,904 ms (RESULTS_V3) | 0.38 | 2.03 | 5.5% |
| v3-accurate (G 8, r 16, p 24) | 822 ms (RESULTS_V3) | 0.89 | 0.97 | 1.74% |
| v3-fast (G 1, r 12, p 12) | 366 ms | 1.99 | 0.75 | 3.93% |
| **v4A-fast** | **344 ms** | **2.12** | **0.62** | 4.36% (family A) |
| **v4A-accurate** (r 32, p 48, G 8) | 1,496 ms | 0.49 | 2.79 | **0.47%** (8 exact blocks first) |
| **v4B** QTT | no block: one channel compresses to 2.27 MB (eps 1e-2) vs 2.87 MB H^2 and 16.8 MB dense; the A B^T MPO has bond 252^2 = 63,504 | - | - | - |
| **v4C r 8** (Alpert native) | **176 ms** | **4.13** | **0.55** | own model (trained) |
| v4C r 16 | 299 ms | 2.44 | 0.84 | own model (trained) |

| N = 4096 / 8192, fp16 | 4096 latency | 4096 peak GB | 8192 latency | 8192 peak GB |
|---|---|---|---|---|
| dense | cannot run | >= 16 | cannot run | >= 64 |
| v2 r 8 (RESULTS_V3) | 7,185 ms | 5.57 | - | - |
| v3-fast | 1,122 ms | 2.17 | 3,718 ms | 6.85 |
| v4A-fast | 936 ms | 1.63 | 2,721 ms | 5.21 |
| v4A-accurate | watchdog stop (10.66 GB) | - | watchdog stop (16.56 GB, incident 1) | - |
| v4C r 8 | **583 ms** | **1.28** | **1,359 ms** | **3.20** |
| v4C r 16 | 982 ms | 2.53 | 3,541 ms | 8.60 |

## 2. Where v4A's time and memory go, and why T1/T2 fail

**Time.** v3-fast at N = 4096 (G 1, r 12, p 12) spends 1,036 ms in stage A+B, split as follows:

| term | ms |
|---|---|
| far skeleton restrict (per chunk in v3) | 211 |
| T4 gather | 179 |
| near a/b maps | 119 |
| near projections | 88 |
| T2 | 77 |
| **far x far core GEMM** | **64** |
| T1 near kernel | 59 |
| T3 | 54 |
| dense scatter | 34 |
| correction | 33 |

The directive's premise was that the flat M^2 far contraction is the wall. It is not: the far x far
GEMM is 6% of the block, so Bridge 4 can save at most about 7% of the block time (section 3). v4A
removes the per-chunk skeleton restriction (it now runs once per block) and replaces T4's gather with
a core GEMM. It also runs T1 on simdgroup matrix instructions. Those three changes give the
1.2-1.4x. The remaining time is near-field work that scales with E b^2 C: maps, projections, T2
and T3. None of the v4 bridges reduces that work.

**Memory**, v4A-fast at N = 4096:
- State: 0.274 GB (near int8 0.143 + far cores bf16 0.131).
- Stage A+B peak: 1.625 GB. The y outputs held for stage C are 0.40 GB.
- Stage C peak: 0.98 GB.

The 600 MB target is therefore below state + y (0.67 GB) before any workspace. It would need y
streamed into stage C per chunk, and a factored far-core state (section 3).

## 3. Bridge 4: far-field structure and adaptive rank (`bcr_htree_engine.py`)

- `far_far_flat` is the M r x M r core GEMM. `far_far_levels` evaluates the same far x far sum split
  by the tree level of the summation cluster (BCR non-standard form). Both are exact, and agree to
  1e-10 (test).
- With strong admissibility, every leaf still meets every far pair, so the split does not reduce
  the M^3 r^3 count.
- Given the 6% share above, the v4 engine keeps the flat GEMM.
- **Adaptive per-block rank** (`adaptive_ranks`, `results/v4_adaptive_rank.json`) measures the real
  far cores after 4 blocks. Most rank-12 / rank-32 cores carry rank 1-2:

| state | tol (core-relative) | mean rank | max rank | relative error | factored storage / full cores |
|---|---|---|---|---|---|
| N = 1024, r 12 | 1e-2 | 1.91 | 6 | 0.48% | 0.33 |
| N = 1024, r 32 | 1e-2 | 1.92 | 7 | 0.48% | **0.12** |
| N = 4096, r 12 | 1e-2 | 1.67 | 9 | 0.44% | 0.29 |
| N = 4096, r 12 | 1e-1 | 1.12 | 4 | 1.50% | 0.19 |

  This is the largest remaining memory lever: the r = 32 accurate cores at 12% of their size would
  fit N = 4096. It is measured, not integrated: its effect on 48-block drift is untested.

## 4. Bridge 5: near field (`simdgroup_metal.py`, `near_compress.py`)

**simdgroup kernel.**
- `simd_near_trimul` assigns one threadgroup per (near block, channel) and (b / 16)^2 simdgroups,
  each owning a 16 x 16 output tile as 2 x 2 `simdgroup_float8x8` accumulators.
- Operands are `simdgroup_half8x8` (fp16) or float, with B loaded transposed, and fp32
  accumulation. Inputs come from the CSR triple list.
- It is now the default.

| N, b | dtype | simdgroup | scalar 4x4 (v2) | MLX gather + matmul | parity vs reference |
|---|---|---|---|---|---|
| 1024, 32 | fp32 / fp16 | 0.55 / 0.30 ms | 0.65 / 0.55 | 1.39 / 1.31 | 5.6e-7 / 3.3e-4 |
| 2048, 64 | fp32 / fp16 | 1.87 / 1.24 ms | 2.29 / 2.07 | 5.16 / 4.50 | 8.3e-7 / 3.4e-4 |
| 4096, 64 | fp32 / fp16 | 2.74 / **2.46 ms** | 4.43 / 4.26 | 10.73 / 10.05 | 8.2e-7 / 2.7e-4 |

T1 was 59 ms of a 1,036 ms block, so the 1.7x kernel gain moves the block by about 2%.

**Resident quantization.**
- Mechanism: `QuantNear` is MLX affine quantization in groups of 64, with an optional normalized
  Walsh-Hadamard rotation over channels. `NearStore` is a chunked near state whose chunks stage C
  consumes and releases: the 1-copy handoff.
- Bytes at N = 4096: near 0.29 -> 0.14 GB (int8); far cores 0.26 -> 0.13 GB (bf16).
- Measured 48-block drift (N = 512, b = 32, G 8, r 16, p 24, all three families):

| configuration | A | B | C |
|---|---|---|---|
| fp16 near, fp32 cores (base) | 1.74% | 1.65% | 0.84% |
| int8 near | 2.41% | 2.33% | 2.61% |
| int8 near, Hadamard-rotated | 2.35% | 2.25% | 2.75% |
| bf16 cores | 1.98% | 1.85% | 1.01% |

- At r = b (otherwise exact), int8 alone leaves a 1.64% floor (Hadamard: 1.56%).
- int4 drifts 25% and is rejected.
- Hadamard rotation does not materially help: the near blocks are not outlier-dominated.

**16 x 16 sub-blocks** (`subblock_analysis`, N = 1024, b = 64, `results/v4_subblock.json`).
- A tile is structural if it holds a graph edge or is (next to) the diagonal of a diagonal block.
- The other tiles were stored at rank r_sub:

| family | structural tiles | rank 4: error / bytes | rank 8: error / bytes |
|---|---|---|---|
| A | 29.1% | 2.06% / 0.65 | 0.56% / 1.00 |
| B | 28.5% | 1.46% / 0.64 | 0.36% / 1.00 |
| C | 15.0% | 1.01% / 0.58 | 0.20% / 1.00 |

- Rank 8 saves nothing (2 x 16 x 8 = 16^2). Rank 4 saves 35-42%, at near-field errors that would
  exceed the T3 budget on their own. Not adopted.

## 5. Drift to the 0.5% target (`exp10_v4_drift_and_quant.py`, `figures/v4_drift_to_zero.png`)

**N = 1024, b = 64** (the speed benchmarks' block size), G 8, all three families, 48 blocks, against
dense fp32 PyTorch:

| configuration | A | B | C |
|---|---|---|---|
| r 16, p 24 | 5.30% | 5.45% | 1.49% |
| r 24, p 36 | 1.69% | 1.70% | 0.86% |
| r 32, p 48 | 0.76% | 0.79% | 0.58% |
| 4 exact blocks, then r 24 | 0.97% | 1.00% | 0.58% |
| 8 exact blocks, then r 24 | 0.86% | 0.90% | 0.48% |
| **8 exact blocks, then r 32, p 48** | **0.46%** | **0.47%** | **0.29%** |
| r 48, p 64 | 0.34% | 0.33% | 0.29% |

**N = 512, b = 32:**

| configuration | A | B | C |
|---|---|---|---|
| r 16, p 24 (v3-accurate) | 1.74% | 1.65% | 0.84% |
| r 24, p 32 | 0.53% | 0.52% | 0.40% |
| s = 12 partners (r 16) | 1.66% | 1.56% | 0.83% |
| 8 exact, then r 16 | 1.05% | 1.03% | 0.56% |
| 12 exact, then r 16 | 0.99% | 0.97% | 0.52% |
| **8 exact, then r 24** | **0.29%** | **0.29%** | **0.21%** |
| **12 exact, then r 24, s 12** | **0.25%** | **0.24%** | **0.19%** |

Findings:
- Rank is the lever.
- Early exact blocks cut drift by a further ~40%. Errors made in early blocks are amplified by the
  later ones.
- More fiber partners (s 6 -> 12) change little.
- The cost: the passing configurations hold r / b >= 0.5 and fp32 cores, and v4A-accurate is 2x
  slower than dense at N = 2048. Making it fit at N >= 4096 needs the factored cores of section 3.

## 6. v4B: quantics tensor trains (`qtt_trimul.py`, `exp11_qtt_vs_h2.py`, `figures/v4_qtt_entanglement.png`)

**Format.**
- Folding: row bit i_l and column bit j_l share site l (s_l = 2 i_l + j_l). A pair matrix is an MPO
  with L = log2 N cores [chi, 4, chi].
- `tt_svd` is sequential truncated SVD through float64 Grams, with error <= eps ||A||_F.
- `mpo_product_abt` is the exact site-wise product for Y = A B^T (bond chi_A chi_B, summing the
  shared bit k_l). `tt_round` is QR followed by truncated-SVD rounding.

**Exactness** at eps = 1e-9 (Gaussian A, B): relative error 3.7e-7 (N = 32), 6.4e-7 (64), 6.9e-7
(128). Bond dimension chi = 16, 64, 64, the rank bounds.

**chi(N)**, one generator channel in dual-tree order:

| family | eps | N = 256 | 512 | 1024 | 2048 | 4096 | 8192 | fit |
|---|---|---|---|---|---|---|---|---|
| A outerplanar | 1e-2 | 52 | 90 | 153 | 252 | 452 | 680 | N^0.75 |
| A | 1e-3 | 113 | 191 | 488 | 763 | 2081 | 3113 | N^1.0 |
| B genus 1 | 1e-2 | 63 | 99 | 165 | 268 | 457 | 703 | N^0.71 |
| C Delaunay | 1e-2 | 198 | 249 | 722 | 959 | 2668 | (RSS guard) | rank bound |
| white noise | 1e-2 | 250 | 256 | 999 | 1024 | (RSS guard) | | rank bound 4^(L/2) |

**Verdict** (T4):
1. **Storage.** For A and B at eps 1e-2, QTT beats dense (7% of dense at N = 8192). It beats the r 12
   H^2 state below N ~ 4096 (0.33x at 256, 0.79x at 2048), and ties or loses above (1.03-1.08x at
   8192). Bytes grow as N^1.59 against N^1.24 for H^2, so H^2 wins asymptotically. At eps 1e-3, and
   for family C and noise at any eps, QTT is no smaller than dense.
2. **Contraction.** The A B^T product has bond chi^2 before rounding, and rounding costs O(L chi^6).
   Break-even with the dense O(N^3) product is chi* ~ (N^3 / L)^(1/6): **chi* ~ 30 at N = 2048** and
   **~59 at 8192**. The measured chi is 252 and 680, 8-12x above chi*. The intermediate bond at
   N = 8192 would be 4.6e5.
3. **Cause.** QTT compresses translation-structured (Toeplitz-like) matrices; a 1D exponential kernel
   at N = 1024 has chi = 3 (test). These pair matrices are graph-distance kernels on planar graphs.
   The dual-tree order makes them hierarchically low-rank (H^2), but not low-rank in the binary-digit
   cuts that QTT uses.
4. **Not implemented:** cross interpolation (QTCI / TT-cross), which would avoid building from dense.
   It would not change chi. The N = 16384 runs, and family C and noise at the larger N, were stopped
   by the resident-memory guard while building from dense (incident 3). The 48-block nonlinear stack
   in QTT form was not attempted: every block's entrywise maps would need a TT-cross pass at
   chi >= 680.

## 7. v4C: native block on fixed Alpert bases (`alpert_native.py`, `exp13_alpert_training.py`)

**Construction.**
- Each leaf carries the orthonormal discrete Legendre polynomials of degree < r: the scaling
  functions of Alpert's multiwavelets restricted to one leaf, built by twice-iterated modified
  Gram-Schmidt in float64.
- Orthonormality error: 2.2e-16 (r 4), 4.4e-16 (r 8, 16).
- Collocation rows are the discrete points nearest the r Gauss-Legendre nodes. The interpolation
  matrix is well conditioned: kappa = 1.4 / 1.8 / 2.8 for r = 4 / 8 / 16 at b = 64.
- The bases are identical for every cluster, group and layer. There are no fibers, no basis
  construction in the forward pass, and no host synchronization for bases.
- The block applies all entrywise maps on the r x r collocation skeleton and interpolates back. The
  contraction and the Metal near kernel are v4A's.

**Exactness and deviation.**
- At r = b the bases are complete and the block equals the dense block: 1.15e-7 (test).
- At r = 8 (b = 32, N = 512, 48 blocks) it deviates 34% from the dense stack. It is a different
  architecture, to be trained as such, which is why it is evaluated by training.

**Training** (40 Adam steps, lr 1e-3).
- Setup: N = 512 (family A, b = 32), C = 128, a 4-block stack evaluated through
  `native_dense_forward`, the same function made differentiable.
- Task: regress 128 other generator channels.

| r | loss at step 0, 5, 10, ..., 35 | final (40) | finite |
|---|---|---|---|
| 8 | 2.100, 1.133, 0.723, 0.553, 0.476, 0.437, 0.409, 0.386 | **0.369** | yes |
| 16 | 2.141, 1.180, 0.752, 0.572, 0.493, 0.450, 0.416, 0.387 | **0.365** | yes |

- Both ranks converge monotonically to the same loss: r 8 is not limited by its basis on this task.
- The complete-basis comparison (r = 32) under autograd needed more than the 10.5 GB budget
  (incident 2) and was not run.
- Anderson acceleration does not apply. It accelerates fixed-point iterations x = g(x); the 48-block
  forward pass is a feed-forward composition with different parameters in every block, so it has no
  fixed-point map to extrapolate.

**Speed and memory.** v4C r 8 is the fastest engine:
- 176 ms at N = 2048 (4.13x dense);
- 583 ms / 1.28 GB at 4096;
- 1,359 ms / 3.20 GB at 8192.

At 16384 the pre-launch estimate (12.5 GB) exceeded the launch threshold.

## 8. Mathematics (summary of what is new in v4)

- **Shared-chunk-basis contraction.** All channels of a contraction chunk share the group basis Q_g,
  so projections become fat GEMMs over [E, cw, b, b] x [E, b, r]. The far x far term is one
  [M r, M r] GEMM per channel. Its near-pair entries (T4) are read from the same GEMM output instead
  of being gathered. This is exact at r = p = b.
- **Skeleton once per block.** The QDEIM restriction R_z and the input LayerNorm of the far skeleton
  are computed once per block. Previously they were recomputed per channel chunk.
- **Quantization error model.** Affine int8 per group of 64 has relative error about
  2^-8 / sqrt(3) per entry. Through the near update it enters every block, giving the 1.6% floor at
  r = b over 48 blocks.
- **QTT product.** Y_l[(a, b), (i, j), (a', b')] = sum_k A_l[a, (i, k), a'] B_l[b, (j, k), b'] is
  exact. Its bond is multiplicative, which drives the chi* bound above.
- **Alpert collocation.** For Phi with orthonormal columns and E = Phi[I] invertible,
  P = E^-1 satisfies P Phi[I] = I. So skeleton evaluation followed by lifting is exact on
  span(Phi) x span(Phi), with error <= (1 + ||P||^2) times the best-approximation error (the same
  bound as Theorem 1 of RESULTS_V3).

## 9. Failure modes and limits

1. **v4A-accurate** (the T3 configuration) does not fit at N >= 4096.
   - Its fp32 r = 32 far cores alone are 2.0 GB at 4096 and 8.3 GB at 8192.
   - Factored cores (section 3) are the identified fix, not integrated.
2. **T1 is bounded by near-field work**: maps, projections, T2 and T3. That work is O(E b^2 C) and
   identical in v3 and v4.
3. **int8 near storage** adds 0.7-1.8 percentage points of drift and cannot be used at the 0.5% target.
4. **The QTT format** is not suited to these pair tensors (section 6).
5. **The Alpert native block** is a different model. Its quality is that of a trained model, not an
   approximation guarantee.
6. **No N = 16384 run.** Every estimate exceeded 8 GB, and after incident 1 nothing above that
   threshold is launched.

## 10. Deviations from the directive

- **Bridge 4 (full BCR / FMM tree contraction engine):** not built as an engine. The measured share
  of the far x far term (6%) bounds its benefit to about 7% of block time. Implemented instead:
  - the exact level-split evaluation;
  - adaptive per-block rank measurement (`bcr_htree_engine.py`).
- **16 x 16 sub-block compression:** analysis only (section 4). Rank 4 is too lossy and rank 8 saves
  nothing.
- **QTCI:** not implemented (section 6).
- **N = 16384:** not run (memory estimates).
- **Benchmark timings** were taken with one external CPU-bound process running (section 1).

## 11. Reproduce

```bash
cd results/engineering/planar-trimul   # from the repository root
.venv/bin/python -m pytest tests -q
.venv/bin/python experiments/exp10_v4_drift_and_quant.py
.venv/bin/python experiments/exp11_qtt_vs_h2.py
.venv/bin/python experiments/exp12_v4_full_benchmark.py
.venv/bin/python experiments/exp13_alpert_training.py
.venv/bin/python experiments/make_figures_v4.py
```

Results: `results/v4_drift.json`, `v4_qtt.json`, `v4_benchmark.json`, `v4_alpert_training.json`,
`v4_subblock.json`, `v4_adaptive_rank.json`. Figures: `figures/v4_speedup_and_vram.png`,
`v4_drift_to_zero.png`, `v4_qtt_entanglement.png`.

New modules:
- `planar_trimul/v4_engine.py`
- `simdgroup_metal.py`
- `near_compress.py`
- `bcr_htree_engine.py`
- `qtt_trimul.py`
- `alpert_native.py`

Tests: `tests/test_v4.py` (22).

**Test suite:** `pytest tests -q`: **105 passed** in 182 s (48 v1 + 18 v2 + 17 v3 + 22 v4), zero regressions.
