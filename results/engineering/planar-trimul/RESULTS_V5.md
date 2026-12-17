# PlanarTriMul v5: GPU-resident sparsity, fused Metal near output, single far GEMM

Pomirleanu Vlad-Andrei, 16 December 2026

Hardware: Apple M4 Pro (24 GB unified memory), MLX 0.32.5, native Metal through `mx.fast.metal_kernel`.
All runs are local, family A (dual-tree order), C = 128, b = 64, fp16 entries unless noted.
- Every run had the 5 ms / 10.5 GB watchdog active, the test sessions included (`tests/conftest.py`).
- Every benchmark point passed a pre-launch footprint estimate (nothing above 8 GB is started).
- Every benchmarked output was checked with `mx.all(mx.isfinite(.))`.

**Machine load during the timed runs** (`uptime` / `ps`, recorded in `results/v5_benchmark.json`):
- load average 2.2-2.9;
- one external CPU-bound process (a Python 3.15 interpreter of another project, about 100% of one
  core) ran throughout; it was not touched;
- no other GPU user.

All of dense, v3, v4 and v5 below come from **one benchmark run**
(`experiments/exp14_v5_benchmark.py`), with the same 1 GB allocator-cache cap for every method.

## 1. Verdict against the v5 targets

**Baseline (final RESULTS_V4.md):**
- dense N = 2048: 728 ms;
- v4A-fast: 1.20x v3 at 4096, 1.37x at 8192;
- v4 best peak: 1.28 GB at 4096, 3.20 GB at 8192 (v4C r 8; v4A-fast: 1.63 / 5.21 GB).

| target | result (same run) | verdict |
|---|---|---|
| **T1a** v5A >= 4-8x over v4 at N = 4096 (<= 150-220 ms) | v5A-fast **565 ms** vs v4-fast 902 ms: **1.60x** | **FAIL** |
| **T1b** >= 4-8x at N = 8192 (<= 500-800 ms) | 1,759 ms vs 2,697 ms: **1.53x** (2.03x vs v3) | **FAIL** |
| **T1c** 48-block stack <= 10-15 s (4096), <= 30-45 s (8192) | v5A-fast-q8: **31.7 s** at 4096 (v4 51.6 s, v3 85 s); **99 s** at 8192 (v3 302 s); compression excluded (27 s / 106 s) | **FAIL** (1.6-3.0x faster than v3/v4) |
| **T1d** >= 20-35% of the measured roofline | **20% at 4096, 22% at 8192**: 1.23 / 1.33 TFLOPS of 6.06 fp16 GEMM peak, counting useful work (695 GFLOP per block at 4096); v4: 13% | **PASS at the 20% end** (24% with an uncapped cache) |
| **T2a** N = 4096 peak active <= 650 MB; active + cache <= 900 MB | 1.71 GB active; active + cache 2.62 GB (1 GB cap), 1.71 GB with a 128 MB cap | **FAIL** |
| **T2b** N = 8192 peak active <= 1.8 GB; 48-block stack <= 2.5 GB | 4.49 GB one block (v5A-fast), 5.35 GB for the 48-block stack (q8) | **FAIL** |
| **T2c** N = 16384 under the 10.5 GB watchdog | v5A: every configuration estimated 18-83 GB, not launched; **v5B: 2.10 s / 7.29 GB active, 8.29 GB active + cache** | **FAIL for v5A; PASS for v5B only** (not dense-equivalent) |
| **T3a** exact at r = p = b | 7.6e-8 to 1.3e-7 (fp32, all three families, outgoing and incoming, 1-2 blocks); 4.3e-4 (fp16); 48 blocks < 1e-4 | **PASS** (tests) |
| **T3b** v5A matches v4's 48-block drift, no NaN/Inf | identical to v4 to the shown digits on all three families: fast 9.94 / 9.98 / 2.59% vs v4 9.95 / 9.98 / 2.59% (N = 1024, b = 64); accurate 0.458 / 0.470 / 0.285% (v4 0.457 / 0.472 / 0.285%); every 48-block stack finite after every block | **PASS** |
| **T4** v5B Level-2 ceiling (C_h 32, fixed Alpert bases, r 8, int8 near) | 53 ms at 2048 (**13.7x dense**), 137 ms at 4096 (**6.6x v4**), 391 ms at 8192, 2.1 s at 16384; 48 blocks at 4096 in 9.2 s | measured; **not a dense-equivalent model** |
| addendum: factored far cores (k in {2, 4}) so v5A-accurate fits at 4096 and 8192 | implemented (any k). Drift with 8 exact blocks then r 32 (family A): **k = 2: 8.2%, k = 4: 2.2%**, k = 8: 0.88%. Fits at 4096 (5.0 GB). **8192 does not fit** (estimate 14.7 GB): the per-chunk (M r)^2 GEMM operands dominate there, not the state | **FAIL at 8192**; k = 4 breaks the accuracy budget |
| existing tests | v1 48 + v2 18 + v3 17 + v4 22 + v5 21 = **126 passing** | **PASS** |

