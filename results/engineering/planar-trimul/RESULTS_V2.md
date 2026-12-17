# PlanarTriMul v2: dual-tree partition, persistent compressed pair state, Metal kernels

Pomirleanu Vlad-Andrei, 16 December 2026

Hardware: Apple M4 Pro (24 GB unified memory), MLX 0.32.5, PyTorch 2.15. Every number below was
measured on this machine. No CUDA, no cloud.

## v1 to v2: before and after

| metric | v1 | v2 | target | met? |
|---|---|---|---|---|
| Family A sparsity constant C_sp (b = 32), N = 1024 / 4096 / 8192 | 13 / 66 / 163 (2D spectral) | 9 / 17 / 14 (dual tree) | bounded O(1) | **yes** |
| Family A max near degree (b = 64), N = 1024 / 4096 / 8192 | 10 / 35 / 82 | 7 / 10 / 10 | bounded O(1) | **yes** |
| Family A hierarchical slope, formatted H x H (op count, 512-4096) | 2.00 | **1.69** | < 1.8 | **yes** |
| Family A hierarchical slope, A_H B^T with dense output (wall clock, 2048-8192) | 2.83 | 1.97 | < 1.8 | **no**: a dense N x N output costs Omega(N^2), so the slope cannot go below 2 |
| Family A contraction error at N = 1024, r = 8, b = 64, eta = 1 | 7.3e-4 (2D spectral) | 4.7e-3 (dual tree, fill 1.0); 1.8e-3 (fill 0.75, N_pad +38%) | no worse | **no**: bounded degree costs accuracy at small N |
| Working memory vs dense (fp32, N = 2048, full block) | 6.7-8.9x more than dense (contraction only, N = 4096) | **0.31x** (r = 8) / 0.50x (r = 16) | < 1.0x | **yes** |
| Memory vs dense at N = 4096 (fp16) | dense state does not fit | 6.2 GB vs >= 16 GB dense lower bound (0.39x) | < 1.0x | **yes** (vs lower bound; dense cannot run) |
| Memory vs dense at N = 8192 | dense does not fit | not run: estimated footprint > 10.5 GB budget at C = 128 | < 1.0x, measured | **not demonstrated** |
| Memory crossover N* (persistent footprint < dense) | none (v1 always used more) | fp32: N* <= 512 (r = 8), ~1024 (r = 16); fp16: ~1024 (r = 8), between 1024 and 2048 (r = 16) | | |
| Speed vs dense MLX at N = 2048 (full block) | 0.26x (contraction only, MLX fp32) | 0.60x fp32 (r = 8), 0.51x fp16 (r = 8) | > 1.0x at N <= 2048 | **no** |
| Speed crossover N* | between 4096 and 8192 (contraction only, MLX) | not reached where dense runs (N <= 2048); dense cannot run at N >= 4096 (fp16) / 2048 (fp32) on this budget | <= 2048 | **no** |
| 48-block drift, r = 16 (N = 512, C = 128) | 0.70% (dense state, one family) | A 1.35%, B 1.32%, C 0.74% (fp32); 1.41 / 1.40 / 0.80% (fp16) | < 1.5% on all 3 | **yes** |
| 48-block exactness at r = b | 7.1e-7 | 3.4e-7 (A, B), 4.2e-7 (C), fp32; < 5e-3 fp16 (test) | < 1e-4 / 5e-3 | **yes** |
| Metal near-field kernel vs MLX reference (N = 2048, C = 128) | none | 2.3-4.6x faster, 10x less memory; parity 1e-6 fp32, 3e-4 fp16 | < 1e-5 / 2e-3 | **yes** |
| Metal core / projection / reconstruction kernels | none | correct (parity <= 3.8e-4 fp16) but 2.5-24x slower than MLX GEMMs, so not used | | kept as tested references |
| Training-loss parity, 48 blocks | v1: H^2 0.6387 vs dense 0.6308 after 40 Adam steps | not run: the persistent path is inference-only (no autograd) | | **not done** |
| Tests | 48 | 48 v1 + 18 v2 = **66 passing** | all v1 green | **yes** |

Summary:
- **Delivered:** the dual tree removes the family A blow-up of v1. The persistent state removes the
  dense state and runs the unmodified block in less memory than dense from N ≈ 1024 on. It is the only
  configuration that runs at all at N = 4096 with C = 128 under the 12 GB limit. Drift stays below 1.5%
  over 48 blocks on all three families.
