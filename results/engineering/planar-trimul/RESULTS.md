# PlanarTriMul: graph-ordered H^2 and hierarchical low-rank triangle multiplicative contraction

Pomirleanu Vlad-Andrei, 16 December 2026

## Summary verdict

| question | answer | evidence |
|---|---|---|
| Is reordering exact? | Yes. One permutation before a 48-block stack and one after it reproduce the original-order stack to 1e-10 (float64). | Thm 1; `test_stack_permute_once_equals_original_order` |
| Is the four-term H^2 contraction exact at r = b? | Yes. Max error about 1e-13 (float64) and below 1e-4 (float32) for all orderings, sketches, bases and both directions. An empty far mask is exact to 1e-5. | Thm 2, Cor 2a; `test_full_rank_recovery` (36 cases) |
| Are all four terms needed? | Yes. Removing any one of them fails an independent float64 verifier. | Cor 2b; `test_each_of_the_four_terms_is_required` |
| Gradients (outgoing and incoming)? | `gradcheck` passes (float64, QR basis and SVD basis at r = s). Over 48 blocks the weight gradients have cosine >= 0.9999998 with the dense gradients. | `test_gradcheck`, EXP 4 |
| Does the 2D spectral order beat 1D and random orders? | Random is worst everywhere: no admissible far field, and the most energy left at every rank. **2D vs 1D:** at matched compression, 2D gives a 1.8-4.3x lower contraction error at r = 8 in all three families tested, while compressing more blocks. At equal (b, eta), 2D has lower error but 1D compresses more blocks (family A: 70% vs 77% far; grid: 36% vs 82%). For the pure heat kernel on families A/B, 1D leaves slightly less off-diagonal energy (both below 6e-6). | EXP 1, EXP 2 |
| Sub-cubic scaling? | Yes over the measured range. Flat H^2 log-log slopes: 1.8-2.0 (512-4096) on CPU, MPS and MLX, against 2.9-3.1 for dense. A fixed b leaves an asymptotically cubic (r/b)^3 N^3 core term (Thm 5). That term is below the quadratic terms for N < ~4e4. | EXP 3; `test_complexity.py` |
| Faster than dense GEMM? | **No for N <= 4096**: 1.3-3x slower at N = 4096. **Yes at N = 8192** on the Apple GPU: MLX fp32 r = 8 is 1.81x faster, r = 16 1.49x; MPS r = 8 is 1.15x faster, r = 16 at parity. The CPU 8192 runs are too noisy to call. | EXP 3, crossover table |
| Less memory than dense? | **No.** Dense needs one N x N output per channel. The H^2 path holds masked copies, sketches and per-bucket gathers: 6.7-8.9x more working memory at N = 4096 (10.7x for the tree). The O(N^2 C) input and output dominate both. | EXP 3 memory table |
| 48-block stability | Uniform r = 16 drifts 0.70% after 48 blocks. r = 8: 1.9%. r = 4: 3.4%. The layer-adaptive schedule (local error < 2e-3) drifts 0.24%. Drift saturates; it does not grow exponentially. | EXP 4 |
| "True O(N r^2 log N)"? | Only for the formatted H x H -> H product (operation-count slope 1.98, falling to 1.77 at the top of the range). With dense inputs and outputs, Omega(N^2) per channel is a lower bound. | Thm 5(3), Thm 6 |

The **crossover length** on this machine (Apple M4 Pro, 24 GB) lies between N = 4096 and N = 8192 on the
Metal GPU, measured directly at N = 8192 with r <= 16. The 2048-4096 slope extrapolation predicted
N* ≈ 5k (MLX) and 13-15k (MPS); the measurement beats the MPS prediction because dense GEMM itself scales
worse than N^3 between 4096 and 8192 (local slope 3.5-3.6). Accuracy at N = 8192 was not measured: the
timing runs use random inputs, and the accuracy figures below are for N = 1024.

## Reproduce

```bash
cd results/engineering/planar-trimul   # from the repository root
uv venv --python 3.12 .venv && uv pip install --python .venv/bin/python torch numpy scipy matplotlib pytest mlx
.venv/bin/python -m pytest tests/ -q                       # 48 tests, about 2 min
.venv/bin/python experiments/exp1_spectral_audit.py        # about 2 min
.venv/bin/python experiments/exp2_accuracy_vs_rank.py      # about 15 min
for d in cpu mps mlx; do .venv/bin/python experiments/exp3_scaling_benchmark.py $d; done
for d in mlx cpu mps; do .venv/bin/python experiments/exp3_scaling_benchmark.py $d --ns=8192; done
.venv/bin/python experiments/exp4_deep_stack_stability.py  # about 25 min
.venv/bin/python experiments/make_figures.py && .venv/bin/python experiments/make_tables.py > results/tables.md
```

Raw results: `results/*.json`, run logs `results/*.log`. Every benchmark ran locally. No cloud job was started.

## Package

| file | content |
|---|---|
| `planar_trimul/planar_layout.py` | `Graph`; three orderings (`planar_2d_spectral`: shift-invert Lanczos on L_sym, coordinates D^-1/2 [v2, v3]; `linear_1d`; `random`); balanced max-variance median KD tree to leaf size b, zero-masked padding; `perm`, `inv_perm`, `leaf_boxes`, `tree_nodes`; exact `permute` / `unpermute` |
| `planar_trimul/admissibility.py` | strong admissibility max(diam) <= eta dist; mandatory edge and diagonal override; `BlockPlan` (far mask, unpadded near pairs, power-of-two degree buckets); level-by-level `tree_partition` with the override applied on every level |
| `planar_trimul/fast_jl.py` | vectorized FWHT; block SRHT, Gaussian and Rademacher sketches (`right`, `left`, `matrix`) |
| `planar_trimul/h2_trimul.py` | `H2Operator`: shared row bases U_A, U_B, shared middle basis V, r x r cores, the four terms (term 1 by (u, v) degree buckets, terms 2/3 by row buckets, term 4 as one (Mr) x (Mr) GEMM), in-place inference path, autograd path; `h2_trimul` wrapper (incoming = outgoing of transposes); `flop_model` |
| `planar_trimul/htree_trimul.py` | `HMatrix` (level-batched randomized compression, H x dense product), recursive formatted `hh_product` with QR + SVD rank-r recompression and a LAPACK `gesvd` fallback |
| `planar_trimul/mlx_kernels.py` | MLX port of `H2Operator` (fp32 / fp16; QR and the s x s eigensolve on the MLX CPU stream) and a benchmark helper |
| `planar_trimul/triton_kernels.py` | Triton kernels `near_field_kernel` (block-sparse term 1, atomic accumulation) and `far_expand_kernel` (fused U_A Core U_B^T); PyTorch reference implementations used on non-CUDA hosts |
| `planar_trimul/layer.py` | `TriangleMultiplication` (LayerNorm, gated projections, outgoing / incoming, dense / h2 / htree contraction, output LayerNorm and gate) and `TriangleStack` (residual stack, one permutation in and out) |

Hot paths contain no Python loop over the block indices u, v, k. The remaining Python loops are over
O(log M) degree buckets, over memory tiles of a batched operation, and over the O(log M) tree levels.
The exception is the formatted H x H product: it recurses over the block-cluster tree, and each visit
is one operation batched over channels (see Limitations).

## 1. Setting and notation