**Note on the fast point's drift.**
- The fast configuration (G 1, r 12, p 12) drifts **3.93%** at b = 32 (N = 512, the v3 operating-point
  study). At **b = 64**, the block size of every speed benchmark, it drifts **9.9%** (N = 1024, family A).
- This holds for v4 and v5 alike. "Matches v4" (T3b) is therefore met. The speed numbers at b = 64 are
  for a configuration that is well above the 3.93% figure quoted in earlier reports.
- The b = 64 configurations that meet 1.74% / 0.5% are r >= 24-32 (RESULTS_V4.md, section 5). Here
  that is v5A-accurate: 7-10 s per block at 4096.

## 2. Empirical roofline of this Mac (`experiments/exp13_roofline_probe.py`)

| measurement | value |
|---|---|
| MLX GEMM fp16, 4096^3 / 1024^3 | **6.06** / 4.06 TFLOPS |
| MLX GEMM bf16, 4096^3 / 1024^3 | 5.96 / 4.07 TFLOPS |
| MLX GEMM fp32, 4096^3 / 1024^3 | 5.37 / 3.75 TFLOPS |
| DRAM copy fp32 (read + write) | 217 GB/s |
| fp16 a + b (2 reads + 1 write) | 308 GB/s |

The directive assumed 12-18.4 TFLOPS fp16. The measured MLX ceiling on this machine is 6.06 TFLOPS,
so every compute floor in the directive is 2-3x too optimistic.

**Work per block** (analytic, `block_flops`; fast point, N = 4096; useful work, i.e. without v4's
redundant second far GEMM):

| term | GFLOP |
|---|---|
| near a, b maps (C -> 4C per near entry) | 148.2 |
| far x far GEMM, 2 C (M r)^3 | 116.0 |
| fiber pass, stage A+B (maps + Grams of 768 sampled fibers) | 96.6 |
| stage C near update | 74.1 |
| skeleton a, b maps | 72.1 |
| T1 near x near | 59.5 |
| fiber pass, stage C | 48.3 |
| stage C far update | 46.2 |
| near projections | 15.2 |
| T2 + T3 + far terms of the near outputs | 9.1 |
| lift + skeleton restriction | 10.2 |
| **total** | **695** (v4 executes 811: + 116 for its second far GEMM) |

**Floors.**
- The compute floor at 6.06 TFLOPS is **115 ms per block** at 4096. The directive's 150-220 ms
  target would need 53-77% of peak across the whole block.
- At 2048 the work is 262 GFLOP, a 43 ms floor.

**Utilization** (useful work / measured time, same run, 1 GB cache cap):

| | N = 2048 | 4096 | 8192 |
|---|---|---|---|
| v4-fast | 0.77 TFLOPS (13%) | 0.77 (13%) | 0.86 (14%) |
| v5A-fast | 1.22 (20%) | 1.23 (20%) | 1.33 (22%) |
| dense MLX | 4.15 (68%) | - | - |