- **Not delivered:** faster than dense at N ≤ 2048. On Apple Silicon the persistent block is 1.7-7x
  slower than the dense MLX block wherever dense fits (the gap is smallest at the largest N: 1.7x at
  N = 2048, fp32, r = 8). Section 4 gives the reasons and a FLOP ceiling.

## 1. What changed

### Upgrade 1: dual-tree order (`planar_layout.dual_tree_layout`)

1. `nested_core` splits the chords into a maximal nested arc set and crossing bridges in O(E log E).
   Bridges are kept as extra edges, so they still force near blocks.
2. `vertex_tree` builds the dual (vertex) tree in O(N). For an arc (i, j), the parent of j is i. Every
   other vertex hangs from its innermost enclosing opening end. The subtree of i is exactly the
   interval [i, j]. Its preorder is the sequence order.
3. The preorder is bisected recursively. Each cut lies within 1/6 of the weighted centroid, so each side
   gets 1/3 to 2/3 of the weight, and at the position crossed by the fewest edges. Leaves are contiguous
   preorder intervals, i.e. connected unions of dual-tree subtrees.

At leaf fill 1.0 with b dividing N, the capacity constraint leaves no freedom: the cuts are the equal
cuts and the layout equals the 1D index order. The boundedness comes from the tree preorder itself. An
interval of b vertices exchanges edges with O(b / stem length) other intervals, independent of N. With
fill 0.75 (38% padding) the cuts move to low-crossing positions, and the error at r = 8 drops 2.6x
(4.7e-3 to 1.8e-3).

Treewidth <= 2 bounds the separator between a cluster and its complement. It does not give O(1)
portals for every interval cluster: an interval can contain the ends of many stems. What the
experiments show is a bounded *degree*: at most 10 near blocks per row for N up to 8192 (16384 in a
side run).

**Graph-metric admissibility was tested and rejected.** Using cluster diameter and distance in hop
metric made the degree worse (max 119 at N = 8192, eta = 1). The stems act as shortcuts, so most
clusters lie within one diameter of each other. For tree-like graphs, low rank comes from small
separators, not from distance.

### Upgrade 2: persistent compressed state (`planar_trimul/persistent_h2.py`)

State per pair tensor:
- near blocks `[E, b, b, C]`, with E = O(M);
- far cores `[M^2, C, r, r]`;
- per-channel cluster bases `Q [C, M, b, r]`, shared by the rows and columns of a cluster.

One block:

| stage | what happens |
|---|---|
| A | Near blocks: exact LN, projections, gates and padding mask. Far blocks are rebuilt in 128 MB chunks with the exact entrywise operations. Pass 1 sketches the far row and column spaces of a and b. A GPU basis builder (CGS2 plus subspace iteration on the small Gram) gives per-channel bases Q_ab. Pass 2 projects a and b onto them. |
| B | y = a b^T (incoming: transpose the compressed states) with all four terms in compressed form. Near outputs are exact: the Metal near x near kernel, the cross terms through r x r cores, and Q_u (sum_k S_a S_b^T) Q_v^T. Far outputs are Q^T a Q (Q^T b Q)^T as one (M r) x (M r) GEMM per channel, plus a correction LA (I - Q_k Q_k^T) LB^T for far pairs that share a near k. |
| C | dz = sig(W_g LN(z)) * W_z LN_out(y) entrywise, z' = z + dz. The new z basis is re-sketched from z' (pass 1), then z' is projected (pass 2). |

No N x N array exists after compression. The state is compressed once by streaming over block rows,
so the full z is never needed, and decompressed once at the end.

**Deviation from the directive: no surrogate nonlinearity.** The directive proposed applying the
linears to the cores and replacing LayerNorm and the gates with block-wise surrogates on the far field.
That changes the model, so it cannot match the dense block even at r = b, which contradicts the
required r = b exactness. v2 keeps the exact block. The only approximation is the projection of a, b,
y and z' onto the cluster bases, and at r = b the result equals dense (3.4e-7 after 48 blocks). The
price is that the per-entry projections (about 6 C^2 multiply-adds per entry) still run on every far
entry, twice per stage because of the two-pass bases.