For one channel c, A, B in R^{N x N}. Outgoing: Y = A B^T, Y_ij = sum_k A_ik B_jk. Incoming: Y = A^T B.
A layout pads N to N_pad = M b and groups the slots into M contiguous leaves of b slots. Block (u, k) of A
is A[u, k] in R^{b x b}. A plan fixes a symmetric far set F of leaf pairs with (u, u) not in F.
N(u) = {k : (u, k) not in F} is the near list of u. d_u = |N(u)|, mean degree d̄ and maximum degree d_max.

## 2. Theorems and proofs

**Theorem 1 (permutation exactness).** For any permutation matrix P and both directions,
P (A B^T) P^T = (P A P^T)(P B P^T)^T and P (A^T B) P^T = (P A P^T)^T (P B P^T).

*Proof.* P^T P = I, so (P A P^T)(P B P^T)^T = P A P^T P B^T P^T = P A B^T P^T. The incoming case is the
same with A^T in place of A. ∎

Zero padding is exact too. Padded rows and columns are zero, so they add nothing to any sum over k. The
real block of the padded product equals the unpadded product. A stack of L gated updates commutes with P
when the padding mask multiplies a and b: LayerNorm, the linear maps and the gates act on the channel
axis only. One permutation before the stack and one after it are exact (`test_stack_permute_once_equals_original_order`, 1e-10 in float64).

**Theorem 2 (what the four-term H^2 contraction computes).** Let P_u = U_A[u] U_A[u]^T,
R_v = U_B[v] U_B[v]^T and Q_k = V[k] V[k]^T be orthogonal projectors. Define

  Ã[u, k] = A[u, k] for k in N(u),  Ã[u, k] = P_u A[u, k] Q_k for k in F(u),

and B̃ in the same way with R_v. The algorithm returns exactly Ỹ = Ã B̃^T.

*Proof.* S_A[u, k] = U_A^T A[u, k] V[k], so U_A[u] S_A[u, k] V[k]^T = P_u A[u, k] Q_k = Ã_far[u, k].
Term 2 is sum_{k in N(u)} A[u, k] V[k] S_B[v, k]^T U_B[v]^T = sum_{k in N(u)} A[u, k] (R_v B[v, k] Q_k)^T
= A_near B̃_far^T. Term 3 is symmetric. Term 4 uses Q_k^2 = Q_k:
U_A[u] (sum_k S_A[u, k] S_B[v, k]^T) U_B[v]^T = sum_k P_u A Q_k Q_k B^T R_v = Ã_far B̃_far^T.
Term 1 is A_near B_near^T. The sum of the four terms is (A_near + Ã_far)(B_near + B̃_far)^T. ∎

**Corollary 2a (full-rank recovery).** If r = b, then U, V are b x b orthogonal and P = R = Q = I.
So Ỹ = A B^T for every input, plan and sketch. This holds in exact arithmetic. Measured: max error
about 1e-13 in float64 and below 1e-4 in float32, over all 3 orderings x 3 sketches x 2 bases x 2
directions. If F is empty, only term 1 remains and it is the dense product with the k-sum reordered
(below 1e-5 in float64).

**Corollary 2b (dropping a term is detectable).** Each term is a different block-sparse product. On
generic inputs none of them vanishes, so a contraction without one cross term fails an independent
verifier. `test_each_of_the_four_terms_is_required` checks all four.

**Theorem 3 (error bound).** Let E_A = A - Ã and E_B = B - B̃ (supported on F). Then

  ||A B^T - Ỹ||_F <= ||E_A||_F ||B||_2 + ||A||_2 ||E_B||_F + ||E_A||_F ||E_B||_2.

*Proof.* A B^T - Ã B̃^T = E_A B^T + A E_B^T - E_A E_B^T. Use ||X Z||_F <= ||X||_F ||Z||_2. ∎

The projection errors split into a row part and a column part. For X = A[u, k],
X - P X Q = (I - P) X + P X (I - Q). The two pieces are Frobenius-orthogonal, so

  ||E_A||_F^2 <= sum_u ||(I - P_u) A_F[u, :]||_F^2 + sum_k ||A_F[:, k] (I - Q_k)||_F^2.

Here A_F[u, :] is the far block row of u, and A_F[:, k] is the far block column of k. V[k] is shared
by A and B, so the column parts of A and B together equal ||X_k (I - Q_k)||_F^2 with X_k = [A_F[:, k]; B_F[:, k]].

**Theorem 4 (randomized bases).** Let X have singular values σ_1 >= σ_2 >= ..., and let
τ_r(X)^2 = sum_{j > r} σ_j^2. Draw a Gaussian Ω with s = r + p columns, p >= 2, and set Q = orth(X Ω).
Let U_r be the top-r left singular vectors of Q Q^T X. Then

  E ||X - U_r U_r^T X||_F^2 <= (2 + r / (p - 1)) τ_r(X)^2.

*Proof.* ||X - U_r U_r^T X||^2 = ||(I - QQ^T) X||^2 + ||QQ^T X - [QQ^T X]_r||^2. The first term is at
most (1 + r/(p - 1)) τ_r(X)^2 in expectation (Halko, Martinsson and Tropp 2011, Thm 10.5). The second is
τ_r(QQ^T X)^2 <= τ_r(X)^2, because σ_j(QQ^T X) <= σ_j(X). ∎

So with p = 4, E||E_A||_F^2 + E||E_B||_F^2 <= (2 + r/3) [sum_u τ_r(A_F[u, :])^2 + sum_v τ_r(B_F[v, :])^2
+ sum_k τ_r(X_k)^2]. Theorem 3 turns this into the bound on the triangle product. q power iterations
replace σ_j by σ_j^{2q+1} inside the range error (HMT Cor. 10.10); one iteration gave 3-5x lower error in
EXP 2. For SRHT the proven guarantees need s ≳ (r + log N) log r columns (Tropp 2011). At s = r + 4 the
SRHT is covered only empirically here: its error matched Gaussian and Rademacher within ±30%.

**Theorem 5 (cost of the flat scheme, per channel).** Leading-order multiply-adds:

| stage | cost |
|---|---|
| far masks, 4 sketches, 3 bases (QR, rotation) | O(N^2 s) |
| cores S_A, S_B | O(N^2 r) |
| term 1, near x near | 2 b^3 sum_k d_k^2 <= 2 N b^2 d_max^2 |
| terms 2 and 3 | O(N^2 d̄ r) |
| term 4 core product | 2 (M r)^3 = 2 N^3 (r / b)^3, plus O(N^2 r) expansion |

*Proof.* Term 1 is one GEMM of depth |N(u) ∩ N(v)| b for each pair, and sum_{u,v} |N(u) ∩ N(v)| = sum_k d_k^2.
Term 2 is, for each u, a (b x d_u r)(d_u r x N) GEMM, and sum_u d_u b r N = N^2 d̄ r. The rest is direct. ∎

Consequences:
1. With fixed b the scheme is still cubic. The constant is (r/b)^3, which is 1/512 at r = 8, b = 64.
   The quadratic terms dominate until N ≈ (s + d̄ r) b^3 / r^3. That is about 4 x 10^4 at r = 8, b = 64,
   d̄ = 9. Every measured N is in the quadratic regime. The measured slopes are 1.8-2.0 over 512-4096 and
   2.0-2.2 over 2048-4096.
2. With b = Θ(√N) and bounded degree, the cost is O(N^2 (s + d̄ r + d_max^2)).
3. Any method that reads dense A, B and writes dense Y costs Ω(N^2) per channel. Within constants,
   item 2 is optimal for dense input and output. "O(N r^2 log N)" is impossible when Y must be dense.