## 3. What changed (`v5_csr.py`, `v5_metal.py`, `v5_engine.py`) and what each fix bought

### Stage breakdown, N = 4096

Profiling hooks synchronize after each stage, so the stage sums exceed the hook-free block time
(v4 904 ms, v5 641 ms in that run). Source: `figures/v5_roofline_and_breakdown.png`.

| stage group | v4 ms | v5 ms |
|---|---|---|
| near a, b maps | 143 | 118 |
| near projections | 74 | 21 |
| far x far GEMM (v5: + operand build + block extraction) | 96 | 51 |
| far correction + T2 + T3 + T4 | 177 | 66 |
| T1 (v5: fused near output, T1 + all far terms) | 60 | 30 |
| skeleton restriction + maps + lift | 82 | 89 |
| fiber passes (A and C) | 116 | 123 |
| stage C (including its fiber pass) | 201 | 202 |

### The directive's six bottlenecks, as measured

**1. `mx.eval` stalls.**
- Counted per block at N = 4096 (fast point): **135 `mx.eval` calls in v5, against 282 in v4**.
- The contraction has no per-bucket loop and no per-term eval. What remains:
  - one eval per near-store chunk in the a/b maps (36);
  - four graph cut points per channel chunk;
  - one eval per F-chunk of the skeleton restriction and of stage C;
  - the fiber passes.
- Making the cut points asynchronous (`sync_cuts=False`) gives 595 ms at 2.23 GB, against 647 ms at
  1.58 GB synchronous (cw 32). The stalls cost about 8% of the block, not the 80+ the directive
  estimated. Without the cuts, MLX keeps every intermediate of a chunk alive.
- Queuing all near-store chunks asynchronously raised the peak by 0.5 GB, so those evals stay
  synchronous.

**2. CPU index uploads.**
- All lists are uploaded once (`CSRTables`: t1 / t2 / t3 / correction lists, far and near maps).
- Kernel shape constants are cached.
- Channel column indices are cached per chunk.
- A test replaces `mx.array` with an error during a warm contraction call; it passes.
- Outside the contraction, the block still makes **357 host-to-device `mx.array` calls (v4: 933)**:
  - cluster selections in the fiber passes;
  - the skeleton-row tables (`_rows`);
  - the stage-C F-chunk loops.
- These are small arrays built once per chunk, not per bucket.
- T2, T3, the near x near projection term and the far correction are each one `mx.gather_mm` plus
  one scatter-add (13 ms per 32-channel chunk at 4096).

**3. Redundant near reads and transposes.**
- The a/b maps are computed transposed (w^T zn^T), so they come out in the [E, cw, b, b] layout the
  contraction and the Metal kernel read. This removed four hidden 72 MB copies per chunk, which cut
  the projections from 71 to 19 ms and the near kernel from 61 to 30 ms.
- Chunks of 32 channels halve the passes over z.near (4 instead of 8). 64 channels saves another
  ~15 ms at +0.6 GB peak.
- The input LayerNorm is still recomputed per chunk, because storing the normalized near state costs
  +290 MB at 4096.

**4. Second (M r)^3 GEMM.**
- Removed. The far x far term of the near outputs comes from the single GEMM:
  T4c = Z[u, v] - Q_u^T M2 - M3 Q_v - sum RA RB^T (exact; section 4).
- A bf16 far GEMM is optional (`far_gemm_dtype`). It runs 5.0 vs 6.1 ms per chunk, so the block
  difference is in the noise, and the default stays fp32.

**5. Fused Metal kernels.**
- `fused_near` computes T1 + (M2 + Q_u T4c) Q_v^T + Q_u M3 in one simdgroup_matrix pass and writes
  the channels-last fp16 output once (6 ms per 32-channel chunk).
- `build_gl` builds the GEMM operand in one gather (1.2 ms).
- `extract` reads far and near blocks out of the GEMM output (0.9 ms).
- The correction term stays an MLX `gather_mm`: at most 2 terms per far pair, 456 pairs in all.

