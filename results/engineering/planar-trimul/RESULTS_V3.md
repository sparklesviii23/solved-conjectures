# PlanarTriMul v3: QDEIM skeleton maps, cross-fiber bases, channel-grouped H^2 with strict lifetime

Pomirleanu Vlad-Andrei, 16 December 2026

Hardware: Apple M4 Pro (24 GB unified memory), MLX 0.32.5. All runs are local, fp16 entries unless
noted, C = 128, b = 64, family A (dual-tree order) for speed and memory, all three families for drift.

## 1. Verdict against the v3 targets

| target | result | verdict |
|---|---|---|
| **T1a** beat dense MLX fp16 at N <= 2048 (goal 2-5x at N = 2048) | v3-fast **2.24x** (390 vs 873 ms); v3-accurate 1.06x (822 ms); both slower than dense for N <= 1024 (v3-fast 0.99x at 1024) | **PASS for v3-fast at N = 2048 only**; v3-accurate is at parity |
| **T1b** 5-15x faster than v2 at N = 4096 | v3-fast **6.1x** (1,172 vs 7,185 ms, both fp16 r = 8 / 12); v3-accurate 2.9x | **PASS (v3-fast)** |
| **T2a** N = 4096 fp16 peak <= 1.2 GB | v3-fast 2.16 GB, v3-accurate 3.19 GB; the G = 8, r = 8, p = 16 configuration reaches 1.42 GB but drifts 9.9% | **FAIL** (1.8x above target; 2.6x below v2's 5.57 GB, 7.4x below the dense lower bound of 16 GB) |
| **T2b** run N = 8192 fp16 under 10.5 GB (goal 3-4 GB) | v3-fast **6.84 GB** one block, 8.47 GB for the 48-block stack (incl. compression); G = 8, r = 8 at 3.92 GB | **PASS** for the ceiling, **FAIL** for the 3-4 GB goal at a <= 5%-drift point |
| **T3a** exact at r = p = b (fp32 < 1e-4, fp16 < 5e-3), all families, both directions, 1 and 48 blocks | 1.2e-7 (fp32, all families, 1-2 blocks); 48 blocks < 1e-4; fp16 < 5e-3 | **PASS** (tests) |
| **T3b** 48-block drift <= 1.5-2.0% at the accurate point | v3-accurate (G 8, r 16, p 24): A 1.74%, B 1.64%, C 0.84% | **PASS (<= 2.0%)**, not <= 1.5% |
| **T3c** fast point <= 5% | v3-fast (G 1, r 12, p 12): A 3.93%, B 3.78%, C 1.53% | **PASS** |
| 66 existing tests | 48 v1 + 18 v2 + 17 v3 = **83 passing** | **PASS** |

**Operating points** (chosen by `exp9.operating_points` from the ablation):
- **v3-accurate** is the lowest-latency configuration with drift <= 2% on every family.
- **v3-fast** is the lowest-latency configuration with drift <= 5% on every family.
- r = 8 never qualifies: it drifts 8-13% on the outerplanar families.

**Incidents** (both within this v3 work, both before the hard guard existed or at its trigger):
1. An early N = 8192, b = 128 probe peaked at **13.12 GB**, breaching the 12 GB hard ceiling. My
   footprint estimate (5.7 GB) missed the unchunked near-block entrywise maps, which are 4x the
   near state. Fixes:
   - the near maps are now chunked;
   - every later run used `experiments/memguard.py`, a 5 ms watchdog on MLX active + cache memory
     that terminates the process above 10.5 GB (the advisory `mx.set_memory_limit` does not stop
     allocations; verified).
2. The guard terminated one run (v3-fast with G = 1, N = 8192) at **10.79 GB**: above the 10.5 GB
   target, below 12 GB. The cause was G = 1 contracting all 128 channels at once. Fix: the contraction
   lifetime unit was decoupled from the basis groups (at most 16 channels per pass), which brought
   G = 1, N = 4096 from 9.77 to 2.16 GB.

The highest value the guard recorded in any completed run was 10.45 GB (ablation latency of the
exact r = b = 64 hybrid configuration).

**Correction to RESULTS_V2.** The v2 fp16 latency and memory numbers at N >= 1024 were measured on
runs whose far cores overflowed fp16 (non-finite; re-checked). See section 2. v2 is re-measured here
with fp32 cores.

## v1 -> v2 -> v3 -> native, one block (C = 128, family A)

| N = 2048 fp16 | latency | x dense fp16 | peak GB | x dense | 48-block drift (N = 512, max of 3 families) |
|---|---|---|---|---|---|
| dense MLX | 873 ms | 1.00 | 6.31 | 1.00 | 0 |
| v1 flat H^2 contraction, dense state, r = 8 | not run at 2048 (needs > 10.5 GB); 387 ms at N = 1024 (0.44x dense) | - | 3.29 at N = 1024 (1.8x dense) | - | 1.9% (r = 8), 0.70% (r = 16), family A only |
| v2 persistent, r = 8 (fp32 cores) | 1,904 ms | 0.46 | 2.03 | 0.32 | 5.5% (r = 8); 1.35% at r = 16 |
| **v3-accurate** (G 8, r 16, p 24) | 822 ms | **1.06** | 0.97 | **0.15** | **1.74%** |
| **v3-fast** (G 1, r 12, p 12) | 390 ms | **2.24** | 0.75 | **0.12** | **3.93%** |
| native skeleton, r = 8 | 210 ms | 4.15 | 0.68 | 0.11 | 103% (family A; a different model) |

| N = 4096 fp16 | latency | x v2 | peak GB | x v2 | dense |
|---|---|---|---|---|---|
| v2 persistent, r = 8 | 7,185 ms | 1.0 | 5.57 | 1.00 | cannot run (>= 16 GB) |
| v3-accurate | 2,470 ms | 2.9 | 3.19 | 0.57 | |
| v3-fast | 1,172 ms | **6.1** | 2.16 | **0.39** | |
| native skeleton, r = 8 | 589 ms | 12.2 | 1.78 | 0.32 | |

**Crossover lengths vs dense fp16 (one block):**
- v3-fast: speed N* ≈ 1024 (0.99x at 1024, 2.24x at 2048); memory N* < 256 (0.36x at 256).
- v3-accurate: speed N* ≈ 2048 (1.06x); memory N* < 256.
- At N >= 4096 dense fp16 does not fit in the 10.5 GB budget at all.

48-block stacks (fp16, end to end including compression):
- N = 2048: v3-fast 25.9 s, v3-accurate 42.0 s, dense 44.0 s (RESULTS_V2).
- N = 4096: v3-fast 85.0 s at 2.71 GB peak.
- N = 8192: v3-fast 302 s at 8.47 GB peak (compression 108 s of that).

## 2. Mathematics

Notation (one channel c of group g = c / C_g):
- A far pair (u, v) holds X_uv = Q_u S_uv Q_v^T, with Q_u = Q_{g,u} in R^{b x r} orthonormal and zero
  on padding rows.
- I_u (|I_u| = p) is a pivot set, E_u = Q_u[I_u, :] in R^{p x r}, and P_u = E_u^+ = (E_u^T E_u)^{-1} E_u^T.
- Φ is any entrywise map R^C -> R^C applied at every position (i, j): the LayerNorm-projection-gate maps
  of stages A and C, applied with all C channels aligned at the same (i, j).

**Theorem 1 (skeleton lifting).** Let Y = Φ(X) on the far block (u, v), and let the output bases
W_u, W_v (orthonormal) have pivots I_u, I_v with operators E_u = W_u[I_u], P_u = E_u^+. Define the
lifted core S~ = P_u Y[I_u, I_v] P_v^T. Then:

(a) If Y = W_u S W_v^T exactly, then S~ = S.

(b) In general, with R = Y - W_u W_u^T Y W_v W_v^T (the residual of the best approximation in these
bases),

  ||Y - W_u S~ W_v^T||_F <= (1 + ||P_u||_2 ||P_v||_2) ||R||_F,   ||P_u||_2 = 1 / sigma_min(E_u).

(c) If p = r = b and W = I on the real rows, then S~ = Y[real, real]: the map is exact.

*Proof.* Write Y = W_u S* W_v^T + R with S* = W_u^T Y W_v. Then Y[I_u, I_v] = E_u S* E_v^T + R[I_u, I_v],
and since P E = I_r, S~ = S* + P_u R[I_u, I_v] P_v^T.
- (a) is the case R = 0.
- (b): ||Y - W_u S~ W_v^T||_F <= ||R||_F + ||W_u P_u R[I, I] P_v^T W_v^T||_F <= ||R||_F + ||P_u|| ||P_v|| ||R||_F,
  because W has orthonormal columns and ||R[I, I]||_F <= ||R||_F.
- (c): I_u is every real row, E_u is a permutation of the identity, and P_u = E_u^T. ∎

QDEIM pivots (column-pivoted QR of the weighted concatenation [w_g W_{g,u}]^T over all groups) keep
||P|| small: the Drmac-Gugercin bound is O(sqrt(b r)). Over all 78 ablation runs the median κ(E) was
1.0-2.9. The conditioning guard (κ_max = 10) fired in 19 of 78 runs, almost only at p = r with G >= 4:
one shared pivot set must condition G different bases, and the guard appended 20-50% extra pivots
(p_eff = 9-19 for r = 8-16) to keep every κ <= 10. With p >= 1.5 r it added at most 2 pivots per run.
So shared pivots across groups need an oversampling of about p = 1.5 r. The input
X is evaluated at (I_u, I_v) *exactly* from its own representation, X[I_u, I_v] = Q_u[I_u] S Q_v[I_v]^T,
so the pivots may come from the output bases.

**Correction to the directive.** The directive lifts with the same basis it restricts with, P = (Q_z[I])^+.
That reproduces vectors in span(Q_z), but Φ(Z) is not in span(Q_z). By Theorem 1 the lifting basis must
be the *output* basis: Q_ab for stage A, the new Q_z' for stage C. These come from the cross fibers below.

**Proposition 2 (cross-fiber bases).** Sample, for each cluster u, s far partners v. Evaluate Y = Φ(X)
exactly on the full-height fibers Y[u-rows, J_v] and on the transposed fibers Y[J_u, v-columns], with
J the current z pivots. Accumulate per group the Gram K_u = Σ fibers fibers^T (b x b), and take W_u as
its top-r eigenvectors, computed by randomized Rayleigh-Ritz: k = r + 8 Gaussian samples on the GPU,
then a float64 QR and a k x k eigensolve on the CPU. W_u is orthonormal; the measured
|W^T W - I| is <= 1e-7 in fp32.

The cost is O(M s b p C^2) entrywise evaluations, i.e. linear in N (v2 needed 2 N^2). The quality
depends on the sampled partners covering the dominant directions: at s = 3 the 48-block drift was 2.4%,
at s = 6 1.7%, and with all partners 1.6% (family A, r = 16, p = 24). With p = b (no interpolation error
at all) the drift was still 2.2% at s = 3. So the basis, not the interpolation, is the error budget.

This is a one-step basis update in the spirit of the BUG integrator (augment, then truncate). Unlike a
Galerkin BUG step it does not integrate a tangent-space ODE: each block is a fresh nonlinear map, so
the new basis is fitted to the sampled output itself.

**Theorem 3 (cost of one v3 block).** Per block (fp16 entries, C = 128):
- far skeleton: F p^2 entry evaluations, each 6 C^2 multiply-adds;
- fibers: 4 M s b p evaluations;
- near blocks: exact, E b^2 evaluations;
- restriction and lifting: O(F C r p (r + p));
- compressed contraction (v2): O(C (M r)^3 + E C b^2 r + C sum_k d_k^2 b^3).

Relative to the dense projections (N^2 = M^2 b^2 evaluations), the entrywise work is

  (p/b)^2 (F / M^2) + 4 s p / (M b) + E / M^2.

At N = 2048 (M = 32, b = 64, s = 6, E = 132) this is 0.054 + 0.19 + 0.13 = 0.37 for p = 16, and
0.12 + 0.28 + 0.13 = 0.53 for p = 24. The dense block also pays 2 C N^3 for its contraction. The fiber
term 4 s p / (M b) falls as 1/M, so the advantage grows with N.

**Theorem 4 (memory).**
- Resident state: E b^2 C (near, fp16) + F C r^2 (cores, fp32) + G M b r (bases).
- Block peak: about 2-3 resident states (z, y, and z' at the end of stage C), plus one channel chunk's
  a, b and contraction scratch (16 channels), plus the 64 MB chunk budgets.

The near blocks dominate (E ≈ 4.2 M near pairs for the dual tree). So the footprint is
O(N b C + N^2 C r^2 / b^2): linear in N for the near part, quadratic but with factor (r/b)^2 for the
flat far part.

**fp16 overflow (affects v2's published fp16 numbers).** A core S = Q_u^T X Q_v carries the block's
Frobenius norm, up to b · max|X|. For y = a b^T on the heat-kernel benchmark inputs, max|y| ≈ 1.4e3 at
N = 1024, so |S_y| ≈ 9e4, above fp16's 65504. The v2 fp16 runs of RESULTS_V2 on these inputs produced
non-finite far cores at N = 1024 and 2048 (re-checked here). Their latency and memory still describe the
work done, but their outputs were invalid. The v2 fp16 drift test (N = 512, normalized inputs) was
finite and stands. v3, and v2 as re-run here, keep the cores in fp32 (they are small) and the entries in
fp16.

## 3. Phase 0: where v2's 6.2 GB went

At N = 4096 (fp16, r = 8) the raw v2 state is 0.34 GB: near 0.27 GB, far core 0.062 GB, bases 0.008 GB.
The block peaked at 6.46 GB:
- live a, b states: 1.20 GB;
- live y: 0.60 GB;
- contraction scratch: **4.30 GB**. All 128 channels were contracted at once. MLX's lazy graph kept
  the T1-T4 terms alive together, and three `mx.einsum` calls over two joint contraction indices
  materialized [n, d, C, b, r, q] broadcast tensors.

The MLX allocator cache held a further 3.7-9.9 GB of freed buffers that the peak counter does not
show. The fixes (all in v3, two back-ported to the v2 contraction):
- the contraction runs in 16-channel chunks;
- `mx.eval` boundaries after every term;
- the three einsums are written as single batched GEMMs (`_pair_contract`);
- the correction-term gathers are tiled;
- a and b are fused per chunk and never held for all channels;
- the far cores are a compact [F, C, r, r] list;
- the cache is capped at 1 GB.

Same settings, v3: 0.59 GB (N = 2048) and 1.42 GB (N = 4096) block peak.

## 4. Ablation: drift Pareto frontier (`figures/v3_pareto_drift_vs_speed.png`)

78 runs (N = 512, C = 128, 48 blocks; latency measured separately at N = 2048). Main findings:

1. **Rank is the dominant knob.** Over all G and p on family A, drift is 8.0-13.3% at r = 8,
   2.8-8.2% at r = 12 and 1.4-3.1% at r = 16. Delaunay is 2-4x easier at every rank.
2. **Oversampling p helps moderately** (r = 16, G = 8: p = 16 / 24 / 32 gives 2.19 / 1.74 / 1.55%).
   It matters most where the conditioning guard had to fire: at p = r with G >= 4, e.g. G = 4, r = 12,
   p = 12 at 8.18% vs 3.98% at p = 24. Even p = b with s = 3 fiber partners left 2.2%. The fiber bases
   are the main error budget, not the QDEIM interpolation (Theorem 1 with small κ).
3. **The effect of the number of channel groups is not monotone.**
   - At r = 16, p = 24, more groups help: 2.51 / 2.09 / 1.74 / 1.57% for G = 1 / 4 / 8 / 16, at
     491-919 ms.
   - At r = 12 a single shared basis (G = 1) beats G = 4 and G = 8 (3.93% vs 4.2-8.2%). One basis per
     cluster fitted to all 128 channels' fibers sees more samples, while a group of 16-32 channels can
     be fitted to too few fibers at a small rank.
4. **Refresh modes** (G = 8):
   - Static bases are worst: 12.0% (r = 8), 2.40% (r = 16) on family A.
   - Refreshing every second block costs +0.2-0.5 points of drift.
   - Hybrid-exact-4 (the first 4 blocks exact, at r = b) gives the lowest drift (1.10% at r = 16,
     4.55% at r = 8), because most drift accrues in the first blocks. Its time is dominated by the 4
     exact blocks (1.3 s per block on average).
5. **Measurement caveat.** The grid latencies for G != 8 were measured before the contraction unit
   was decoupled from G, with chunks of 128 / C_g channels. After the change, G = 1 went from 396 to
   389-390 ms; the G = 4 / 16 numbers are within about 10% of what the current code gives.

## 5. Where the time goes (`figures/v3_stage_breakdown.png`)

| N = 2048 / 4096, ms per block | v2 (r = 8) | v3-fast (G 1, r 12, p 12) |
|---|---|---|
| stage A (v2: two sketch passes; v3: fiber bases) | 935 / 3,622 | 29 / 58 (fiber bases) |
| contraction (v3: fused with A, 8 chunks of 16 channels) | 151 / 390 | 283 / 997 (A+B fused, incl. near maps 29 / 86 and Metal near kernel ~34 / 71 per chunk) |
| stage C | 711 / 2,783 | 64 / 169 |
| total | 1,904 / 7,185 | 390 / 1,172 |

The nonlinearity wall (W1) is gone: the entrywise far-field work dropped from about 1.6 s to under
0.1 s at N = 2048. The new bottleneck is the compressed contraction, inherited from v2: its T2 / T3
gathers and per-channel r x r products run as small batched GEMMs, eight times, once per 16-channel
chunk. Skeleton restriction is only 1.4-2% of the block, so a fused skeleton Metal kernel would not
pay; none was written (`v3_metal.py` documents the measurement).

## 6. Hierarchical far-core storage (Bridge 3B, `grouped_htree.py`)

| N | flat cores | H^2-tree | stored blocks (flat -> tree) | reconstruction error | build |
|---|---|---|---|---|---|
| 2048 | 27.9 MB | 6.6 MB | 892 -> 208 | 7.6e-4 | 0.6 s |
| 4096 | 119.4 MB | 15.0 MB | 3,820 -> 472 | 2.6e-3 | 2.9 s |
| 8192 | 495.4 MB | 30.5 MB (16x) | 15,854 -> 962 | 2.4e-3 | 12.9 s |

The tree reduces far storage to O(M) blocks, as designed. It does not solve the memory problem,
though. At N = 8192 the near blocks (530 MB per tensor, about 4.2 M blocks of b^2 C) dominate, and the
block's transient y and z' states are near-dominated too. The tree is a lossy storage format (one
truncation per level); the block runs on flat cores. A contraction in nested H^2 arithmetic was not
implemented.

## 7. Native skeleton block (Level 2, `native_skeleton.py`)

The gated update applied directly to core entries in fixed bases: no fibers, no skeleton, no lifting.
- Latency: 210 ms at N = 2048 (4.15x dense fp16), 589 ms at 4096, 1.6 s at 8192 with 4.97 GB.
- That is the ceiling for a model trained natively in compressed space.
- Its output differs from the dense block by 103-109% (r = 8 / 16, 48 blocks, family A). As expected,
  it is a different function and only makes sense for a model trained that way.
- The gap between native (210 ms) and v3-fast (390 ms) is the price of exact equivalence:
  fibers, skeleton and lifting.

## 8. Failure modes and limits

1. **Low ranks fail on outerplanar graphs.** r = 8 drifts 8-13% on families A and B whatever G, p or
   refresh mode (4.5% only with 4 exact leading blocks). The fiber bases cannot capture the a, b and
   update fields in 8 directions per cluster.
2. **The 1.2 GB goal at N = 4096 is missed** at every point with <= 5% drift (best 2.16 GB). Near blocks
   (0.27 GB per tensor) and three live states (z, y, z' at the end of stage C) set a floor of about
   1.1 GB before any scratch.
3. **N = 8192 at 6.8-8.5 GB** is below the ceiling but above the 3-4 GB goal. v3-accurate (r = 16) at
   8192 was skipped by the pre-check (estimated 10.8 GB).
4. **Sampling noise in the bases.** Partners are sampled per block (top energy plus one random). Too
   few partners (s = 3) raised drift by about 40%.
5. **Shared pivots need oversampling.** At p = r with G >= 4 the conditioning guard had to add 20-50%
   pivots.
6. **v3 is slower than dense below N ≈ 1024-2048.** Fiber, basis and per-chunk overheads do not
   amortize: 0.21x at N = 256, 0.53x at 512, 0.99x at 1024 for v3-fast.
7. **Inference only.** No autograd through the MLX path.
8. **Synthetic inputs** (heat, Yukawa, attention-like channels; random stack weights).

## 9. Deviations from the directive

- Lifting uses the *output* bases (Theorem 1), not the restriction basis; the pivots come from the
  output bases.
- The basis update is a sampled one-pass "augment and truncate" step. It is not a Galerkin BUG
  integrator for an ODE (the block map is not a time step of a known vector field).
- Fibers are sampled at the current z pivots; partners are top-energy plus one random per cluster.
- The far cores are fp32, against the directive's fp16. fp16 cores overflow (section 2), and the cores
  are small.
- The contraction lifetime unit (16 channels) is independent of the basis groups G.
- No new fused Metal kernel: the measured skeleton share is 1.4-2%, and the v2 near kernel is reused.
- The H^2 tree is a storage format; the contraction runs on flat cores.
- N = 16384 was not attempted: the near blocks alone (about 2.7 GB per tensor at b = 64) with three
  live states exceed the budget.

## 10. Reproduce

```bash
cd results/engineering/planar-trimul   # from the repository root
.venv/bin/python -m pytest tests/ -q                               # 83 tests
.venv/bin/python experiments/exp7_v2_memory_audit.py               # Phase 0 (v2)
.venv/bin/python experiments/exp7_v2_memory_audit.py v3            # same audit for v3
.venv/bin/python experiments/exp8_v3_ablation.py                   # 78-run Pareto (about 45 min)
.venv/bin/python experiments/exp9_v3_benchmark.py                  # speed / memory / 48-block / breakdown
.venv/bin/python experiments/exp10_htree_native.py                 # tree storage, native deviation
.venv/bin/python experiments/make_figures_v3.py && .venv/bin/python experiments/make_tables_v3.py
```

Every benchmark process installs `experiments/memguard.py`, which terminates it above 10.5 GB of MLX
active + cache memory.

## Appendix: full tables

### Phase 0: v2 block memory audit (fp16, r = 8, C = 128, b = 64)

| N | block peak | resident near | resident far core | bases | live a, b | live y | contraction scratch | allocator cache after block |
|---|---|---|---|---|---|---|---|---|
| 2048 | 3.30 | 0.129 | 0.016 | 0.004 | 0.55 | 0.27 | 2.33 | 1.83 |
| 4096 | 6.46 | 0.270 | 0.062 | 0.008 | 1.20 | 0.60 | 4.30 | 3.65 |

Per-step trace (GB): N=2048: resident state peak 0.00 / cache 0.00, stage A (a, b states) peak 1.66 / cache 2.01, stage B (contract) peak 3.30 / cache 4.97, after del a, b peak 0.00 / cache 5.51, after clear_cache peak 0.00 / cache 0.00, stage C peak 1.54 / cache 1.83; N=4096: resident state peak 0.00 / cache 0.00, stage A (a, b states) peak 3.68 / cache 4.00, stage B (contract) peak 6.46 / cache 8.68, after del a, b peak 0.00 / cache 9.88, after clear_cache peak 0.00 / cache 0.00, stage C peak 3.35 / cache 3.65

| v3 (same settings, p = 16, G = 8) | block peak | resident state | live y | allocator cache |
|---|---|---|---|---|
| N = 2048 | 0.59 | 0.156 | 0.156 | 1.00 |
| N = 4096 | 1.42 | 0.386 | 0.386 | 1.17 |

### EXP 8: 48-block drift (N = 512, C = 128, b = 32) and one-block latency (N = 2048, fp16, b = 64)

**Grid, family A, cross-fiber bases every block**

| G | r | p | drift | latency ms | kappa max | kappa median | guard pivots |
|---|---|---|---|---|---|---|---|
| 1 | 8 | 8 | 9.13% | 292 | 4.80 | 2.75 | 0 |
| 1 | 8 | 12 | 8.65% | 332 | 3.89 | 2.40 | 0 |
| 1 | 8 | 16 | 8.28% | 352 | 3.36 | 2.18 | 0 |
| 1 | 12 | 12 | 3.93% | 396 | 5.01 | 2.55 | 0 |
| 1 | 12 | 18 | 3.63% | 448 | 3.39 | 2.14 | 0 |
| 1 | 12 | 24 | 3.35% | 506 | 2.47 | 1.75 | 0 |
| 1 | 16 | 16 | 3.02% | 491 | 5.81 | 2.59 | 0 |
| 1 | 16 | 24 | 2.51% | 633 | 2.68 | 1.86 | 0 |
| 1 | 16 | 32 | 2.01% | 687 | 1.00 | 1.00 | 0 |
| 4 | 8 | 8 | 13.32% | 306 | 9.88 | 2.53 | 299 |
| 4 | 8 | 12 | 11.71% | 341 | 3.39 | 2.26 | 0 |
| 4 | 8 | 16 | 10.68% | 368 | 2.84 | 1.89 | 0 |
| 4 | 12 | 12 | 8.18% | 465 | 9.95 | 2.55 | 641 |
| 4 | 12 | 18 | 4.75% | 485 | 3.88 | 2.00 | 0 |
| 4 | 12 | 24 | 3.98% | 550 | 2.13 | 1.54 | 0 |
| 4 | 16 | 16 | 3.14% | 605 | 9.82 | 2.32 | 817 |
| 4 | 16 | 24 | 2.09% | 631 | 3.75 | 1.69 | 0 |
| 4 | 16 | 32 | 1.85% | 758 | 1.00 | 1.00 | 0 |
| 8 | 8 | 8 | 10.61% | 354 | 9.94 | 2.22 | 694 |
| 8 | 8 | 12 | 9.88% | 336 | 5.43 | 2.20 | 23 |
| 8 | 8 | 16 | 8.87% | 380 | 3.00 | 1.94 | 0 |
| 8 | 12 | 12 | 5.40% | 504 | 7.98 | 2.22 | 1320 |
| 8 | 12 | 18 | 4.86% | 526 | 4.55 | 2.05 | 0 |
| 8 | 12 | 24 | 4.16% | 610 | 2.26 | 1.53 | 0 |
| 8 | 16 | 16 | 2.19% | 689 | 9.98 | 2.24 | 1051 |
| 8 | 16 | 24 | 1.74% | 685 | 4.37 | 1.71 | 0 |
| 8 | 16 | 32 | 1.55% | 1136 | 1.00 | 1.00 | 0 |
| 16 | 8 | 8 | 10.93% | 616 | 9.87 | 2.37 | 987 |
| 16 | 8 | 12 | 8.40% | 460 | 9.43 | 2.23 | 11 |
| 16 | 8 | 16 | 8.03% | 525 | 3.43 | 1.90 | 0 |
| 16 | 12 | 12 | 3.46% | 696 | 9.99 | 2.24 | 1414 |
| 16 | 12 | 18 | 3.06% | 690 | 8.35 | 2.04 | 2 |
| 16 | 12 | 24 | 2.77% | 806 | 2.99 | 1.55 | 0 |
| 16 | 16 | 16 | 1.86% | 1092 | 9.95 | 2.09 | 1394 |
| 16 | 16 | 24 | 1.57% | 919 | 5.29 | 1.69 | 0 |
| 16 | 16 | 32 | 1.40% | 1152 | 1.00 | 1.00 | 0 |

**Refresh modes (G = 8)**

| family | r | p | static_basis | bug_every_2 | bug_fiber | hybrid_exact_4 |
|---|---|---|---|---|---|---|
| A_outerplanar | 8 | 12 | 12.02% (247 ms) | 10.35% (348 ms) | 9.88% (336 ms) | 4.55% (985 ms) |
| A_outerplanar | 16 | 24 | 2.40% (900 ms) | 1.90% (686 ms) | 1.74% (685 ms) | 1.10% (1320 ms) |
| B_genus1 | 8 | 12 | 11.81% (247 ms) | 10.01% (348 ms) | 9.60% (336 ms) | 4.53% (985 ms) |
| B_genus1 | 16 | 24 | 2.38% (900 ms) | 1.82% (686 ms) | 1.64% (685 ms) | 1.08% (1320 ms) |
| C_delaunay | 8 | 12 | 3.30% (247 ms) | 2.59% (348 ms) | 2.35% (336 ms) | 1.83% (985 ms) |
| C_delaunay | 16 | 24 | 1.22% (900 ms) | 0.91% (686 ms) | 0.84% (685 ms) | 0.64% (1320 ms) |

**Configurations run on all three families (bug_fiber)**

| G | r | p | A | B | C | max | latency ms |
|---|---|---|---|---|---|---|---|
| 1 | 8 | 8 | 9.13% | 9.43% | 2.36% | 9.43% | 292 |
| 1 | 8 | 12 | 8.65% | 8.58% | 2.28% | 8.65% | 332 |
| 8 | 8 | 12 | 9.88% | 9.60% | 2.35% | 9.88% | 336 |
| 1 | 8 | 16 | 8.28% | 8.53% | 2.19% | 8.53% | 352 |
| 1 | 12 | 12 | 3.93% | 3.78% | 1.53% | 3.93% | 396 |
| 1 | 12 | 18 | 3.63% | 3.64% | 1.38% | 3.64% | 448 |
| 1 | 16 | 16 | 3.02% | 2.89% | 0.99% | 3.02% | 491 |
| 4 | 16 | 24 | 2.09% | 2.18% | 0.88% | 2.18% | 631 |
| 8 | 16 | 24 | 1.74% | 1.64% | 0.84% | 1.74% | 685 |
| 16 | 16 | 24 | 1.57% | 1.50% | 0.81% | 1.57% | 919 |
| 8 | 16 | 32 | 1.55% | 1.48% | 0.80% | 1.55% | 1136 |
| 16 | 16 | 32 | 1.40% | 1.33% | 0.76% | 1.40% | 1152 |

### EXP 9: one full block (C = 128, b = 64, family A), latency ms / peak GB

| method | N=256 | N=512 | N=1024 | N=2048 | N=4096 | N=8192 |
|---|---|---|---|---|---|---|
| dense_fp32 | 12 ms / 0.38 GB | 44 ms / 1.06 GB | 237 ms / 3.31 GB | - | - | - |
| dense_fp16 | 7 ms / 0.19 GB | 36 ms / 0.75 GB | 144 ms / 1.81 GB | 873 ms / 6.31 GB | - | - |
| v2_r8 | 31 ms / 0.22 GB | 135 ms / 0.35 GB | 488 ms / 0.76 GB | 1,904 ms / 2.03 GB | 7,185 ms / 5.57 GB | - |
| v3_accurate | 45 ms / 0.07 GB | 106 ms / 0.22 GB | 252 ms / 0.37 GB | 822 ms / 0.97 GB | 2,470 ms / 3.19 GB | skipped |
| v3_fast | 32 ms / 0.07 GB | 68 ms / 0.18 GB | 146 ms / 0.34 GB | 390 ms / 0.75 GB | 1,172 ms / 2.16 GB | 3,691 ms / 6.84 GB |
| native_r8 | 31 ms / 0.07 GB | 54 ms / 0.12 GB | 94 ms / 0.26 GB | 210 ms / 0.68 GB | 589 ms / 1.78 GB | 1,608 ms / 4.97 GB |
| dense fp16 lower bound | 0.06 GB | 0.25 GB | 1.00 GB | 4.00 GB | 16.00 GB | 64.00 GB |

| ratio | N=256 | N=512 | N=1024 | N=2048 | N=4096 | N=8192 |
|---|---|---|---|---|---|---|
| v3_accurate | 0.15x speed, 0.36x mem vs dense; 0.7x speed, 0.31x mem vs v2 | 0.34x speed, 0.30x mem vs dense; 1.3x speed, 0.64x mem vs v2 | 0.57x speed, 0.21x mem vs dense; 1.9x speed, 0.49x mem vs v2 | 1.06x speed, 0.15x mem vs dense; 2.3x speed, 0.48x mem vs v2 | 0.199x mem vs dense LB; 2.9x speed, 0.57x mem vs v2 | - |
| v3_fast | 0.21x speed, 0.36x mem vs dense; 1.0x speed, 0.31x mem vs v2 | 0.53x speed, 0.25x mem vs dense; 2.0x speed, 0.52x mem vs v2 | 0.99x speed, 0.19x mem vs dense; 3.3x speed, 0.45x mem vs v2 | 2.24x speed, 0.12x mem vs dense; 4.9x speed, 0.37x mem vs v2 | 0.135x mem vs dense LB; 6.1x speed, 0.39x mem vs v2 | 0.107x mem vs dense LB |
| native_r8 | 0.22x speed, 0.35x mem vs dense; 1.0x speed, 0.31x mem vs v2 | 0.67x speed, 0.15x mem vs dense; 2.5x speed, 0.33x mem vs v2 | 1.53x speed, 0.15x mem vs dense; 5.2x speed, 0.35x mem vs v2 | 4.15x speed, 0.11x mem vs dense; 9.1x speed, 0.33x mem vs v2 | 0.111x mem vs dense LB; 12.2x speed, 0.32x mem vs v2 | 0.078x mem vs dense LB |

**48-block stacks (fp16, end to end incl. compression)**

| N | method | G, r, p | seconds | compress s | peak GB | guard max GB (incl. cache) | finite |
|---|---|---|---|---|---|---|---|
| 2048 | v3_accurate | 8, 16, 24 | 42.0 | 7.0 | 1.25 | 2.03 | True |
| 2048 | v3_fast | 1, 12, 12 | 25.9 | 6.9 | 0.96 | 1.89 | True |
| 4096 | v3_fast | 1, 12, 12 | 85.0 | 27.1 | 2.71 | 3.62 | True |
| 8192 | v3_fast | 1, 12, 12 | 302.1 | 108.0 | 8.47 | 9.34 | True |

**Stage breakdown (ms per block, fp16)**

- n = 2048, method = v2_r8, stage_a_ms = 934.6, contract_ms = 150.6, stage_c_ms = 711.2
- n = 2048, method = v3_fast, G = 1, r = 12, p = 12, fiber_bases_ms = 29.4, stage_ab_ms = 283.3, stage_c_ms = 64.0, near_ab_ms_all_groups = 29.2, near_t1_metal_ms_one_group = 33.6
- n = 4096, method = v2_r8, stage_a_ms = 3621.5, contract_ms = 390.0, stage_c_ms = 2782.6
- n = 4096, method = v3_fast, G = 1, r = 12, p = 12, fiber_bases_ms = 57.6, stage_ab_ms = 997.4, stage_c_ms = 168.8, near_ab_ms_all_groups = 86.1, near_t1_metal_ms_one_group = 70.7