**Theorem 6 (hierarchical tree).** Let C_sp be the sparsity constant: the maximum number of blocks in one
block row on any level. Let L = log2 M.
(a) H-matrix times dense (`HMatrix.matmul_dense`, used by `htree_trimul`) costs
O(C_sp N^2 (r L + b)) per channel, plus O(N^2 r) to compress A from dense input.
(b) The formatted product H x H -> H (`hh_product`) with rank-r truncation of every admissible output
block costs O(C_sp^2 r^2 N L^2). This is the standard bound (Grasedyck and Hackbusch 2003; Hackbusch 2015,
ch. 7). It is the only setting in which an N polylog(N) triangle contraction exists, and it requires
inputs and output in H format.

*Proof sketch of (a).* On level l there are at most C_sp 2^l admissible blocks of size n_l = N / 2^l.
Each one costs 2 n_l r N for W^T X and U (W^T X). That is O(C_sp r N^2) per level and O(C_sp r N^2 L)
over all levels. The leaf near field costs C_sp M b^2 N = C_sp b N^2. ∎

The bounds hold only while C_sp stays bounded. That is true for quasi-uniform point sets in R^2, such as
the grid and the Delaunay family. It is not true for the 2D spectral embedding of the outerplanar
family A. There C_sp grows from 13 to 66 to 212 for N = 1024, 4096, 16384 (eta = 1, b = 32). Fiedler
coordinates of a chain-like graph crowd vertices near the curve ends, so the balanced KD tree makes
cells of very different sizes.

## 3. Benchmark data

**Graph families** (`experiments/graph_families.py`):
- A: backbone chain plus random non-crossing stems, outerplanar, with arcs spanning up to N.
- B: A plus one or two crossing stems between distant loops (genus 1 / 2).
- C: the 2D grid (row-major index) and a random Delaunay triangulation (x-sorted index).

**Pair channels:**
- heat: exp(-d_G / tau), tau ~ U(1, 16), on hop distance.
- Yukawa: exp(-kappa r) / (r + 0.05), on a 3D classical-MDS embedding of d_G.
- attention: row softmax of a rank-8 smooth logit minus d_G / tau.
- Every channel adds i.i.d. noise at 1e-3 of its scale, which sets an energy floor of about 1e-6.

Caveat: the heat kernel on hop distance is almost exactly separable across cut vertices of a tree-like
graph, so it is an easy case. Yukawa on the 3D embedding is the hardest generator here.

## 4. EXP 1: spectral audit (`figures/singular_value_decay.png`)

The fair comparison uses the same block set for every ordering: all leaf pairs with |u - v| > 1
(N = 1024, b = 64).

- **Random order is worst in every family and every kernel.** At rank 16 it misses 5e-3 to 9e-2 of
  the energy for heat and 5e-2 to 8e-2 for Yukawa, against at most 1e-3 for the other two orders. Under the edge
  override it has no admissible far block at all (far fraction 0.000 everywhere), so it compresses
  nothing. This is the expected falsifier outcome.
- **2D spectral vs 1D index.**
  - Yukawa: 2D misses 6-140x less energy at rank 16 in all five families (family A: 5e-6 vs 7e-4).
  - Heat: 2D is far better on the grid and Delaunay families (6e-7 vs 8e-4 on the grid). 1D is
    marginally better on A and B, where both are below 6e-6, i.e. at the noise floor.
  - Attention: tied at the noise floor (all at or below 1.3e-6).
- **The 2D order admits fewer far blocks at the same eta** (A 0.695 vs 0.773, grid 0.359 vs 0.820,
  Delaunay 0.320 vs 0.648). 1D boxes are intervals and every non-adjacent pair is admissible; 2D boxes
  are fat and touch more neighbours.
- **The shared far-row basis** (one U per block row, as H^2 uses) costs little over per-block SVD
  on the same far blocks: family A heat, 2D, 1-E8 is 7.3e-5 for the row basis vs 5.6e-5 per block.

## 5. EXP 2: contraction error (`figures/error_vs_rank.png`)

N = 1024, 12 mixed channels, float64 reference; full tables in the appendix. Relative Frobenius error
at b = 64, eta = 1:

| family | ordering | far | r = 4 | r = 8 | r = 16 |
|---|---|---|---|---|---|
| A | 2D spectral | 0.695 | 2.6e-3 | 7.3e-4 | 3.5e-4 |
| A | 1D index | 0.773 | 1.5e-2 | 4.7e-3 | 1.1e-3 |
| B (genus 1) | 2D spectral | 0.617 | 2.2e-3 | 5.6e-4 | 3.3e-4 |
| B (genus 1) | 1D index | 0.766 | 3.8e-2 | 6.2e-3 | 1.1e-3 |
| C (Delaunay) | 2D spectral | 0.320 | 5.0e-3 | 1.7e-3 | 6.6e-4 |
| C (Delaunay) | 1D index | 0.648 | 3.3e-2 | 1.6e-2 | 6.4e-3 |

At **matched compression** the 2D order wins in every family. Over all (b, eta) settings with at least
60% far blocks, at r = 8, the best 2D errors are 6.2e-4 / 5.3e-4 / 4.0e-3 at 79% / 73% / 69% far. The
best 1D errors are 1.1e-3 / 2.3e-3 / 1.1e-2 at 67% / 66% / 61% far.

Other findings:
- The relative spectral-norm error is within 1-4x of the Frobenius error for r >= 8.
- At r = 2 the spectral error reaches 0.1-0.2: rank 2 is too low for these channels.
- One power iteration lowers the error 4-10x at r = 8 and 16 (e.g. family A, r = 8: 7.3e-4 to 1.8e-4).
- Gaussian, Rademacher and block-SRHT sketches agree within ±30%.
- The SVD-truncated basis beats taking the first r QR directions by 1.3-7x, most at small r.
- The hierarchical tree (b = 32, so not directly comparable) reaches 6e-5 (A_H B^T) and 9e-5 (H x H)
  at r = 8 on family A. H x H is 1.4-17x less accurate than A_H B^T (worst at r = 2) because of
  the extra recompression of the output.
- Admissibility: a larger eta compresses more and costs accuracy. Family A is insensitive
  (7.0e-4 to 8.4e-4 for eta 0.8 to 2.0 at b = 64). Delaunay is sensitive (1.1e-3 to 4.0e-3).

**FLOPs are not time.** At N = 1024, r = 8, the flat scheme needs 0.28x the dense FLOPs (family A),
yet it is 7x slower on CPU. Dense batched GEMM runs near peak (2.9 TFLOP/s on CPU through Accelerate,
4.8 TFLOP/s through MPS). The H^2 path is dominated by gathers, small GEMMs and memory traffic.

## 6. EXP 3: latency and memory (`figures/speedup_and_vram.png`)

Setup:
- C_h = 128, b = 64, family A plan, eta = 1, random inputs already in leaf order.
- Median of 10 runs after 3 warm-ups, per channel chunk, scaled to 128 channels. Chunks: 128 channels
  up to N = 512, then 32 / 16 / 4 (CPU, MPS) or 32 / 8 / 2 (MLX) at N = 1024 / 2048 / 4096, and 1
  channel at N = 8192.
- Working memory is the peak of live tensors created by the call (PyTorch dispatch tracker; MLX peak
  memory), excluding the inputs.

Seconds for C_h = 128:

| N | CPU dense | CPU h2 r=8 | MPS dense | MPS h2 r=8 | MLX dense fp32 | MLX h2 r=8 | MLX h2 r=16 |
|---|---|---|---|---|---|---|---|
| 1024 | 0.10 | 0.72 | 0.06 | 0.73 | 0.05 | 0.33 | 0.42 |
| 2048 | 0.66 | 2.99 | 0.56 | 3.17 | 0.43 | 1.27 | 1.61 |
| 4096 | 6.18 | 13.0 | 4.29 | 13.4 | 4.36 | 5.50 | 6.76 |
| 8192 | 137 (noisy) | 127 (noisy) | 51.4 | 44.8 | 49.5 | **27.4** | **33.3** |