**6. Peak memory.**
- Peak active is 1.71 GB at 4096 (v4: 1.76 GB in the same run).
- Floor: state 0.27 GB + y 0.40 GB + one chunk's live operands.
- Allocator cache cap, v5A-fast at 4096 (`results/v5_roofline.json`):

| cache cap | block ms | active peak GB | active + cache (watchdog) GB |
|---|---|---|---|
| 128 MB | 798 | 1.58 | 1.71 |
| 256 MB | 639 | 1.58 | 1.76 |
| 512 MB | 611 | 1.58 | 1.99 |
| 1 GB (benchmark setting) | 600 | 1.58 | 2.41 |
| 2 GB | 551 | 1.58 | 3.34 |
| MLX default (uncapped) | **475** | 1.58 | 7.04 |
| v4 at 1 GB / uncapped | 902 / 708 | 1.63 | 2.59 / 7.57 |

  A small cap costs speed: every Metal buffer that cannot be reused is reallocated. The directive's
  900 MB active + cache would require a cap at or below 128 MB **and** an active peak below 0.8 GB.
  Neither holds.

### Remaining bottleneck after the six fixes

1. **The algorithm's own work.** Of the 695 GFLOP, 57% sits in the entrywise maps. Those are the
   near maps, the skeleton maps, the fiber passes' maps and stage C's update maps, each a GEMM over
   C = 128 input channels. Isolated, these GEMMs run at 5.8 TFLOPS (fiber map, 590k x 128 x 512). The
   fiber passes alone are 145 GFLOP, a 24 ms floor, measured at ~120 ms with their Grams, scatters and
   host-side eigensolves.
2. **Memory-bound elementwise passes** over [E, b, b, C] arrays: LayerNorm, gating, int8 dequantize,
   the int8 re-quantization in stage C. At 4096, each pass over the near state moves 0.3-0.6 GB, about
   2-3 ms each at 217 GB/s. Several dozen such passes per block add up to the remaining ~200 ms.
3. **Allocator churn.** 20-40% of the block at the cache caps that the memory targets require.
4. **Stage C** is unchanged from v4 (202 ms with its fiber pass).

## 4. Mathematics of the single-GEMM contraction

**Notation.**
- Near output e = (u, v); N(u) = {k : (u, k) near}.
- PA = A_n Q_k, LA = Q_u^T A_n, RA = Q_u^T A_n Q_k (and likewise for B).
- PAc is the [M r, M r] matrix with blocks S_a[u, k] on far pairs and RA[u, k] on near pairs.

Expanding the k-sum of Z = PAc PBc^T at a near pair, case by case:

    Z[u, v] = sum_{k far-far} S_a S_b^T           (= T4c, the far x far term the near output needs)
            + sum_{k in N(u), (v,k) far} Q_u^T PA S_b^T          = Q_u^T M2
            + sum_{k in N(v), (u,k) far} S_a (Q_v^T B_n Q_k)^T   = M3 Q_v
            + sum_{k in N(u) & N(v)} RA RB^T                     = C1

So T4c = Z[u, v] - Q_u^T M2 - M3 Q_v - C1, and the near output is

    Y[e] = T1 + M2 Q_v^T + Q_u M3 + Q_u T4c Q_v^T = T1 + (M2 + Q_u T4c) Q_v^T + Q_u M3.

This is exact for any r, and equal to the dense block at r = p = b (the tests check it to 1.3e-7).

**Floating point.**
- M2 + Q_u T4c carries the y-core scale, |y core| ~ 3e5 at N = 4096. In fp16 it overflowed in the
  first version of the fused kernel (non-finite y at the third chained block, found by the chain
  test). The kernel now takes these operands in fp32 and only A_n, B_n in fp16.
- The subtraction for T4c is fp32. At r = b it reproduces the dense block to 1e-7.

**Factored far cores.**
- Each core X in R^{r x r} is stored as U V^T, with U = orth(X (X^T X) X Omega) after two subspace
  iterations and V = X^T U.