**Deviation: per-channel bases.** One basis per cluster shared by all 128 channels was tried first.
It needed more than r = 16 even for z itself: 3.8% of the far energy was lost, and the 48-block drift
was 4.4%. Per-channel bases, refreshed every block, brought the drift to 1.3%. Refreshing the z basis
only every 2 blocks raised the drift to 2.2%, so the bases are refreshed every block.

### Upgrade 3: Metal kernels (`planar_trimul/metal_kernels.py`) and `mx.compile`

| kernel | design | parity fp32 / fp16 | speed vs MLX | used |
|---|---|---|---|---|
| `sparse_near_trimul` | CSR triple list; one threadgroup per (output block, channel); 4 x 4 register patch per thread; 16-wide K slices in threadgroup memory; fp32 accumulation | 1.1e-6 / 3.6e-4 | **2.3-4.6x faster, 10x less memory** (no gather buffers) | yes |
| `core_contract` | threadgroup per (u, v, c), r x r tile in threadgroup memory | exact / 3.7e-4 | 3.7x slower than the MLX GEMM | no |
| `project_blocks` | Q_u^T X Q_v from channel-last blocks, staged through threadgroup memory | exact / 3.8e-4 | 2.4x slower | no |
| `reconstruct_blocks` | Q_u S Q_v^T to channel-last | 2.5e-7 / 2.4e-4 | 24x slower (naive) | no |

The core product is a plain (M r) x (M r) GEMM, and MLX's GEMM beats the hand kernel. That kernel is
shipped and tested but switched off (`metal_core=False`). `mx.compile` fuses the entrywise stage maps
(LN, the projections, sigmoid gates, products) and the basis builder.

## 2. Results

### 2.1 Partition scaling (figure `v2_familyA_dualtree_scaling.png`)

| family A | N = 1024 | 2048 | 4096 | 8192 |
|---|---|---|---|---|
| C_sp, 2D spectral (v1) | 13 | 30 | 66 | 163 |
| C_sp, dual tree (v2) | 9 | 12 | 17 | 14 |
| max near degree, spectral / dual tree | 10 / 7 | 17 / 8 | 35 / 10 | 82 / 10 |
| A_H B^T seconds (CPU), spectral / dual tree | 0.040 / 0.031 | 0.131 / 0.109 | 0.671 / 0.424 | 6.63 / 1.67 |

Slopes:
- Formatted H x H operation count: 1.69 (dual tree) vs 2.00 (spectral), family A; 1.62 vs 2.07,
  family B.
- A_H B^T wall clock, 512-8192: 1.91 vs 2.35. It cannot fall below 2 with a dense output.
- Tree block count: N^1.13 vs N^1.36.

### 2.2 48-block accuracy (persistent, vs PyTorch fp32 dense, N = 512, C = 128)

| family (order) | r = 8 | r = 16 fp32 | r = 16 fp16 | r = 32 = b |
|---|---|---|---|---|
| A (dual tree) | 5.5% | **1.35%** | 1.41% | 3.4e-7 |
| B genus 1 (dual tree) | 4.6% | **1.32%** | 1.40% | 3.4e-7 |
| C Delaunay (2D spectral, no backbone) | 1.7% | **0.74%** | 0.80% | 4.2e-7 |

As in v1, the drift saturates: most of it accrues in the first 12 blocks. For comparison, v1 reached
0.70% at r = 16 with an approximate contraction but a dense, exact state. v2 also compresses the state,
which doubles the error at the same rank.

### 2.3 Speed and memory, one block (figure `v2_speedup_and_vram.png`)

Family A, C = 128, b = 64. Latency in ms; footprint in GB including the resident state.

| | N = 1024 | 2048 | 4096 |
|---|---|---|---|
| dense fp32 | 261 ms, 3.3 GB | 1438 ms, 12.3 GB (over budget, see Limitations) | cannot run |
| persistent fp32 r = 8 | 663 ms, 2.0 GB | 2414 ms, **3.85 GB** | estimated over 10.5 GB |
| dense fp16 | 172 ms, 1.8 GB | 1005 ms, 6.3 GB | cannot run (>= 16 GB) |
| persistent fp16 r = 8 | 529 ms, 1.9 GB | 1974 ms, **3.3 GB** | 8648 ms, **6.2 GB** |
| persistent fp16 r = 16 | 688 ms, 2.1 GB | 2610 ms, 4.5 GB | estimated over 10.5 GB |
| v1 flat H^2 fp16 r = 8 (dense state) | 387 ms, 3.3 GB | estimated 14 GB | cannot run |