Log-log slopes, 512-4096:
- dense: 2.87 (CPU), 3.03 (MPS), 3.10 (MLX)
- h2 r = 8: 1.94, 1.98, 1.89
- htree r = 16: 2.20 (CPU), 2.50 (MPS); its sparsity constant grows from 8 to 35 on family A

Notes:
- In the CPU 8192 runs, the h2 r = 16 interquartile range was 69-127 s and the dense time jumped 22x
  from 4096. The CPU point is not interpreted.
- MLX fp16: dense 35.1 s vs h2 33.9 s at 8192 (1.04x).
- Working memory at 4096 (MB per channel): dense 64, h2 431-571, htree 683.

**Where PlanarTriMul wins and where it does not:**
1. On this hardware it never wins for N <= 4096: dense GEMM is 1.3-3.1x faster.
2. On the Apple GPU it wins at N = 8192 with r <= 16 (MLX 1.5-1.8x, MPS 1.15x at r = 8). That is the
   regime of long RNA, large complexes and crops of 8k tokens.
3. It never wins on memory. To save memory, the output would have to stay in compressed form across
   blocks, which the H x H path allows but this report does not benchmark end to end.

## 7. EXP 4: 48-block stability (`figures/deep_stack_stability.png`)

Forward run: N = 512, C_z = C_h = 128, family A, b = 32, far fraction 0.609, 48 alternating
outgoing / incoming gated residual blocks with random weights.

| schedule | drift after block 1 | after 12 | after 24 | after 48 | worst local contraction error |
|---|---|---|---|---|---|
| r = 4 | 9.5e-3 | 2.7e-2 | 3.2e-2 | 3.4e-2 | 2.0e-2 |
| r = 8 | 5.5e-3 | 1.5e-2 | 1.8e-2 | 1.9e-2 | 1.1e-2 |
| r = 16 | 2.3e-3 | 5.6e-3 | 6.6e-3 | **7.0e-3** | 4.7e-3 |
| r = 32 = b (exact control) | 2.2e-7 | 5.6e-7 | 6.3e-7 | 7.1e-7 | 4.4e-7 |
| adaptive (local < 2e-3) | 2.2e-7 | 1.7e-3 | 2.1e-3 | **2.4e-3** | below 2e-3 by construction |

- The drift grows sub-linearly and saturates. The residual stream and the output LayerNorm damp
  contraction errors, so they do not compound.
- The adaptive schedule chose r = 32 for blocks 0 and 2, r = 8 for 10 blocks and r = 16 for the other 36.
  No block needed the dense fallback.
- The < 1% target holds for uniform r = 16 and for the adaptive schedule. It fails for r <= 8.

Gradient run: N = 256, C = 32, depth 48, r = 16, activation checkpointing.
- Every gradient is finite.
- The per-block weight-gradient norm ratio h2 / dense lies in [0.99999, 1.00004].
- The largest 1 - cosine is 2.4e-7. Cosine deviation is second order in the error.
- 40 Adam steps reach a loss of 0.6387 (H^2) vs 0.6308 (dense), from 2.7815.
- The H^2-trained weights evaluated with the exact dense contraction give 0.6270.
- So training through the approximation transfers to the exact model without degradation.

## 8. Limitations and deviations from the build directive

1. **Triton kernels were not executed.** Triton has no macOS build and no CUDA device was used. The
   kernels are written and documented, and their PyTorch reference semantics are tested against the
   H^2 terms. The optional <= $2 GPU benchmark was not started.
2. **"True O(N r^2 log N)"** holds only for the formatted H x H product (H inputs, H output). With dense
   pair tensors in and out, every method is Omega(N^2 C), and the measured end-to-end slopes are about 2.
   The H x H operation count grew with slope 1.98 over N = 256-4096 on the grid (1.77 between 1024 and
   4096). This matches C_sp^2 r^2 N log^2 N with C_sp rising from 12 to 19.
3. **The flat scheme with fixed b is asymptotically cubic** through its (r/b)^3 core term. With
   b = Θ(√N) it becomes O(N^2) (Thm 5). The benchmarks use fixed b = 64.
4. **The sparsity constant depends on the embedding.** For family A, the 2D spectral embedding makes
   C_sp and the maximum near degree grow with N (max degree 8 to 35 for N = 512 to 4096). The
   hierarchical wall-clock slope on family A therefore exceeds 2.2 at the top of the range (2.46 for
   2048-4096). The slope test for the tree uses the grid family, where C_sp is nearly bounded.
   An embedding with bounded C_sp for outerplanar graphs (for example nested dissection along
   separators) is the natural next step.
5. **The H x H product recurses in Python** over the block-cluster tree. Each visit is batched over
   channels, but the per-call overhead dominates at small N. Its tested slope is an operation count,
   not wall-clock time.
6. **SVD-basis gradients** treat the r x r rotation inside the sketch range as constant when r < s.
   The QR basis, and the SVD basis at r = s, are exact and pass `gradcheck`. EXP 4 shows the
   approximation is harmless in practice.
7. **MLX** runs QR and the small eigensolve on its CPU stream, because MLX has no GPU factorizations.
   The MLX timings include those transfers.
8. **Synthetic data only.** The channels are smooth kernels plus 1e-3 noise. Real Pairformer
   activations may be less compressible; the zero-shot error must be measured per layer before
   deployment, which is the reason for the adaptive-rank schedule.
9. **Memory budget.** Peak local memory stayed below 12 GB through channel chunking. The largest single
   working set was about 3.9 GB plus 0.5 GB of inputs (MLX, N = 8192, r = 32, one channel).

## Appendix: full tables

### EXP 1 spectral audit (N = 1024, b = 64): 1 - E_r (energy missed), far fraction