- The iteration runs on the unit-norm X / ||X||_F. The first version normalized the raw columns:
  for near-zero cores of padded clusters, v^2 underflowed in fp32 and the 1e-30 floor inflated U to
  1e11. Every factored-core result produced before that fix was discarded and re-run, and
  `test_factor_cores_tiny_and_zero_blocks` now covers the case.
- The error is within 1.1-2.3x of the SVD optimum on real states (k = 2: 0.16% vs 0.15%).
- Storage per core is 2 r k instead of r^2, i.e. 0.5x at r = 32, k = 8 and 0.25x at k = 4.

## 5. Drift (48 blocks, N = 1024, b = 64, all three families; `results/v4_drift.json`)

| configuration | A | B | C |
|---|---|---|---|
| v4 fast (G 1, r 12, p 12) | 9.95% | 9.98% | 2.59% |
| **v5A fast** | **9.94%** | **9.98%** | **2.59%** |
| v5A fast, int8 near + bf16 cores (q8) | 10.29% | 10.37% | 3.62% |
| v4 accurate (8 exact blocks, then r 32, p 48, G 8; RESULTS_V4) | 0.457% | 0.472% | 0.285% |
| **v5A accurate** (same schedule) | **0.458%** | **0.470%** | **0.285%** |
| v5A accurate, factored state cores k = 8 (y full) | 0.880% | 0.855% | 0.331% |
| **v5A accurate, factored k = 8 (state and y)** | **0.882%** | **0.857%** | **0.334%** |
| v5A accurate, factored state cores k = 4 (y full) | 2.215% | 2.254% | 0.563% |
| v5A accurate, factored k = 4 (state and y) | 2.216% | 2.253% | 0.563% |
| v5A accurate, factored k = 2 (state and y) | 8.158% | 8.129% | 1.873% |

- Every run was finite throughout.
- Factoring y as well as the state costs nothing extra (0.882 vs 0.880%).
- The factorization's drift comes from truncating the resident state every block: the cores carry
  rank 1-2 on average but up to 7-9 in the outer clusters (RESULTS_V4.md, section 3). A fixed k
  truncates exactly those blocks.
- An adaptive per-block k (by tolerance) is the natural next step. It was not built.

## 6. Benchmark (`results/v5_benchmark.json`, `figures/v5_speedup_and_vram.png`)

**One block: ms / peak active GB** (same run; 1 GB cache cap for all methods):

| N | dense fp16 | v3-fast | v4-fast | **v5A-fast** | v5A-fast-q8 | v5A-accurate (k 8) | v5A-accurate (full) | v5B C_h 32 |
|---|---|---|---|---|---|---|---|---|
| 512 | 27.0 / 0.75 | 67.0 / 0.19 | 66.7 / 0.31 | 31.9 / 0.30 | 34.5 / 0.31 | 198 / 0.44 | 148 / 0.46 | 11.6 / 0.24 |
| 1024 | 136 / 1.82 | 132 / 0.34 | 134 / 0.40 | **78.0 / 0.41** | 84.7 / 0.40 | 535 / 0.63 | 400 / 0.77 | 22.2 / 0.35 |
| 2048 | 728 / 6.32 | 365 / 0.74 | 341 / 0.81 | **215 / 0.74** | 230 / 0.81 | 2,533 / 1.53 | 1,960 / 1.94 | 53.3 / 0.79 |
| 4096 | cannot run | 1,099 / 2.17 | 903 / 1.76 | **565 / 1.71** | 602 / 1.77 | 9,637 / 5.03 | 7,253 / 7.81 | 137 / 1.69 |
| 8192 | cannot run | 3,568 / 6.85 | 2,697 / 5.21 | **1,759 / 4.49** | 1,813 / 4.24 | est. 14.7 GB: not run | est. 22.5 GB: not run | 391 / 3.38 |
| 16384 | cannot run | est. 18.4 GB | est. 14.6 GB | est. 20.1 GB | est. 18.5 GB | est. 51 GB | est. 83 GB | **2,100 / 7.29** |