48-block stacks, end to end (persistent includes compression):

| N | dense | persistent r = 16 |
|---|---|---|
| 1024 fp16 | 7.9 s | 35.7 s |
| 2048 fp16 | 44.0 s | 136 s |
| 4096 fp16 | cannot run | **532 s** at about 6 GB |

## 3. Crossover lengths

| | fp32 | fp16 |
|---|---|---|
| memory N* (persistent footprint < dense), r = 8 | <= 512 (0.94x at 512, 0.61x at 1024) | ~1024 (1.03x at 1024, 0.52x at 2048) |
| memory N*, r = 16 | ~1024 (0.72x at 1024) | between 1024 and 2048 (1.17x, then 0.72x) |
| speed N* | not reached: 0.60x at N = 2048 (r = 8); dense fp32 does not fit at 4096 | not reached: 0.51x at 2048 (r = 8); dense fp16 does not fit at 4096 |

Persistent fp16 r = 8 grew x4.4 from N = 2048 to 4096; dense fp16 grew x5.8 from 1024 to 2048, and
x8 for an ideal N^3. So dense fp16 would take about 6-8 s at N = 4096 if memory allowed, while
persistent took 8.6 s. Speed parity therefore lies at or beyond N ≈ 4096-8192. That is an
extrapolation, not a measurement.

## 4. Why it is not faster at N <= 2048

1. **FLOP ceiling of the exact block.**
   - Dense costs about 6 C^2 N^2 (projections) + 2 C N^3 (contraction) multiply-adds.
   - The persistent block keeps the projections on every entry. With two-pass bases it runs them twice
     on the far field: about 12 C^2 N^2.
   - Even with a free contraction, the speed-up is at most (6 C^2 + 2 C N) / (12 C^2) = 0.5 + N / (6 C).
     That is 1.8x at N = 1024 and 3.2x at N = 2048 for C = 128.
2. **Small-matrix work.** Per-channel bases turn the rebuild, projection and sketches into about 10^5
   tiny GEMMs (64 x 16 x 16) per chunk. MLX runs these far below peak. The hand-written Metal versions
   were slower still. Measured at N = 2048: stage A about 1.0 s (projections 0.36 s, sketches 0.25 s,
   projections onto bases 0.15 s, CGS2 bases 0.09-0.33 s); contraction 0.16 s; stage C about 1.0 s.
3. **Bases.** Getting the CGS2 orthogonalization and truncation onto the GPU removed a 0.8 s CPU SVD
   per call. The faster Newton-Schulz alternative failed on fast-decaying spectra (orthogonality error
   0.74, drift up to 29%) and was rejected.

Next tests that could change the speed verdict:
- one-pass co-range sketches (cores sketched in the same pass), which would remove the second pass;
- a fused Metal kernel that rebuilds a far block, applies LN and the projections, and projects back
  without leaving threadgroup memory;
- bases shared over groups of channels, which would make the projections dense GEMMs again.

## 5. Limitations and incidents

1. **One run exceeded the 12 GB limit.** The dense fp32 block at N = 2048 measured a 12.31 GB peak,
   because the first memory guard (5 x N^2 C) was too loose. The run was stopped before the next
   configuration, and the guards were recalibrated from measured footprints:
   - dense 7x, v1 13x;
   - a calibrated persistent model with an online safety factor;
   - cap 10.5 GB.
   No later instrumented run exceeded 9.4 GB. The 48-block N = 4096 fp16 r = 16 stack was not
   peak-instrumented; its uncalibrated one-block estimate was 6.4 GB, or 9.3-11.4 GB with the
   calibration factor. The system kept more than 70% of memory free throughout.
2. **N = 8192 was not run.** At C = 128 the persistent footprint estimate is 8.8 GB times the measured
   calibration factor (1.4-1.8), above budget even in fp16 at r = 8. Seven core-sized arrays are alive
   during the contraction (z, a, b, y, the two projected cores, the GEMM output). Freeing a, b before
   stage C, or using b = 128, would be needed.
3. **Inference only.** The persistent MLX path has no autograd, so the training-parity item was not
   run. The v1 PyTorch H^2 path remains differentiable and passes `gradcheck`.
4. **Synthetic inputs.** Drift was measured on heat, Yukawa and attention-like channels with random
   stack weights; speed and memory on heat channels.