| family | kind | ordering | far frac | off-diag 1-E4 | 1-E8 | 1-E16 | far-row 1-E8 | far-row 1-E16 |
|---|---|---|---|---|---|---|---|---|
| A_outerplanar | heat | planar_2d_spectral | 0.695 | 4.7e-04 | 9.8e-06 | 5.9e-06 | 7.3e-05 | 5.8e-05 |
| A_outerplanar | heat | linear_1d | 0.773 | 1.1e-03 | 6.1e-05 | 2.6e-06 | 1.6e-05 | 1.2e-05 |
| A_outerplanar | heat | random | 0.000 | 4.9e-01 | 2.8e-01 | 8.8e-02 | - | - |
| A_outerplanar | yukawa | planar_2d_spectral | 0.695 | 3.1e-04 | 1.6e-05 | 5.1e-06 | 2.7e-05 | 2.2e-05 |
| A_outerplanar | yukawa | linear_1d | 0.773 | 2.4e-02 | 5.2e-03 | 7.0e-04 | 1.3e-03 | 6.3e-05 |
| A_outerplanar | yukawa | random | 0.000 | 3.7e-01 | 1.8e-01 | 5.3e-02 | - | - |
| A_outerplanar | attn | planar_2d_spectral | 0.695 | 5.5e-06 | 9.4e-07 | 5.5e-07 | 1.4e-06 | 9.9e-07 |
| A_outerplanar | attn | linear_1d | 0.773 | 8.7e-06 | 9.3e-07 | 5.0e-07 | 2.4e-06 | 9.0e-07 |
| A_outerplanar | attn | random | 0.000 | 1.1e-02 | 4.8e-03 | 7.5e-04 | - | - |
| B_genus1 | heat | planar_2d_spectral | 0.617 | 7.6e-04 | 5.5e-06 | 3.3e-06 | 6.8e-05 | 5.4e-05 |
| B_genus1 | heat | linear_1d | 0.766 | 1.2e-03 | 6.4e-05 | 1.9e-06 | 1.9e-05 | 7.9e-06 |
| B_genus1 | heat | random | 0.000 | 4.6e-01 | 2.6e-01 | 8.3e-02 | - | - |
| B_genus1 | yukawa | planar_2d_spectral | 0.617 | 1.9e-03 | 1.2e-04 | 3.6e-06 | 3.8e-05 | 3.0e-05 |
| B_genus1 | yukawa | linear_1d | 0.766 | 1.3e-02 | 2.4e-03 | 2.8e-04 | 1.2e-03 | 5.1e-05 |
| B_genus1 | yukawa | random | 0.000 | 3.6e-01 | 1.8e-01 | 5.2e-02 | - | - |
| B_genus1 | attn | planar_2d_spectral | 0.617 | 1.7e-05 | 1.2e-06 | 5.1e-07 | 1.9e-06 | 1.2e-06 |
| B_genus1 | attn | linear_1d | 0.766 | 1.5e-05 | 1.0e-06 | 4.9e-07 | 5.0e-06 | 8.6e-07 |
| B_genus1 | attn | random | 0.000 | 9.9e-03 | 4.1e-03 | 6.7e-04 | - | - |
| B_genus2 | heat | planar_2d_spectral | 0.578 | 4.5e-04 | 1.2e-05 | 2.5e-06 | 5.3e-05 | 4.2e-05 |
| B_genus2 | heat | linear_1d | 0.758 | 1.1e-03 | 5.4e-05 | 1.7e-06 | 3.0e-05 | 6.5e-06 |
| B_genus2 | heat | random | 0.000 | 4.5e-01 | 2.5e-01 | 7.9e-02 | - | - |
| B_genus2 | yukawa | planar_2d_spectral | 0.578 | 2.3e-03 | 1.2e-04 | 2.1e-06 | 4.3e-05 | 3.4e-05 |
| B_genus2 | yukawa | linear_1d | 0.758 | 6.0e-03 | 7.4e-04 | 2.2e-05 | 4.8e-04 | 1.3e-05 |
| B_genus2 | yukawa | random | 0.000 | 3.7e-01 | 1.9e-01 | 5.9e-02 | - | - |
| B_genus2 | attn | planar_2d_spectral | 0.578 | 1.5e-05 | 1.1e-06 | 5.6e-07 | 1.6e-06 | 1.2e-06 |
| B_genus2 | attn | linear_1d | 0.758 | 1.6e-05 | 1.0e-06 | 4.9e-07 | 5.6e-06 | 8.6e-07 |
| B_genus2 | attn | random | 0.000 | 8.7e-03 | 3.6e-03 | 5.8e-04 | - | - |
| C_grid | heat | planar_2d_spectral | 0.359 | 1.1e-03 | 7.8e-05 | 5.7e-07 | 2.7e-04 | 1.8e-05 |
| C_grid | heat | linear_1d | 0.820 | 2.3e-02 | 4.2e-03 | 8.0e-04 | 6.9e-03 | 1.6e-03 |
| C_grid | heat | random | 0.000 | 2.0e-01 | 8.6e-02 | 2.5e-02 | - | - |
| C_grid | yukawa | planar_2d_spectral | 0.359 | 1.7e-03 | 5.9e-05 | 2.0e-06 | 7.6e-05 | 5.8e-05 |
| C_grid | yukawa | linear_1d | 0.820 | 2.0e-02 | 8.4e-04 | 1.2e-05 | 6.4e-03 | 3.7e-04 |
| C_grid | yukawa | random | 0.000 | 4.0e-01 | 2.3e-01 | 7.8e-02 | - | - |
| C_grid | attn | planar_2d_spectral | 0.359 | 4.5e-05 | 2.2e-06 | 5.6e-07 | 4.5e-06 | 1.4e-06 |
| C_grid | attn | linear_1d | 0.820 | 1.2e-04 | 6.0e-06 | 6.3e-07 | 3.5e-04 | 1.2e-05 |
| C_grid | attn | random | 0.000 | 9.0e-04 | 1.5e-04 | 1.0e-05 | - | - |
| C_delaunay | heat | planar_2d_spectral | 0.320 | 5.0e-04 | 1.2e-04 | 1.5e-05 | 7.9e-05 | 1.9e-05 |
| C_delaunay | heat | linear_1d | 0.648 | 2.4e-03 | 3.7e-04 | 9.5e-05 | 8.9e-04 | 2.3e-04 |
| C_delaunay | heat | random | 0.000 | 4.9e-02 | 1.8e-02 | 4.7e-03 | - | - |
| C_delaunay | yukawa | planar_2d_spectral | 0.320 | 1.6e-02 | 1.5e-03 | 2.9e-05 | 4.7e-05 | 1.2e-05 |
| C_delaunay | yukawa | linear_1d | 0.648 | 4.9e-02 | 6.5e-03 | 2.3e-04 | 1.0e-02 | 1.0e-03 |
| C_delaunay | yukawa | random | 0.000 | 3.7e-01 | 1.9e-01 | 6.3e-02 | - | - |
| C_delaunay | attn | planar_2d_spectral | 0.320 | 2.5e-04 | 1.4e-05 | 8.1e-07 | 1.0e-04 | 4.9e-06 |
| C_delaunay | attn | linear_1d | 0.648 | 4.5e-04 | 3.1e-05 | 1.2e-06 | 7.9e-04 | 4.4e-05 |
| C_delaunay | attn | random | 0.000 | 3.8e-03 | 7.1e-04 | 5.3e-05 | - | - |

### EXP 2 relative Frobenius error (spectral in brackets), b = 64, eta = 1

| family | ordering | far frac | flop ratio r=8 | r=2 | r=4 | r=8 | r=16 | r=32 |
|---|---|---|---|---|---|---|---|---|
| A_outerplanar | planar_2d_spectral | 0.695 | 0.281 | 4.7e-02 [1.7e-01] | 2.6e-03 [8.8e-03] | 7.3e-04 [1.1e-03] | 3.5e-04 [4.6e-04] | 2.0e-04 [2.8e-04] |
| A_outerplanar | linear_1d | 0.773 | 0.219 | 9.0e-02 [1.5e-01] | 1.5e-02 [1.8e-02] | 4.7e-03 [5.5e-03] | 1.1e-03 [1.4e-03] | 2.8e-04 [2.6e-04] |
| A_outerplanar | random | 0.000 | 1.373 | exact (no far field) | exact (no far field) | exact (no far field) | exact (no far field) | exact (no far field) |
| B_genus1 | planar_2d_spectral | 0.617 | 0.356 | 4.2e-02 [1.6e-01] | 2.2e-03 [6.8e-03] | 5.6e-04 [7.8e-04] | 3.3e-04 [3.0e-04] | 1.8e-04 [1.8e-04] |
| B_genus1 | linear_1d | 0.766 | 0.225 | 1.3e-01 [2.1e-01] | 3.8e-02 [1.4e-01] | 6.2e-03 [7.4e-03] | 1.1e-03 [1.2e-03] | 2.9e-04 [2.9e-04] |
| B_genus1 | random | 0.000 | 1.373 | exact (no far field) | exact (no far field) | exact (no far field) | exact (no far field) | exact (no far field) |
| C_delaunay | planar_2d_spectral | 0.320 | 0.750 | 1.1e-02 [1.1e-01] | 5.0e-03 [2.0e-02] | 1.7e-03 [6.0e-03] | 6.6e-04 [7.7e-04] | 1.7e-04 [2.6e-04] |
| C_delaunay | linear_1d | 0.648 | 0.324 | 7.2e-02 [1.9e-01] | 3.3e-02 [7.6e-02] | 1.6e-02 [3.3e-02] | 6.4e-03 [9.3e-03] | 2.3e-03 [2.3e-03] |
| C_delaunay | random | 0.000 | 1.373 | exact (no far field) | exact (no far field) | exact (no far field) | exact (no far field) | exact (no far field) |