**Speed-ups of v5A-fast:**
- over v4-fast: 2.09x (512), 1.72x (1024), 1.59x (2048), 1.60x (4096), 1.53x (8192);
- over dense: 1.75x at 1024, 3.39x at 2048.

**48-block stacks** (distinct parameters per block, finiteness checked after every block; compression
not included):

| method | N | 48 blocks | per block | compression | peak active |
|---|---|---|---|---|---|
| v5A-fast-q8 | 2048 | 12.4 s | 0.26 s | 6.9 s | 0.83 GB |
| v5A-fast-q8 | 4096 | **31.7 s** | 0.66 s | 27.1 s | 1.78 GB |
| v4-fast | 4096 | 51.6 s | 1.08 s | 27.3 s | 1.78 GB |
| v5A-fast-q8 | 8192 | **99.0 s** | 2.06 s | 106.5 s | 5.35 GB |
| v5B C_h 32 | 4096 | 9.2 s | 0.19 s | 13.4 s | 1.70 GB |
| v5B C_h 32 | 8192 | **25.4 s** | 0.53 s | 53.0 s | 3.39 GB |
| v3-fast (RESULTS_V3, earlier session) | 4096 / 8192 | 85 s / 302 s | | | 2.71 / 8.47 GB |

## v1 -> v2 -> v3 -> v4 -> v5A -> v5B (C = 128, family A, one block)

| N = 2048, fp16 | latency | x dense | x v4 | peak active GB | 48-block drift (max of families) |
|---|---|---|---|---|---|
| dense MLX | 728 ms | 1.00 | | 6.32 | 0 |
| v1 flat H^2, dense state, r 8 | needs > 10.5 GB at 2048; 387 ms at 1024 (RESULTS_V3) | - | | 3.29 at 1024 | 1.9% (r 8) |
| v2 persistent, r 8, fp32 cores | 1,904 ms (RESULTS_V3) | 0.38 | | 2.03 | 5.5% |
| v3-fast (G 1, r 12, p 12) | 365 ms | 1.99 | | 0.74 | 3.93% (b 32); 9.95% (b 64) |
| v4-fast | 341 ms | 2.14 | 1.00 | 0.81 | 4.36% (b 32, A); 9.95% (b 64) |
| **v5A-fast** | **215 ms** | **3.39** | **1.59** | **0.74** | **9.94% (b 64)**, = v4 |
| v5A-accurate (r 32, p 48, G 8, k 8) | 2,533 ms | 0.29 | 0.13 | 1.53 | **0.88%** |
| v5A-accurate, full cores | 1,960 ms | 0.37 | 0.17 | 1.94 | **0.47%** (8 exact blocks first) |
| v4B QTT (RESULTS_V4) | not a block: chi 252 at 2048, MPO bond 63,504 | - | | - | - |
| v4C Alpert r 8, C_h 128 (RESULTS_V4, earlier run) | 176 ms | 4.13 | | 0.55 | own model |
| **v5B** (Alpert r 8, C_h 32, int8 near) | **53 ms** | **13.7** | **6.4** | 0.79 | own model (not dense-equivalent) |

| N = 4096 / 8192, fp16 | 4096 ms | 4096 GB | 4096 48-block s | 8192 ms | 8192 GB | 8192 48-block s |
|---|---|---|---|---|---|---|
| v2 r 8 (RESULTS_V3) | 7,185 | 5.57 | - | - | - | - |
| v3-fast | 1,099 | 2.17 | 85 (RESULTS_V3) | 3,568 | 6.85 | 302 (RESULTS_V3) |
| v4-fast | 903 | 1.76 | 51.6 | 2,697 | 5.21 | - |
| **v5A-fast** | **565** | **1.71** | **31.7 (q8)** | **1,759** | **4.49** | **99.0 (q8)** |
| v5A-accurate (k 8) | 9,637 | 5.03 | - | not run (est. 14.7 GB) | | |
| **v5B** | **137** | 1.69 | **9.2** | **391** | 3.38 | **25.4** |