5. **The dual-tree order needs a backbone** (families A and B). Family C (grid, Delaunay) uses the
   v1 2D spectral order, where C_sp is nearly bounded already.
6. **Dense fp32 measured once at N = 2048.** That latency comes from the single over-budget run, after
   2 warm-ups and 5 timed runs.

## 6. Reproduce

```bash
cd results/engineering/planar-trimul   # from the repository root
.venv/bin/python -m pytest tests/ -q                                  # 66 tests
.venv/bin/python experiments/exp6_dualtree_scaling.py                 # partition scaling
.venv/bin/python experiments/exp5_persistent_metal_bench.py drift     # 48-block drift, 3 families
.venv/bin/python experiments/exp5_persistent_metal_bench.py bench     # one-block speed and memory
.venv/bin/python experiments/exp5_persistent_metal_bench.py stack     # 48-block stacks
.venv/bin/python experiments/make_figures_v2.py && .venv/bin/python experiments/make_tables_v2.py
```

## Appendix: full tables

### EXP 6: partition scaling

| family | order | N | far | near max | near mean | tree blocks | C_sp | A_H B^T s | H x H flops |
|---|---|---|---|---|---|---|---|---|---|
| A_outerplanar | planar_2d_spectral | 256 | 0.250 | 4 | 3.00 | 52 | 8 | 0.002 | 2.47e+07 |
| A_outerplanar | linear_1d | 256 | 0.125 | 4 | 3.50 | 58 | 7 | 0.002 | 2.78e+07 |
| A_outerplanar | dual_tree | 256 | 0.125 | 4 | 3.50 | 58 | 7 | 0.002 | 2.78e+07 |
| A_outerplanar | planar_2d_spectral | 512 | 0.438 | 8 | 4.50 | 172 | 16 | 0.008 | 1.49e+08 |
| A_outerplanar | linear_1d | 512 | 0.562 | 5 | 3.50 | 136 | 7 | 0.008 | 9.32e+07 |
| A_outerplanar | dual_tree | 512 | 0.562 | 5 | 3.50 | 136 | 7 | 0.008 | 9.32e+07 |
| A_outerplanar | planar_2d_spectral | 1024 | 0.695 | 10 | 4.88 | 412 | 13 | 0.040 | 5.01e+08 |
| A_outerplanar | linear_1d | 1024 | 0.773 | 7 | 3.62 | 316 | 9 | 0.032 | 3.28e+08 |
| A_outerplanar | dual_tree | 1024 | 0.773 | 7 | 3.62 | 316 | 9 | 0.031 | 3.28e+08 |
| A_outerplanar | planar_2d_spectral | 2048 | 0.797 | 17 | 6.50 | 1072 | 30 | 0.131 | 1.99e+09 |
| A_outerplanar | linear_1d | 2048 | 0.871 | 8 | 4.12 | 736 | 12 | 0.109 | 1.11e+09 |
| A_outerplanar | dual_tree | 2048 | 0.871 | 8 | 4.12 | 736 | 12 | 0.109 | 1.11e+09 |
| A_outerplanar | planar_2d_spectral | 4096 | 0.856 | 35 | 9.22 | 3010 | 66 | 0.671 | 9.48e+09 |
| A_outerplanar | linear_1d | 4096 | 0.933 | 10 | 4.31 | 1576 | 17 | 0.388 | 3.07e+09 |
| A_outerplanar | dual_tree | 4096 | 0.933 | 10 | 4.31 | 1576 | 17 | 0.424 | 3.07e+09 |
| A_outerplanar | planar_2d_spectral | 8192 | 0.915 | 82 | 10.83 | 7084 | 163 | 6.627 | nan |
| A_outerplanar | linear_1d | 8192 | 0.968 | 10 | 4.14 | 3082 | 14 | 1.720 | nan |
| A_outerplanar | dual_tree | 8192 | 0.968 | 10 | 4.14 | 3082 | 14 | 1.674 | nan |
| B_genus2 | planar_2d_spectral | 256 | 0.000 | 4 | 4.00 | 64 | 8 | 0.001 | 3.4e+07 |
| B_genus2 | linear_1d | 256 | 0.125 | 4 | 3.50 | 58 | 7 | 0.003 | 2.78e+07 |
| B_genus2 | dual_tree | 256 | 0.125 | 4 | 3.50 | 58 | 7 | 0.003 | 2.78e+07 |
| B_genus2 | planar_2d_spectral | 512 | 0.344 | 8 | 5.25 | 190 | 12 | 0.010 | 1.66e+08 |
| B_genus2 | linear_1d | 512 | 0.500 | 6 | 4.00 | 154 | 9 | 0.009 | 1.15e+08 |
| B_genus2 | dual_tree | 512 | 0.500 | 6 | 4.00 | 154 | 9 | 0.010 | 1.15e+08 |
| B_genus2 | planar_2d_spectral | 1024 | 0.578 | 14 | 6.75 | 532 | 26 | 0.049 | 7.96e+08 |
| B_genus2 | linear_1d | 1024 | 0.758 | 7 | 3.88 | 346 | 9 | 0.044 | 3.81e+08 |
| B_genus2 | dual_tree | 1024 | 0.758 | 7 | 3.88 | 346 | 9 | 0.042 | 3.81e+08 |
| B_genus2 | planar_2d_spectral | 2048 | 0.691 | 22 | 9.88 | 1528 | 40 | 0.187 | 3.68e+09 |
| B_genus2 | linear_1d | 2048 | 0.867 | 8 | 4.25 | 766 | 12 | 0.103 | 1.2e+09 |
| B_genus2 | dual_tree | 2048 | 0.867 | 8 | 4.25 | 766 | 12 | 0.120 | 1.2e+09 |
| B_genus2 | planar_2d_spectral | 4096 | 0.848 | 53 | 9.72 | 3286 | 93 | 0.764 | 1.19e+10 |
| B_genus2 | linear_1d | 4096 | 0.932 | 10 | 4.38 | 1624 | 17 | 0.458 | 3.31e+09 |
| B_genus2 | dual_tree | 4096 | 0.932 | 10 | 4.38 | 1624 | 17 | 0.469 | 3.31e+09 |
| B_genus2 | planar_2d_spectral | 8192 | 0.910 | 51 | 11.52 | 8014 | 87 | 8.122 | nan |
| B_genus2 | linear_1d | 8192 | 0.967 | 10 | 4.19 | 3154 | 14 | 1.702 | nan |
| B_genus2 | dual_tree | 8192 | 0.967 | 10 | 4.19 | 3154 | 14 | 1.599 | nan |