**Admissibility and block size (2D spectral, r = 8)**

| family | b | eta | far frac | rel Fro | flop ratio |
|---|---|---|---|---|---|
| A_outerplanar | 32 | 0.8 | 0.791 | 6.2e-04 | 0.276 |
| A_outerplanar | 32 | 1.0 | 0.824 | 7.2e-04 | 0.247 |
| A_outerplanar | 32 | 1.5 | 0.852 | 8.3e-04 | 0.224 |
| A_outerplanar | 32 | 2.0 | 0.861 | 8.6e-04 | 0.216 |
| A_outerplanar | 64 | 0.8 | 0.648 | 7.0e-04 | 0.324 |
| A_outerplanar | 64 | 1.0 | 0.695 | 7.3e-04 | 0.281 |
| A_outerplanar | 64 | 1.5 | 0.734 | 8.0e-04 | 0.249 |
| A_outerplanar | 64 | 2.0 | 0.758 | 8.4e-04 | 0.230 |
| B_genus1 | 32 | 0.8 | 0.729 | 5.3e-04 | 0.339 |
| B_genus1 | 32 | 1.0 | 0.750 | 6.1e-04 | 0.316 |
| B_genus1 | 32 | 1.5 | 0.783 | 6.9e-04 | 0.284 |
| B_genus1 | 32 | 2.0 | 0.805 | 9.1e-04 | 0.264 |
| B_genus1 | 64 | 0.8 | 0.594 | 5.1e-04 | 0.380 |
| B_genus1 | 64 | 1.0 | 0.617 | 5.6e-04 | 0.356 |
| B_genus1 | 64 | 1.5 | 0.641 | 6.6e-04 | 0.332 |
| B_genus1 | 64 | 2.0 | 0.664 | 7.8e-04 | 0.310 |
| C_delaunay | 32 | 0.8 | 0.496 | 1.9e-03 | 0.639 |
| C_delaunay | 32 | 1.0 | 0.580 | 2.7e-03 | 0.518 |
| C_delaunay | 32 | 1.5 | 0.688 | 4.0e-03 | 0.384 |
| C_delaunay | 32 | 2.0 | 0.746 | 5.2e-03 | 0.320 |
| C_delaunay | 64 | 0.8 | 0.281 | 1.1e-03 | 0.815 |
| C_delaunay | 64 | 1.0 | 0.320 | 1.7e-03 | 0.750 |
| C_delaunay | 64 | 1.5 | 0.523 | 3.4e-03 | 0.461 |
| C_delaunay | 64 | 2.0 | 0.570 | 4.0e-03 | 0.406 |

**Matched compression: lowest error at r = 8 among (b, eta) settings with far fraction >= 0.6**

| family | ordering | best rel Fro | its far frac | (b, eta) |
|---|---|---|---|---|
| A_outerplanar | planar_2d_spectral | 6.2e-04 | 0.791 | (32, 0.8) |
| A_outerplanar | linear_1d | 1.1e-03 | 0.672 | (64, 0.8) |
| B_genus1 | planar_2d_spectral | 5.3e-04 | 0.729 | (32, 0.8) |
| B_genus1 | linear_1d | 2.3e-03 | 0.664 | (64, 0.8) |
| C_delaunay | planar_2d_spectral | 4.0e-03 | 0.688 | (32, 1.5) |
| C_delaunay | linear_1d | 1.1e-02 | 0.609 | (64, 0.8) |

**Sketch / basis variants (2D spectral, b = 64, eta = 1), rel Fro**

| family | r | sketch | basis=svd q=0 | svd q=1 | qr q=0 | qr q=1 |
|---|---|---|---|---|---|---|
| A_outerplanar | 4 | gaussian | 2.6e-03 | 1.8e-03 | 1.8e-02 | 3.4e-03 |
| A_outerplanar | 4 | rademacher | 2.4e-03 | 2.2e-03 | 2.0e-02 | 3.7e-03 |
| A_outerplanar | 4 | srht | 2.4e-03 | 2.0e-03 | 1.4e-02 | 3.5e-03 |
| A_outerplanar | 8 | gaussian | 7.3e-04 | 1.8e-04 | 1.6e-03 | 3.7e-04 |
| A_outerplanar | 8 | rademacher | 6.1e-04 | 1.6e-04 | 1.9e-03 | 3.3e-04 |
| A_outerplanar | 8 | srht | 6.2e-04 | 1.7e-04 | 1.4e-03 | 5.3e-04 |
| A_outerplanar | 16 | gaussian | 3.5e-04 | 8.3e-05 | 4.5e-04 | 9.4e-05 |
| A_outerplanar | 16 | rademacher | 3.7e-04 | 8.2e-05 | 4.5e-04 | 9.1e-05 |
| A_outerplanar | 16 | srht | 3.5e-04 | 8.1e-05 | 4.2e-04 | 8.5e-05 |
| B_genus1 | 4 | gaussian | 2.2e-03 | 1.4e-03 | 1.5e-02 | 5.5e-03 |
| B_genus1 | 4 | rademacher | 1.6e-03 | 1.4e-03 | 1.7e-02 | 4.3e-03 |
| B_genus1 | 4 | srht | 1.8e-03 | 1.3e-03 | 1.8e-02 | 3.1e-03 |
| B_genus1 | 8 | gaussian | 5.6e-04 | 1.2e-04 | 1.2e-03 | 2.3e-04 |
| B_genus1 | 8 | rademacher | 5.6e-04 | 1.2e-04 | 1.2e-03 | 2.3e-04 |
| B_genus1 | 8 | srht | 5.5e-04 | 1.2e-04 | 1.2e-03 | 2.4e-04 |
| B_genus1 | 16 | gaussian | 3.3e-04 | 6.9e-05 | 4.0e-04 | 6.9e-05 |
| B_genus1 | 16 | rademacher | 3.3e-04 | 6.9e-05 | 4.1e-04 | 7.0e-05 |
| B_genus1 | 16 | srht | 3.2e-04 | 6.8e-05 | 3.9e-04 | 7.3e-05 |
| C_delaunay | 4 | gaussian | 5.0e-03 | 1.6e-03 | 1.5e-02 | 4.4e-03 |
| C_delaunay | 4 | rademacher | 3.7e-03 | 1.6e-03 | 1.2e-02 | 5.0e-03 |
| C_delaunay | 4 | srht | 3.6e-03 | 1.6e-03 | 1.5e-02 | 3.3e-03 |
| C_delaunay | 8 | gaussian | 1.7e-03 | 3.2e-04 | 3.3e-03 | 4.9e-04 |
| C_delaunay | 8 | rademacher | 1.3e-03 | 3.3e-04 | 2.9e-03 | 5.2e-04 |
| C_delaunay | 8 | srht | 1.9e-03 | 3.3e-04 | 3.3e-03 | 5.1e-04 |
| C_delaunay | 16 | gaussian | 6.6e-04 | 6.6e-05 | 9.5e-04 | 8.9e-05 |
| C_delaunay | 16 | rademacher | 6.8e-04 | 6.6e-05 | 9.2e-04 | 7.2e-05 |
| C_delaunay | 16 | srht | 7.8e-04 | 6.8e-05 | 1.2e-03 | 9.4e-05 |