## 7. v5B: the Level-2 ceiling (`AlpertV5` in `v5_engine.py`)

**Construction.**
- v4C's fixed Legendre (Alpert) bases: no fiber pass, no basis construction, no host eigensolves.
- The v5 contraction and Metal kernels.
- C_h = 32 hidden channels, r = p = 8, int8 near store, bf16 cores.

**Status.** v5B is a different model from the dense block and is labeled as such everywhere. At
r = b it equals the dense block (test).

**Measurements:**
- 13.7x dense at 2048;
- 6.6x v4 at 4096;
- the only configuration that runs N = 16384 (2.1 s per block, 7.29 GB active, 8.29 GB active + cache
  under the 10.5 GB watchdog).

**Why it is fast.** The near maps (C -> 4 C_h) and the far GEMM (2 C_h (M r)^3) shrink 4x with C_h.
The fiber passes vanish. Those are exactly the terms that bound v5A.

## 8. Incidents and failure modes

- **No run exceeded the 10.5 GB watchdog. No run approached 12 GB.** The highest watchdog reading in
  any v5 run was 8.81 GB, for v5A-accurate (full cores) at 4096.
- **fp16 overflow in the first fused kernel.** The y-core-scale operands were fp16, giving non-finite
  near outputs from the third chained block at N = 4096. Found by the chained-block finiteness check,
  and fixed by giving those operands fp32 (section 4).
- **Factored-core underflow bug** (section 4). The first factored-core drift numbers (k = 8: 0.77%
  at 8 blocks, k = 4: 1.9%, k = 2: 5.8%) came from the faulty normalization. They were discarded,
  and the sweep was re-run after the fix, k = 2 included (8.2%, section 5).
- **The roofline probe's breakdown workers** (fast configurations, N <= 4096, estimated <= 3.6 GB) ran
  before `exp13` called the footprint estimator. The estimator is now called there too (8 GB rule).
- **v5A-accurate at N >= 8192** does not fit the launch budget. Even with factored cores, each
  8-channel chunk holds two [F, cw, r, r] fp32 core blocks (2.1 GB at 8192) and three
  [cw, M r, M r] GEMM operands (1.6 GB).
- **The fast point's b = 64 drift of 9.9%** is a property of the operating point, not of v5 (section 1).

## 9. Tests

`pytest tests -q`: **126 passed** in 176 s (48 v1 + 18 v2 + 17 v3 + 22 v4 + 21 v5), zero regressions.

`tests/test_v5.py` (21 tests) checks:
- fused near kernel parity for r in {12, 16, b} at b in {32, 64}, fp32 / fp16;
- operand build and extraction (exact);
- v5 contraction = v4 contraction (< 5e-5), with no host upload in a warm call;
- exactness at r = p = b for all families and both directions, fp32 / fp16, 48 blocks;
- the streaming-skeleton path;
- drift equal to v4;
- factored cores: near-optimal error, tiny and zero blocks, exact at k = r;
- v5B equals dense at r = b.

## 10. Reproduce

```bash
cd results/engineering/planar-trimul   # from the repository root
.venv/bin/python -m pytest tests -q
.venv/bin/python experiments/exp13_roofline_probe.py
.venv/bin/python experiments/exp14_v5_benchmark.py
.venv/bin/python experiments/exp10_v4_drift_and_quant.py v5_b64_early8_r32,v5_b64_early8_r32_k8,v5_b64_early8_r32_k8z,v5_b64_early8_r32_k4z,v5_b64_r12_fast,v5_b64_r12_fast_q8,v4_b64_r12_fast
.venv/bin/python experiments/make_figures_v5.py
```

New modules: `planar_trimul/v5_csr.py`, `v5_metal.py`, `v5_engine.py` (V5Engine, FactoredCore,
`factor_cores`, AlpertV5).

Results: `results/v5_roofline.json`, `v5_benchmark.json`, `v4_drift.json` (v5 rows).

Figures: `figures/v5_roofline_and_breakdown.png`, `v5_speedup_and_vram.png`.