| family / order | A_H B^T slope 512-8192 | 2048-8192 | H x H op-count slope 512-4096 | block-count slope |
|---|---|---|---|---|
| A_outerplanar/planar_2d_spectral | 2.35 | 2.83 | 2.00 | 1.36 |
| A_outerplanar/linear_1d | 1.92 | 1.99 | 1.69 | 1.13 |
| A_outerplanar/dual_tree | 1.91 | 1.97 | 1.69 | 1.13 |
| B_genus2/planar_2d_spectral | 2.33 | 2.72 | 2.07 | 1.34 |
| B_genus2/linear_1d | 1.84 | 2.02 | 1.62 | 1.09 |
| B_genus2/dual_tree | 1.83 | 1.87 | 1.62 | 1.09 |

**Accuracy at N = 1024 (b = 64, eta = 1), relative Frobenius error**

| family | layout | N_pad | far | near max/mean | r=4 | r=8 | r=16 |
|---|---|---|---|---|---|---|---|
| A_outerplanar | planar_2d_spectral | 1024 | 0.695 | 10/4.88 | 2.6e-03 | 7.3e-04 | 3.5e-04 |
| A_outerplanar | linear_1d | 1024 | 0.773 | 7/3.62 | 1.5e-02 | 4.7e-03 | 1.1e-03 |
| A_outerplanar | dual_tree | 1024 | 0.773 | 7/3.62 | 1.5e-02 | 4.7e-03 | 1.1e-03 |
| A_outerplanar | dual_tree_fill0.75 | 1408 | 0.785 | 7/4.73 | 9.0e-03 | 1.8e-03 | 4.3e-04 |
| B_genus1 | planar_2d_spectral | 1024 | 0.617 | 16/6.12 | 2.2e-03 | 5.6e-04 | 3.3e-04 |
| B_genus1 | linear_1d | 1024 | 0.766 | 7/3.75 | 3.8e-02 | 6.2e-03 | 1.1e-03 |
| B_genus1 | dual_tree | 1024 | 0.766 | 7/3.75 | 3.8e-02 | 6.2e-03 | 1.1e-03 |
| B_genus1 | dual_tree_fill0.75 | 1408 | 0.781 | 7/4.82 | 1.8e-02 | 1.8e-03 | 4.9e-04 |