**Hierarchical tree (b = 32, eta = 1), rel Fro**

| family | ordering | mode | blocks | C_sp | r=2 | r=4 | r=8 | r=16 | r=32 |
|---|---|---|---|---|---|---|---|---|---|
| A_outerplanar | planar_2d_spectral | htree_h_dense | 412 | 13 | 3.0e-03 | 8.3e-05 | 6.1e-05 | 5.1e-05 | 3.6e-05 |
| A_outerplanar | planar_2d_spectral | htree_hh | 412 | 13 | 1.0e-02 | 3.0e-04 | 8.5e-05 | 7.1e-05 | 5.0e-05 |
| A_outerplanar | linear_1d | htree_h_dense | 316 | 9 | 9.2e-03 | 2.1e-03 | 3.8e-04 | 8.9e-05 | 4.2e-05 |
| A_outerplanar | linear_1d | htree_hh | 316 | 9 | 3.8e-02 | 4.3e-03 | 6.9e-04 | 1.3e-04 | 6.0e-05 |
| B_genus1 | planar_2d_spectral | htree_h_dense | 472 | 32 | 1.1e-03 | 9.3e-05 | 5.8e-05 | 4.9e-05 | 3.7e-05 |
| B_genus1 | planar_2d_spectral | htree_hh | 472 | 32 | 1.9e-02 | 7.0e-04 | 8.2e-05 | 6.8e-05 | 5.1e-05 |
| B_genus1 | linear_1d | htree_h_dense | 328 | 9 | 1.0e-02 | 2.0e-03 | 3.7e-04 | 7.8e-05 | 4.0e-05 |
| B_genus1 | linear_1d | htree_hh | 328 | 9 | 5.3e-02 | 4.8e-03 | 6.5e-04 | 1.2e-04 | 5.7e-05 |
| C_delaunay | planar_2d_spectral | htree_h_dense | 772 | 27 | 1.2e-03 | 1.2e-04 | 2.0e-05 | 6.3e-06 | 2.9e-06 |
| C_delaunay | planar_2d_spectral | htree_hh | 772 | 27 | 4.2e-03 | 4.7e-04 | 7.7e-05 | 1.5e-05 | 4.5e-06 |
| C_delaunay | linear_1d | htree_h_dense | 436 | 14 | 2.3e-02 | 3.1e-03 | 4.9e-04 | 9.7e-05 | 2.4e-05 |
| C_delaunay | linear_1d | htree_hh | 436 | 14 | 4.3e-02 | 7.1e-03 | 1.3e-03 | 2.0e-04 | 4.0e-05 |

### EXP 3 latency (ms, C_h = 128) and working memory

**CPU**

| method | N=128 | N=256 | N=512 | N=1024 | N=2048 | N=4096 | N=8192 | slope 512-4096 | slope 2048-4096 |
|---|---|---|---|---|---|---|---|---|---|
| dense | 0.8 | 4.1 | 15.2 | 103.6 | 658.5 | 6,182.5 | 136,967.6 | 2.87 | 3.23 |
| h2 r=8 | 2.9 (0.27x) | 66.0 (0.06x) | 236.1 (0.06x) | 716.3 (0.14x) | 2,986.2 (0.22x) | 13,024.6 (0.47x) | 127,005.8 (1.08x) | 1.94 | 2.12 |
| h2 r=16 | 3.1 (0.26x) | 87.3 (0.05x) | 305.1 (0.05x) | 888.9 (0.12x) | 3,651.9 (0.18x) | 16,312.8 (0.38x) | 76,519.6 (1.79x) | 1.93 | 2.16 |
| h2 r=32 | 3.2 (0.25x) | 171.6 (0.02x) | 509.0 (0.03x) | 1,436.1 (0.07x) | 5,529.1 (0.12x) | 22,011.9 (0.28x) | 127,851.4 (1.07x) | 1.82 | 1.99 |
| htree r=16 | 2.2 (0.35x) | 43.9 (0.09x) | 310.5 (0.05x) | 1,364.8 (0.08x) | 5,645.5 (0.12x) | 31,062.8 (0.20x) | 299,450.7 (0.46x) | 2.20 | 2.46 |

(x) = dense time / method time; > 1 means faster than dense.

| method | N=128 | N=256 | N=512 | N=1024 | N=2048 | N=4096 | N=8192 |
|---|---|---|---|---|---|---|---|
| dense MB/ch | 0.1 | 0.2 | 1.0 | 4.0 | 16.0 | 64.0 | 256.0 |
| h2 r=8 MB/ch | 0.4 | 2.6 | 8.7 | 25.7 | 101.7 | 431.1 | 1383.8 |
| h2 r=16 MB/ch | 0.4 | 2.7 | 8.8 | 26.2 | 103.4 | 454.2 | 1880.6 |
| h2 r=32 MB/ch | 0.4 | 2.8 | 9.3 | 30.1 | 119.5 | 571.1 | 2149.6 |
| htree r=16 MB/ch | 0.4 | 2.2 | 11.8 | 49.2 | 246.0 | 683.0 | 3060.1 |

| N | far fraction | mean near degree | max near degree |
|---|---|---|---|
| 128 | 0.000 | 2.00 | 2 |
| 256 | 0.250 | 3.00 | 4 |
| 512 | 0.438 | 4.50 | 8 |
| 1024 | 0.695 | 4.88 | 10 |
| 2048 | 0.797 | 6.50 | 17 |
| 4096 | 0.856 | 9.22 | 35 |
| 8192 | 0.915 | 10.83 | 82 |

**MPS**

| method | N=128 | N=256 | N=512 | N=1024 | N=2048 | N=4096 | N=8192 | slope 512-4096 | slope 2048-4096 |
|---|---|---|---|---|---|---|---|---|---|
| dense | 0.8 | 1.5 | 8.2 | 59.6 | 555.3 | 4,285.8 | 51,383.6 | 3.03 | 2.95 |
| h2 r=8 | 3.6 (0.24x) | 76.1 (0.02x) | 227.4 (0.04x) | 732.2 (0.08x) | 3,167.0 (0.18x) | 13,449.6 (0.32x) | 44,760.5 (1.15x) | 1.98 | 2.09 |
| h2 r=16 | 3.6 (0.24x) | 97.9 (0.02x) | 258.7 (0.03x) | 740.7 (0.08x) | 3,584.4 (0.15x) | 13,685.2 (0.31x) | 52,350.5 (0.98x) | 1.95 | 1.93 |
| h2 r=32 | 3.6 (0.24x) | 165.5 (0.01x) | 448.2 (0.02x) | 1,258.9 (0.05x) | 4,875.3 (0.11x) | 19,755.1 (0.22x) | 77,195.1 (0.67x) | 1.83 | 2.02 |
| htree r=16 | 2.4 (0.36x) | 18.5 (0.08x) | 121.5 (0.07x) | 935.6 (0.06x) | 4,070.5 (0.14x) | 23,959.1 (0.18x) | 124,873.0 (0.41x) | 2.50 | 2.56 |

(x) = dense time / method time; > 1 means faster than dense.