### EXP 5: 48-block drift vs the PyTorch float32 dense stack (N = 512, C = 128)

| family | order | far | r | dtype | block 1 | 12 | 24 | 36 | 48 |
|---|---|---|---|---|---|---|---|---|---|
| A_outerplanar | dual_tree | 0.76 | 8 | fp32 | 2.23e-02 | 4.24e-02 | 4.86e-02 | 5.41e-02 | 5.46e-02 |
| A_outerplanar | dual_tree | 0.76 | 16 | fp32 | 6.00e-03 | 1.13e-02 | 1.27e-02 | 1.36e-02 | 1.35e-02 |
| A_outerplanar | dual_tree | 0.76 | 32 | fp32 | 1.23e-07 | 2.88e-07 | 3.15e-07 | 3.35e-07 | 3.38e-07 |
| A_outerplanar | dual_tree | 0.76 | 16 | fp16 | 6.04e-03 | 1.16e-02 | 1.32e-02 | 1.41e-02 | 1.41e-02 |
| B_genus1 | dual_tree | 0.75 | 8 | fp32 | 2.11e-02 | 3.91e-02 | 4.30e-02 | 4.57e-02 | 4.57e-02 |
| B_genus1 | dual_tree | 0.75 | 16 | fp32 | 5.97e-03 | 1.13e-02 | 1.26e-02 | 1.33e-02 | 1.32e-02 |
| B_genus1 | dual_tree | 0.75 | 32 | fp32 | 1.25e-07 | 2.92e-07 | 3.13e-07 | 3.33e-07 | 3.38e-07 |
| B_genus1 | dual_tree | 0.75 | 16 | fp16 | 6.01e-03 | 1.15e-02 | 1.30e-02 | 1.40e-02 | 1.40e-02 |
| C_delaunay | planar_2d_spectral | 0.33 | 8 | fp32 | 8.46e-03 | 1.53e-02 | 1.54e-02 | 1.59e-02 | 1.73e-02 |
| C_delaunay | planar_2d_spectral | 0.33 | 16 | fp32 | 3.43e-03 | 6.63e-03 | 6.63e-03 | 6.80e-03 | 7.39e-03 |
| C_delaunay | planar_2d_spectral | 0.33 | 32 | fp32 | 1.64e-07 | 3.54e-07 | 3.69e-07 | 3.90e-07 | 4.21e-07 |
| C_delaunay | planar_2d_spectral | 0.33 | 16 | fp16 | 3.46e-03 | 6.80e-03 | 6.92e-03 | 7.21e-03 | 7.98e-03 |

### EXP 5: one full block (C = 128, family A, dual-tree order)

**fp32, b = 64**: latency ms (x = dense / method) and peak footprint GB

| method | N=256 | N=512 | N=1024 | N=2048 | N=4096 | N=8192 |
|---|---|---|---|---|---|---|
| dense r=0 ms | 10 | 57 | 261 | 1,438 | skipped | skipped |
| v1_flat_h2 r=8 ms | 46 (0.22x) | 162 (0.35x) | 580 (0.45x) | - | skipped | skipped |
| v1_flat_h2 r=16 ms | 67 (0.15x) | 222 (0.25x) | 645 (0.40x) | - | skipped | skipped |
| persistent r=8 ms | 34 (0.30x) | 121 (0.47x) | 663 (0.39x) | 2,414 (0.60x) | skipped | skipped |
| persistent r=16 ms | 57 (0.18x) | 185 (0.31x) | 770 (0.34x) | 2,976 (0.48x) | skipped | skipped |
| dense r=0 GB | 0.38 | 1.06 | 3.31 | 12.31 | - | - |
| v1_flat_h2 r=8 GB | 1.52 | 2.55 | 6.14 | - | - | - |
| v1_flat_h2 r=16 GB | 1.65 | 2.83 | 6.59 | - | - | - |
| persistent r=8 GB | 0.47 (1.26x) | 1.00 (0.94x) | 2.02 (0.61x) | 3.85 (0.31x) | - | - |
| persistent r=16 GB | 0.63 (1.68x) | 1.35 (1.27x) | 2.38 (0.72x) | 6.20 (0.50x) | - | - |
| dense lower bound GB | 0.12 | 0.50 | 2.00 | 8.00 | 32.00 | 128.00 |