| method | N=128 | N=256 | N=512 | N=1024 | N=2048 | N=4096 | N=8192 |
|---|---|---|---|---|---|---|---|
| dense MB/ch | 0.1 | 0.2 | 1.0 | 4.0 | 16.0 | 64.0 | 256.0 |
| h2 r=8 MB/ch | 0.4 | 2.6 | 8.7 | 25.7 | 101.7 | 431.1 | 1383.8 |
| h2 r=16 MB/ch | 0.4 | 2.7 | 8.8 | 26.2 | 103.4 | 454.2 | 1880.6 |
| h2 r=32 MB/ch | 0.4 | 2.8 | 9.3 | 30.1 | 119.5 | 571.1 | 2149.6 |
| htree r=16 MB/ch | 0.4 | 2.2 | 11.8 | 49.2 | 246.0 | 683.0 | 3060.2 |

| N | far fraction | mean near degree | max near degree |
|---|---|---|---|
| 128 | 0.000 | 2.00 | 2 |
| 256 | 0.250 | 3.00 | 4 |
| 512 | 0.438 | 4.50 | 8 |
| 1024 | 0.695 | 4.88 | 10 |
| 2048 | 0.797 | 6.50 | 17 |
| 4096 | 0.856 | 9.22 | 35 |
| 8192 | 0.915 | 10.83 | 82 |

**MLX**

| method | N=128 | N=256 | N=512 | N=1024 | N=2048 | N=4096 | N=8192 | slope 512-4096 | slope 2048-4096 |
|---|---|---|---|---|---|---|---|---|---|
| dense_fp16 | 0.2 | 0.9 | 6.0 | 47.4 | 459.1 | 3,916.1 | 35,134.0 | 3.13 | 3.09 |
| dense_fp32 | 0.7 | 1.0 | 6.7 | 53.4 | 426.9 | 4,360.3 | 49,502.3 | 3.10 | 3.35 |
| h2_fp16 r=16 | 1.4 (0.49x) | 46.8 (0.02x) | 130.9 (0.05x) | 369.4 (0.14x) | 1,477.2 (0.29x) | 5,876.5 (0.74x) | 33,865.8 (1.46x) | 1.85 | 1.99 |
| h2_fp32 r=8 | 1.7 (0.42x) | 33.2 (0.03x) | 108.4 (0.06x) | 330.3 (0.16x) | 1,267.7 (0.34x) | 5,501.1 (0.79x) | 27,388.5 (1.81x) | 1.89 | 2.12 |
| h2_fp32 r=16 | 1.7 (0.42x) | 50.1 (0.02x) | 146.9 (0.05x) | 423.9 (0.13x) | 1,614.9 (0.26x) | 6,762.5 (0.64x) | 33,298.0 (1.49x) | 1.85 | 2.07 |
| h2_fp32 r=32 | 1.7 (0.42x) | 108.7 (0.01x) | 283.4 (0.02x) | 758.0 (0.07x) | 2,625.6 (0.16x) | 10,200.6 (0.43x) | 69,975.9 (0.71x) | 1.73 | 1.96 |

(x) = dense time / method time; > 1 means faster than dense.

| method | N=128 | N=256 | N=512 | N=1024 | N=2048 | N=4096 | N=8192 |
|---|---|---|---|---|---|---|---|
| dense_fp16 MB/ch | 0.0 | 0.1 | 0.5 | 2.0 | 8.0 | 32.0 | 128.0 |
| dense_fp32 MB/ch | 0.1 | 0.2 | 1.0 | 4.0 | 16.0 | 64.0 | 256.0 |
| h2_fp16 r=16 MB/ch | 0.5 | 4.9 | 9.8 | 30.5 | 123.5 | 554.2 | 1231.5 |
| h2_fp32 r=8 MB/ch | 0.9 | 8.7 | 17.8 | 58.9 | 233.4 | 917.6 | 2530.3 |
| h2_fp32 r=16 MB/ch | 0.9 | 9.4 | 19.5 | 64.8 | 247.0 | 1108.5 | 2769.8 |
| h2_fp32 r=32 MB/ch | 0.9 | 10.7 | 22.3 | 73.9 | 333.0 | 1459.2 | 3931.6 |

| N | far fraction | mean near degree | max near degree |
|---|---|---|---|
| 128 | 0.000 | 2.00 | 2 |
| 256 | 0.250 | 3.00 | 4 |
| 512 | 0.438 | 4.50 | 8 |
| 1024 | 0.695 | 4.88 | 10 |
| 2048 | 0.797 | 6.50 | 17 |
| 4096 | 0.856 | 9.22 | 35 |
| 8192 | 0.915 | 10.83 | 82 |

### Crossover estimates (2048-4096 local slopes)

| device | method | t/t_dense at 4096 | slope dense | slope method | predicted N* | measured t/t_dense at 8192 |
|---|---|---|---|---|---|---|
| cpu | h2 r=8 | 2.11 | 3.23 | 2.12 | 8,033 | 0.93 |
| cpu | h2 r=16 | 2.64 | 3.23 | 2.16 | 10,128 | 0.56 |
| cpu | h2 r=32 | 3.56 | 3.23 | 1.99 | 11,426 | 0.93 |
| cpu | htree r=16 | 5.02 | 3.23 | 2.46 | 33,242 | 2.19 |
| mps | h2 r=8 | 3.14 | 2.95 | 2.09 | 15,442 | 0.87 |
| mps | h2 r=16 | 3.19 | 2.95 | 1.93 | 12,852 | 1.02 |
| mps | h2 r=32 | 4.61 | 2.95 | 2.02 | 21,201 | 1.50 |
| mps | htree r=16 | 5.59 | 2.95 | 2.56 | 334,723 | 2.43 |
| mlx | h2_fp16 r=16 | 1.35 | 3.35 | 1.99 | 5,101 | 0.68 |
| mlx | h2_fp32 r=8 | 1.26 | 3.35 | 2.12 | 4,944 | 0.55 |
| mlx | h2_fp32 r=16 | 1.55 | 3.35 | 2.07 | 5,761 | 0.67 |
| mlx | h2_fp32 r=32 | 2.34 | 3.35 | 1.96 | 7,534 | 1.41 |

### EXP 4 deep stack

N = 512, C = 128, depth 48, b = 32, far fraction 0.609

| schedule | drift at block 1 | block 12 | block 24 | block 48 | max local error |
|---|---|---|---|---|---|
| 4 | 9.53e-03 | 2.68e-02 | 3.15e-02 | 3.37e-02 | 1.95e-02 |
| 8 | 5.53e-03 | 1.48e-02 | 1.75e-02 | 1.87e-02 | 1.09e-02 |
| 16 | 2.34e-03 | 5.60e-03 | 6.61e-03 | 7.03e-03 | 4.68e-03 |
| 32 | 2.24e-07 | 5.59e-07 | 6.30e-07 | 7.13e-07 | 4.38e-07 |
| adaptive | 2.24e-07 | 1.72e-03 | 2.09e-03 | 2.38e-03 | nan |

adaptive schedule (0 = dense): [32, 16, 32, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 8, 16, 16, 16, 16, 16, 16, 16, 16, 16, 8, 16, 8, 16, 8, 16, 8, 16, 16, 16, 8, 16, 8, 16, 8, 16, 8, 16, 16, 16, 8]

gradient audit: N = 256, C = 32, depth 48, r = 16, far fraction 0.375; all finite: True; 1 - cosine max 2.4e-07, median 0.0e+00; grad-norm ratio h2/dense median 1.0000

training: dense loss 2.78154 -> 0.63084; h2 loss 2.78154 -> 0.63867; h2-trained weights evaluated with dense contraction: 0.62696