**fp32, b = 32**: latency ms (x = dense / method) and peak footprint GB

| method | N=256 | N=512 | N=1024 | N=2048 | N=4096 |
|---|---|---|---|---|---|
| persistent r=8 ms | 54 (0.19x) | 250 (0.23x) | 857 (0.30x) | 3,411 (0.42x) | skipped |
| persistent r=16 ms | 93 (0.11x) | 353 (0.16x) | 1,368 (0.19x) | skipped | skipped |
| persistent r=8 GB | 0.39 (1.03x) | 0.92 (0.87x) | 1.79 (0.54x) | 4.59 (0.37x) | - |
| persistent r=16 GB | 0.73 (1.95x) | 1.73 (1.63x) | 4.10 (1.24x) | - | - |
| dense lower bound GB | 0.12 | 0.50 | 2.00 | 8.00 | 32.00 |

**fp16, b = 64**: latency ms (x = dense / method) and peak footprint GB

| method | N=256 | N=512 | N=1024 | N=2048 | N=4096 | N=8192 |
|---|---|---|---|---|---|---|
| dense r=0 ms | 8 | 32 | 172 | 1,005 | skipped | skipped |
| v1_flat_h2 r=8 ms | 46 (0.17x) | 165 (0.19x) | 387 (0.44x) | skipped | skipped | skipped |
| v1_flat_h2 r=16 ms | 68 (0.11x) | 220 (0.14x) | 495 (0.35x) | skipped | skipped | skipped |
| persistent r=8 ms | 33 (0.23x) | 114 (0.28x) | 529 (0.32x) | 1,974 (0.51x) | 8,648 | skipped |
| persistent r=16 ms | 55 (0.14x) | 166 (0.19x) | 688 (0.25x) | 2,610 (0.39x) | skipped | skipped |
| dense r=0 GB | 0.19 | 0.75 | 1.81 | 6.31 | - | - |
| v1_flat_h2 r=8 GB | 0.76 | 1.38 | 3.29 | - | - | - |
| v1_flat_h2 r=16 GB | 0.83 | 1.43 | 3.51 | - | - | - |
| persistent r=8 GB | 0.49 (2.59x) | 1.01 (1.35x) | 1.87 (1.03x) | 3.30 (0.52x) | 6.23 (0.39x LB) | - |
| persistent r=16 GB | 0.64 (3.44x) | 1.29 (1.73x) | 2.11 (1.17x) | 4.53 (0.72x) | - | - |
| dense lower bound GB | 0.06 | 0.25 | 1.00 | 4.00 | 16.00 | 64.00 |

**fp16, b = 32**: latency ms (x = dense / method) and peak footprint GB

| method | N=256 | N=512 | N=1024 | N=2048 | N=4096 |
|---|---|---|---|---|---|
| persistent r=8 ms | 57 (0.13x) | 209 (0.15x) | 899 (0.19x) | 3,059 (0.33x) | 13,290 |
| persistent r=16 ms | 96 (0.08x) | 301 (0.11x) | 1,189 (0.14x) | 5,546 (0.18x) | skipped |
| persistent r=8 GB | 0.38 (2.05x) | 0.87 (1.16x) | 1.52 (0.84x) | 2.87 (0.45x) | 9.34 (0.58x LB) |
| persistent r=16 GB | 0.68 (3.63x) | 1.29 (1.72x) | 2.73 (1.50x) | 7.91 (1.25x) | - |
| dense lower bound GB | 0.06 | 0.25 | 1.00 | 4.00 | 16.00 |

(x) after a latency: dense time / method time. (x) after a footprint: persistent / dense measured; 'LB' = persistent / dense lower bound where dense could not run.

### EXP 5: 48-block stacks (seconds, end to end; persistent includes compression)

| N | dtype | dense | persistent r=16 | ratio |
|---|---|---|---|---|
| 1024 | fp16 | 7.9 | 35.7 (compress 2.3) | 0.22 |
| 1024 | fp32 | 11.4 | 39.2 (compress 2.4) | 0.29 |
| 2048 | fp16 | 44.0 | 136.3 (compress 10.3) | 0.32 |
| 4096 | fp16 | - | 532.1 (compress 32.1) | nan |

