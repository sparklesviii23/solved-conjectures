# PlanarTriMul v6: five tensor-geometry constructions against five stress pathologies

© 2026 Vlad-Andrei Pomirleanu. 17 December 2026.

Hardware: Apple M4 Pro (24 GB unified memory). MLX 0.32.5 (Metal) for Theorem 4; PyTorch 2.15
(CPU, Accelerate) for Theorems 1, 2, 3, 5; PyTorch MPS for the fp16 chains of Theorem 2.
- Every benchmark process ran the 5 ms / 10.5 GB MLX watchdog (`experiments/memguard.py`) and a
  5 ms / 10.5 GB peak-RSS watchdog (`experiments/v6_guard.py`). Test sessions run the MLX watchdog
  (`tests/conftest.py`).
- Every benchmark configuration passed the pre-launch footprint estimate (`v6_guard.check_footprint`,
  nothing at or above 8 GB is started). No configuration was refused.
- Every benchmarked output was checked finite (`torch.isfinite` / `mx.isfinite`).
- Highest observed values: MLX active + cache 2.31 GB (P4, N = 4096). Peak RSS 7.69 GB (P4 run,
  N = 4096, host copies of the sampled outputs).
- Machine load at launch: load average 5.6-6.6. One external
  desktop process used about two cores during all runs. Wall-clock numbers carry this load.

Test suite: **146 passed** (126 v1-v5 tests unchanged, 20 new v6 tests), 234 s.

Scope statement. P1-P5 are synthetic generators written for this report
(`planar_trimul/stress_bench.py`). Their parameters were fixed before the benchmark, with three
documented exceptions made during development and before the benchmark run (section 4). Several
quantitative premises of the directive (energy levels, error levels) do not hold for these
generators; section 4 lists the measured values. All errors are relative Frobenius errors unless
noted.

## 1. Verdicts

| claim | result | verdict |
|---|---|---|
| **T1a** exact limit of Fock-H^2 (< 1e-5 fp32) | r_Z = N, m = 1: < 1e-5 for the projection and the skeleton fit (test) | **PASS** |
| **T1b** exponential sum for t^(-1/2) on [0.05, 50] to < 1e-3 with P in {3, 4} | global minimax (LP + differential evolution), Braess-Hackbusch norm: P 3: 1.34e-2, P 4: 4.02e-3, P 5: 1.22e-3. Relative error: 42%, 13%, 3.9%. P1 data has t down to 3.7e-3 (outside the interval) | **FAIL** |
| **T1c** "never form the C(r_Z+m-1, m) basis; use the r_Z x r_Z Gram power" | proved impossible (Proposition 1.3): equal Grams, moment matrices differ by 70% | **FAIL (refuted)** |
| **T1d** Fock-H^2 at r_Z = 6 beats flat H^2 at r = 12, 16 on P1 | N = 1024: Fock r_Z 6: 61% (m 2), 46% (m 3); best Fock (r_Z 8, m 3, D 165): 36%. v5 H^2: 6.5% (r 12), 3.9% (r 16); flat SVD: 9.8%, 7.0% | **FAIL** |
| **T2a** exact limit (< 1e-5 fp32) | full rank: < 1e-5; rank-8 product at r 8: < 1e-5 (tests) | **PASS** |
| **T2b** error reduction vs self-Gramian at identical r on P2 | N = 1024, float64, error / ‖A_ring B_ring^T‖: r 8: 8.3% vs 254%; r 12: 2.5% vs 269%; r 16: 0.86% vs 197%. Eckart-Young floor: 7.4%, 2.1%, 0.77% | **PASS** |
| **T2c** 0 NaN/Inf in 48-block fp16 chains without rescaling | MPS fp16, N = 512 and 1024: naive one-GEMM chain non-finite at block 0; DC peel and DC peel + Hankel r 16 finite for all 48 blocks | **PASS** |
| **T2d** white-noise falsifier | r 12: Hankel 107%, self-Gramian 94%, optimum 93% | Hankel **worse** than the old rule on noise |
| **T3a** exact limit (< 1e-5) | test, r = b with wormholes opened | **PASS** |
| **T3b** late-block error drop on P3 | static r 12 late / early ratio 14-22x. Wormholes alpha = 1 at block 24: late error 8.6e-3 -> 5.7e-4 (N 512), 8.3e-3 -> 6.6e-4 (N 1024), 4.7e-3 -> 1.3e-4 (seed 1); every injected pair found (4/4, 18/18, 4/4) | **PASS** |
| **T3c** 48-block drift drop on P3 | 1.13% -> 0.18% (N 512), 1.50% -> 0.74% (N 1024), 0.70% -> 0.26% (seed 1) | **PASS** |
| **T3d** scoring "< 1 ms", CSR update "< 1 ms" | N = 4096: scoring 41 ms (one O(N^2) pass), selection 0.2 ms, CSR rebuild 7-16 ms, BlockPlan rebuild 4-10 ms | **FAIL** (selection only < 1 ms) |
| **T3e** latency / memory overhead | H2Operator forward at 4096: +29% (alpha 1), +56% (alpha 2), +103% (alpha 4); near tiles 276 -> 404 / 532 / 788 | measured |
| **T3f** falsifier (uniform injection into all far pairs) | alpha 1 removes 16% of the late error; alpha 4 (66% of far pairs) removes 60% | wormholes **do not help** without localization |
| **T4a** exact limit (< 1e-6 fp32), starting and ending | all-key fermion set: < 1e-6 both orientations (test) | **PASS** |
| **T4b** sub-cubic slope < 2.2 (512-4096) | fermion-boson 2.03; streamed exact softmax 2.98 | **PASS** |
| **T4c** accuracy on P4 | 0.74% (N 256) to 0.22% (N 4096); fermions alone 19-22% | **PASS** |
| **T4d** faster than exact softmax | 6.6x slower at 256, 1.7x slower at 2048, **1.17x faster at 4096** (12.6 s vs 14.8 s); peak 0.44 vs 0.59 GB at 4096 | **FAIL below N = 4096** |
| **T4e** anisotropic 3-axis bound vs isotropic Cauchy-Schwarz | median bound 0.52-0.56x the isotropic one; certified share at tau = 3: isotropic 0%, anisotropic 5-12%, true spread 91-99% | tighter, still **FAIL** to certify |
| **T4f** white-noise falsifier | error 25% (N 256), 46% (N 1024) | breaks, as expected |
| **T5a** exact limit (< 1e-5) | r = b, fp32 anchors, derivative and sigma-delta (tests) | **PASS** |
| **T5b** recycle derivative drives the error down as ‖dZ‖ shrinks | r 4: final error 0.71% (dense anchor) vs 0.79% (H^2 every recycle); error rises 0.32% -> 0.71% over recycles 2-10, no decay; H^2 anchor 0.89% (worse) | **FAIL** (10% gain, no decay) |
| **T5c** sigma-delta feedback | P3 late error 1.0e-2 vs 8.6e-3 static; P5 0.98% vs 0.79% (r 4) | **FAIL** (worse) |
| **T5d** G = 8 vs G = 1 (C = 8) | G 8 better everywhere: P1 5.6% vs 9.5%; P2 ring 46% vs 97%; P3 late 0.86% vs 1.9%; P5 0.79% vs 1.9% | per-channel bases win |

## 2. Theorem statements and proof status

Notation. A, B are in R^{C x N x N} (C channels, leaf order, M x M tiles of size b). Y = A B^T per
channel (outgoing; incoming is the outgoing form on transposes). F is the symmetric far mask. H^2_r is
the v1-v5 flat H^2 approximation at rank r:
Y ~= (A_near + P_UA A_far P_V)(B_near + P_UB B_far P_V)^T.

### Theorem 1 (Fock lift of a compressed state). Status: identities proved; accuracy claim REFUTED on P1.

Let z(i, k, :) = sum_{p,q} U[i,p] G[p,q,:] V[k,q] with U, V in R^{N x r_Z}. Let Phi_m(u) be the
weighted monomials of total degree <= m in r_Z variables, with weight sqrt(C(m,j) j!/alpha!) on u^alpha,
|alpha| = j. Then:

1.1 (reproducing kernel, proved; test `test_t1_fock_kernel_identity`). For all u, w in R^{r_Z}:
    Phi_m(u) . Phi_m(w) = (1 + u . w)^m, and dim Phi_m = C(r_Z + m, m) = sum_{j <= m} C(r_Z + j - 1, j).
    Proof: multinomial expansion of (u . w)^j and the binomial expansion of (1 + u . w)^m.

1.2 (exact limit, proved; test `test_t1_exact_limit`). Assume span(Phi_m(U)) = R^N and span(Phi_m(V)) = R^N
    (for example r_Z = N, m >= 1). Then Phi Phi^T A Psi Psi^T = A for orthonormal bases Phi, Psi of the
    lifted coordinates. The skeleton fit on any row / column samples I, J with Phi[I], Psi[J] of full
    column rank reproduces A. Hence Y_Fock = A B^T.

1.3 (negative, proved; test `test_t1_gram_power_is_not_the_k_contraction`). The contraction over k
    requires the moment matrix sum_k Phi_m(v_k) Phi_m(v_k)^T. This matrix is not a function of the
    r_Z x r_Z Gram V^T V. For an orthogonal Q in R^{N x N}, (QV)^T(QV) = V^T V. The degree-2 moment
    matrices of V and QV differ (measured relative difference 0.70, N = 64, r = 4). So the directive's
    route "G_AB^{(.)m} from the r_Z x r_Z single-particle Gram, never forming the lifted basis" cannot
    compute A B^T. The implementation forms the N x D lift (never an N^2 x D object).

1.4 (empirical, REFUTED). "Fock-H^2 at stored rank r_Z = 6 beats flat H^2 at r = 12, 16 on P1."
    See section 3.1.

Surrogates. t^{-1/2} on [0.05, 50] by P exponentials. The minimax error in the Braess-Hackbusch norm comes from a global search. A linear program determines the weights. The norm measures absolute error for x^{-1/2} with x = t/0.05 in [1, 1000]. The 1e-3 target needs P >= 6 (section 3.1). The relative error t^{1/2} sum - 1 is
much larger, since the scaled error is small only where x^{-1/2} is small.

### Theorem 2 (DC-gauge peel and square-root balanced truncation of the product). Status: proved; PASS on P2.

2.1 (exact peel, proved; test `test_t2_dc_peel_exact`). With row means x_r, column means x_c and mean mu,
    X = P_X Q_X^T + X_ring. Here P_X = [x_r, 1], Q_X = [1, x_c - mu 1]. The matrix X_ring has zero row and column
    means. Then A B^T = P_A (Q_A^T Q_B) P_B^T + P_A (B_ring Q_A)^T + (A_ring Q_B) P_B^T + A_ring B_ring^T.
    The first three terms are a rank <= 6 factorization formed with O(N^2) work.

2.2 (product-balanced truncation, proved; test `test_t2_exact_limit`). Let Y_A = A^T Omega_L = Q_A R_A,
    Y_B = B^T Omega_R = Q_B R_B (s columns). Define M = R_A^T (Q_A^T Q_B) R_B = Omega_L^T Y Omega_R = U Sigma V^T. Set W_B = Y_B V_r Sigma_r^{-1/2}, W_A = Y_A U_r Sigma_r^{-1/2}. Then W_A^T W_B = I_r and
    (A W_B)(B W_A)^T = (Y Omega_R) M_r^+ (Omega_L^T Y). If rank(M) = rank(Y) <= r, the result equals Y.
    Proof: substitute; Y Omega_R M^+ Omega_L^T Y = Y when Omega_L^T Y Omega_R preserves the rank of Y
    (generalized Nystrom identity). Modes with V_A^T V_B = 0 contribute nothing to M.
    Known methods: square-root balanced truncation (Moore 1981; Laub et al. 1987; Tombs and
    Postlethwaite 1987) and the generalized Nystrom sketch (Clarkson and Woodruff 2009; Nakatsukasa
    2020). The construction applies them to the bilinear product; it is not a new algorithm class.

2.3 (no bound beyond the sketch). With power iterations q, the error obeys the standard randomized
    range-finder bounds of the generalized Nystrom method for Y. No bound stronger than those is
    claimed. Section 3.2 gives the measured gap to the Eckart-Young optimum.

### Theorem 3 (evolving near field). Status: exact limit proved; PASS on P3; FAIL on the falsifier.

3.1 For any wormhole set W, if r = b every projector is the identity and the evolving-plan stack
    equals the dense stack (test `test_t3_exact_limit`).
3.2 For block l >= L_split and fixed bases, the squared far error of each operand is
    sum_{(u,k) in F_0 \ W} e_uk. Each term satisfies e_uk = ||X[u,k]||^2 - ||U[u]^T X[u,k] V[k]||^2 >= 0. Removing W never increases it. The greedy top-score choice removes the largest per-block terms
    (test `test_t3_residual_score_matches_brute_force`). The bases are recomputed after the change, so
    this is a statement for the scoring block; later blocks are measured.

### Theorem 4 (fermion-boson split softmax). Status: exact limit proved; sub-cubic slope PASS; latency FAIL.

4.1 (decomposition, proved). For any key sets F_ij and any condensate (phi, psi, f_q, f_k), the estimator has the following form. [num, den] = sum_{F} e^{lambda}[v, 1] + e^{-mu} (Sea_all - Sea_F). The estimator is exact on the
    fermion keys and replaces the remaining keys by the condensate. If F_ij contains all keys the sea
    complement is empty. The mask sets it to zero. Then O equals the softmax (test
    `test_t4_exact_limit_starting_and_ending`; ending orientation through transposes).
4.2 (cost). With i-independent F_j, the work is O(N^2 (|F| (d + D) + r_b D d_v)). The memory per row
    chunk is O(chunk N (|F| (d + D) + r_b D)). An (i, j)-dependent top-K needs a selection pass of
    O(N^3 r_p) (proxy) or O(N^3 d) (oracle); it is reported as an ablation only.
4.3 (no error bound). The Taylor-2 feature map truncates exp(x) at second order and drops the
    residual outside the 4 principal axes. No a-priori bound is claimed for the sea term beyond the
    spread certificates. These do not certify most (i, j) at tau = 3 (section 3.4).

### Theorem 5 (recycle derivative). Status: identity and exact limit proved; pathology claim REFUTED.

5.1 (identity, proved; test `test_t5_bilinear_identity`). A^tau (B^tau)^T = A^{tau-1}(B^{tau-1})^T
    + dA (B^{tau-1})^T + A^tau dB^T for any anchors.
5.2 (exact limit, proved; test `test_t5_exact_limit`). With r = b and fp32 anchors the recycle
    derivative reproduces the dense recycles.
5.3 (error propagation, measured). The injected error per block is
    ||H2(dA, B') - dA B'^T|| + ||H2(A, dB) - A dB^T|| ~ eps_diff (||dA|| ||B'|| + ||A|| ||dB||). The plain scheme injects eps_full ||A|| ||B||. The derivative scheme gains only when
    ||dA|| / ||A|| < eps_full / eps_diff. Section 3.5 measures both factors. Moreover, summing the identity over recycles,
    E_Y^tau = E_anchor + sum_{tau'=2..tau} delta_tau'. The error of Y^tau is a partial sum of the
    injected errors and does not decay unless they cancel.


## 3. Measurements

### 3.1 Theorem 1 on P1 (`results/v6_p1.json`)

P1 properties (measured): channel-stacked state energy at rank 4: 99.7%; at rank 12: 100.0%.
Gated operand A energy at rank 12: 96.4% (N 1024); 99% energy needs rank 29-32. The directive
predicted about 85% at rank 12 and a 25-30% product error; the measured flat rank-12 product error is
9.8%.

N = 1024, seed 0, C = 8 channels, c_z = 16. Times are CPU fp32 wall clock (one run, loaded machine).

| method | stored rank | lifted dim D | error of Y | ms |
|---|---|---|---|---|
| flat SVD (per operand, Eckart-Young) | 12 | - | 9.8% | (full SVD, not timed fairly) |
| flat SVD | 16 | - | 7.0% | - |
| v5 H^2 (H2Operator, banded plan b 32, randomized bases) | 12 | - | 6.5% | 97 |
| v5 H^2 | 16 | - | 3.9% | 97 |
| H^2 with exact bases (emulation) | 12 / 16 | - | 6.4% / 3.8% | - |
| Fock projection r_Z 4, m 1 / 2 / 3 | 4 | 5 / 15 / 35 | 70% / 68% / 58% | 3-7 |
| Fock projection r_Z 6, m 1 / 2 / 3 | 6 | 7 / 28 / 84 | 64% / 61% / 46% | 3-14 |
| Fock projection r_Z 8, m 1 / 2 / 3 | 8 | 9 / 45 / 165 | 59% / 55% / 36% | 3-22 |
| Fock skeleton r_Z 6, m 2 / 3 | 6 | 28 / 84 | 73% / 55% | 4-17 |
| Fock skeleton r_Z 8, m 3 | 8 | 165 | 42% | 41 |

The Fock lift is fast because it is small, but its span does not contain the gated operands to useful
accuracy. The operand A(i, k) depends on u_i through LN(z). Its gain t^{-1/2} has a singularity near
t = 0 (P1 reaches t = 3.7e-3). A low-degree polynomial in u does not approximate it. The data-driven
bases of H^2 do. The lift error dominates. Exact gates gave 73.2% skeleton error. The P = 4 exponential sum and a degree-5 Chebyshev sigmoid gave 73.6%. Degree 3 gave 74.0%.

Falsifier (i.i.d. state, N 512): flat SVD r 12: 92%; Fock r_Z 6: 93% (m 1, m 2). Neither works; the
Fock lift is not worse there.

Surrogate fits: Chebyshev interpolant of sigmoid on [-6, 6]: max error 8.2e-2 (degree 3), 3.1e-2
(degree 5).

### 3.2 Theorem 2 on P2 (`results/v6_p2.json`)

P2 properties: DC mean 99.7; ‖Y‖ / ‖A_ring B_ring^T‖ = 3.6e6. Per-operand ring energy at rank 12:
97.3% (the directive's "about 96%"). Errors are in float64 and are divided by
‖A_ring B_ring^T‖. In fp32 the rounding of the DC term alone (1e-7 ‖Y‖) is larger than the
ring product.

N = 1024 (N = 512 gives the same ordering; Hankel + peel, q 1, r 12: 2.6%):

| method | r 8 | r 12 | r 16 |
|---|---|---|---|
| per-operand SVD | 4068% | 1211% | 738% |
| self-Gramian V (v1-v5 rule) | 254% | 269% | 197% |
| self-Gramian + DC peel | 260% | 215% | 99% |
| Hankel, no peel, q 0 | 381% | 148% | 111% |
| Hankel, no peel, q 1 | 2435% | 2434% | 2437% |
| Hankel + DC peel, q 0 | 15.9% | 6.5% | 2.6% |
| **Hankel + DC peel, q 1** | **8.3%** | **2.5%** | **0.86%** |
| Eckart-Young optimum of Y_ring | 7.4% | 2.1% | 0.77% |

Errors can exceed 100%. A projector that mixes own modes of A with shared modes creates
spurious cross products (A v)(B v)^T that are not in Y. Without the peel, one power step squares the
3.6e6 dynamic range and the sketch loses the ring (2435%). The power iteration requires DC separation.

fp32 wall clock, CPU (N 1024): dense GEMM 3.5 ms. Hankel + peel 10.2 ms (q 0), 16.5 ms (q 1). Self-Gramian 358 ms (N x N eigendecomposition). At these sizes the rank-r product is not faster than
the dense GEMM.

fp16 chains (MPS, 48 blocks, X <- X + LN(Y), A = A0 + 0.1 X). The naive fp16 GEMM overflows at block 0
(N 512 and 1024). DC peel and DC peel + Hankel r 16 stay finite for 48 blocks. Their deviation from
the fp32 chain is 2.1e-6 to 3.6e-6. This metric is dominated by the DC part of LN(Y) and does not
measure the ring accuracy (that is the float64 table above).

### 3.3 Theorem 3 on P3 (`results/v6_p3.json`, `results/v6_p3_overhead.json`)

P3: family A, dual-tree order, b 32, C 8, 48 blocks; at block 24 i.i.d. content of amplitude std(z)
is added to 4% of the far pairs. Per-block error: the block's contraction on the dense trajectory's
operands. Drift: the free-running approximate stack against the dense stack.

| N, seed | variant | early (0-23) | late (24-47) | drift (48 blocks) |
|---|---|---|---|---|
| 512, 0 | static r 12 | 3.9e-4 | 8.6e-3 | 1.13% |
| | static r 16 / r 24 | 1.6e-4 / 4.8e-5 | 6.4e-3 / 3.1e-3 | 0.86% / 0.42% |
| | **wormholes alpha 1 / 2 / 4, r 12** | 3.9e-4 | **5.7e-4 / 4.6e-4 / 2.0e-4** | **0.18% / 0.17% / 0.17%** |
| | wormholes alpha 1, opened at block 18 | 3.0e-4 | 8.0e-3 | 1.04% |
| | reverse rank 8 -> 16 / 12 -> 24 | 1.4e-3 / 3.9e-4 | 6.4e-3 / 3.1e-3 | 1.16% / 0.46% |
| | dense first 8 blocks, then r 12 | 2.9e-4 | 8.6e-3 | 1.12% |
| | sigma-delta r 12 | 4.8e-4 | 1.0e-2 | 1.43% |
| | wormholes alpha 1 + sigma-delta | 4.8e-4 | 7.1e-4 | 0.25% |
| 1024, 0 | static r 12 | 6.0e-4 | 8.3e-3 | 1.50% |
| | static r 24 | 1.8e-4 | 3.4e-3 | 0.57% |
| | **wormholes alpha 1 / 4, r 12** | 6.0e-4 | **6.6e-4 / 3.0e-4** | **0.74% / 0.74%** |
| | reverse rank 12 -> 24 | 6.0e-4 | 3.4e-3 | 0.90% |
| 512, 1 | static r 12 | 3.0e-4 | 4.7e-3 | 0.70% |
| | wormholes alpha 1 | 3.0e-4 | 1.3e-4 | 0.26% |

Budgets: alpha M unordered pairs. At N 512 (M 16, 97 far pairs) alpha 1 promotes 16 pairs (12.5% of the blocks). At N 1024 (M 32, 450 far pairs) 32 pairs (6.2%). The selection found every injected
pair in all three P3 runs. Wormholes opened at block 18, before the transition, find none: the
schedule must follow the transition. At N 1024 the drift floor after the wormholes (0.74% for every
alpha) is set by the early blocks, not by the injected pairs.

Overhead (C 4 random operands, family A plans; one O(N^2) scoring pass on the bases of the block):

| N (b) | alpha | pairs | blocks promoted | scoring ms | selection ms | CSR ms | BlockPlan ms | H2Operator ms static -> wormholes |
|---|---|---|---|---|---|---|---|---|
| 512 (32) | 1 / 4 | 16 / 64 | 12.5% / 50% | 1.7 | 0.1 | 1.0 / 1.7 | 0.9 / 1.0 | 16 -> 20 / 35 |
| 1024 (32) | 1 / 4 | 32 / 128 | 6.2% / 25% | 3.6 | 0.1 | 2.5 / 6.5 | 1.8 / 3.0 | 41 -> 48 / 81 |
| 2048 (64) | 1 / 4 | 32 / 128 | 6.2% / 25% | 10.6 | 0.3 | 2.9 / 5.4 | 2.5 / 3.1 | 99 -> 136 / 243 |
| 4096 (64) | 1 / 2 / 4 | 64 / 128 / 256 | 3.1% / 6.2% / 12.5% | 41.3 | 0.2 | 7.4 / 10.4 / 16.4 | 4.4 / 6.7 / 10.0 | 331 -> 427 / 525 / 704 |

Extra near storage per channel: 4 b^2 bytes per promoted ordered pair (fp32), for example 2.1 MB at
N 4096, alpha 1.

Falsifier (same generator, injection of amplitude 0.2 std(z) into every far pair). Late error was 8.8e-3 static, 7.4e-3 with alpha 1, 3.5e-3 with alpha 4 (64 of 97 far pairs promoted).

### 3.4 Theorem 4 on P4 (`results/v6_p4.json`)

P4: d = d_v = 32, one head, near band |j - k| <= 8, 16 bias spikes per row. The fermion set is F_j = band
(17 keys) + top 32 bias keys outside the band (49 keys). The test used r_b 12 and Taylor-2 features on 4 per-node
principal axes (D 21). MLX fp32, row chunks of 8 (4 at N >= 2048). The MLX dense kernel matches a
PyTorch reference to 1.2e-7 (N 128).

| N | exact softmax ms | fermion-boson ms | fermions only ms | error FB | error fermions only | fermion mass | peak GB exact / FB |
|---|---|---|---|---|---|---|---|
| 256 | 10 | 66 | 25 | 0.74% | 19.0% | 0.84 | 0.01 / 0.05 |
| 512 | 32 | 189 | 91 | 0.53% | 20.8% | 0.82 | 0.03 / 0.10 |
| 1024 | 208 | 750 | 437 | 0.35% | 20.3% | 0.81 | 0.08 / 0.19 |
| 2048 | 1855 | 3183 | 1594 | 0.27% | 21.1% | 0.80 | 0.16 / 0.21 |
| 4096 | 14763 | 12633 | 6713 | 0.22% * | 21.5% * | 0.79 | 0.59 / 0.44 |

\* N 4096: every row is computed and timed; the error uses every 16th row chunk (256 rows).
Fitted slopes over N 512-4096: exact 2.98, fermion-boson 2.03. Bias factor quality: W = exp(b - max b)
keeps only 42-52% of its energy at rank 12. The spikes have high rank. The initial estimate was 97.5-99.9%. The off-fermion fit error is 6.4% (N 256) to 0.5% (N 4096). The fermion mass is
79-84% (the directive premised about 90%).

Ablation (N 1024):

| variant | ms | error |
|---|---|---|
| default (Taylor-2 p 4, r_b 12, K_b 32) | 736 | 0.35% |
| Taylor-2 p 6 | 874 | 0.33% |
| r_b 8 / 16 | 731 / 726 | 0.34% / 0.35% |
| FAVOR+ positive random features D 16 / 32 | 621 / 690 | 16.1% / 13.7% |
| K_b 16 / 64 | 555 / 1024 | 0.34% / 0.37% |
| + 16 (i,j) keys, rank-4 proxy / exact oracle | 1434 / 1334 | 0.32% / 0.30% |
| + 32 (i,j) keys, rank-4 proxy / exact oracle | 1663 / 1565 | 0.31% / 0.28% |
| fermions only | 386 | 20.3% |

The proxy selection costs O(N^3 r_p); it gains 0.03-0.04 points; the oracle shows that selection
error is not the limit (0.28% vs 0.31%). The error floor comes from the condensate (Taylor-2
truncation and the residual outside 4 axes). Random features are 40x less accurate than the
Taylor map at this spread.

Certificates (tau = 3, logit units, 8 sampled rows i, all j):

| N | isotropic median | anisotropic median | true spread median | certified: isotropic / anisotropic / true |
|---|---|---|---|---|
| 256 | 6.99 | 3.97 | 1.52 | 0% / 12% / 99% |
| 1024 | 8.04 | 4.28 | 1.73 | 0% / 7% / 96% |
| 4096 | 8.36 | 4.62 | 1.93 | 0% / 5% / 91% |

A Cauchy-Schwarz-certified pruning would certify no row and fall back to the exact cost at every N.

White-noise falsifier: error 24.8% (N 256), 45.8% (N 1024); fermion mass 0.65 and 0.36; W energy at
rank 12 0.39 and 0.22.

### 3.5 Theorem 5 on P5 (`results/v6_p5.json`)

P5: family A, N 256, b 32, C 8, 48 blocks, 10 recycles, gamma 0.1, residual scale 0.1. Dense
iteration ‖Delta Z‖ / ‖Z‖: 1, 0.143, 0.107, 0.062, 0.035, 0.020, 0.013, 0.0094, 0.0066, 0.0046.

Relative error of Z^(tau) against the dense recycles:

| r | variant | tau 1 | tau 2 | tau 5 | tau 10 | anchors |
|---|---|---|---|---|---|---|
| 4 | H^2 every recycle, G 8 | 0.45% | 0.70% | 0.76% | 0.79% | - |
| 4 | H^2 every recycle, G 1 | 1.2% | 2.2% | 2.2% | 1.9% | - |
| 4 | derivative, dense anchor (fp32) | 0 | 0.32% | 0.63% | 0.71% | 288 MB |
| 4 | derivative, H^2 anchor | 0.45% | 0.63% | 0.79% | 0.89% | 288 MB |
| 4 | derivative, dense anchor, bf16 | 0 | 0.32% | 0.63% | 0.73% | 144 MB |
| 4 | sigma-delta | 0.56% | 0.86% | 0.95% | 0.98% | - |
| 8 | H^2 G 8 / derivative dense anchor | 0.083% / 0 | 0.12% / 0.065% | 0.14% / 0.12% | 0.17% / 0.16% | |
| 12 | H^2 G 8 / derivative dense anchor | 0.023% / 0 | 0.038% / 0.020% | 0.049% / 0.040% | 0.056% / 0.048% | |
| 12 | derivative bf16 | 0 | 0.055% | 0.11% | 0.16% | 144 MB |

Diagnosis (r 4, mean over blocks): ‖dA‖ / ‖A‖ falls 34% -> 1.1% (tau 2 -> 10). The relative H^2
error of the differential products rises 1.2% -> 6.2%, against 1.1% for the full product. In
addition, by the identity 5.1 the error of Y^tau is the anchor error plus the sum of all earlier injected errors. The error can decrease if the injections cancel. Both effects are visible:
the derivative error starts lower and grows towards the plain error. bf16 anchors set a floor that
is visible at r 12 (0.16% vs 0.048%).

Falsifier (unscaled stack, gamma 0.25: ‖Delta Z‖ / ‖Z‖ stays 1.0-1.8, chaotic): H^2 error reaches
134%, the derivative 127% at tau 10. Neither is usable.

## 4. Generator choices and premises that did not hold

Fixed before the benchmark, changed during development (each change is documented in the code):
1. P4 band and spike logits carry + log(N / 256). Without it the fermion mass fell from 84% (N 256) to
   50% (N 1024), because the sea grows with N. The offset keeps it at 79-84% for every N.
2. P5 residual scale 0.1 and gamma 0.1. The random-weight 48-block stack used residual scale 1. At this scale, ‖Delta Z‖ / ‖Z‖ at tau 10 is 1.29, 0.76, 0.17 and 0.063 for gamma 0.25, 0.1, 0.05, 0.02. No value reaches 1%. Residual scale 0.5 and 0.25 also miss 1% (0.76-0.89 and 0.022-0.11). The rule "largest (scale, gamma) with
   ‖Delta Z^(10)‖ / ‖Z‖ <= 1%" uses only the dense iteration and selected (0.1, 0.1).
3. P4 is generated row by row (MLX keys per row); the full q, k, v at N 4096 need 6.4 GB.

Directive premises, measured on these generators: P1 rank-12 operand energy 96.4% (premise about 85%),
product error 9.8% (premise 25-30%). P2 holds (97.3% operand energy at r 12, self-Gramian error above
100%). P3 late / early error ratio 14-22x (premise 2.6x). P4 fermion mass 79-84% (premise 90%), W
energy at r_b 12 42-52% (premise 97.5-99.9%), isotropic bound median 7-8.4 (premise about 11), 0%
certified (as premised). P5 per-recycle error of plain H^2 0.02-0.8% (premise 15-20%).

## 5. Reproduction

```
cd results/engineering/planar-trimul
.venv/bin/python -m pytest tests/ -q                                   # 146 tests
.venv/bin/python experiments/exp15_five_theorems.py grouping p2 p1   # 3 min
.venv/bin/python experiments/exp15_five_theorems.py p3 p5            # 9 min
.venv/bin/python experiments/exp15_five_theorems.py p3_overhead p4   # 1.5 min
.venv/bin/python experiments/make_figures_v6.py
```

Files:
- `planar_trimul/stress_bench.py` P1-P5 and white-noise generators; shared gated block and stack.
- `planar_trimul/v6_blockops.py` H^2 emulation with exact grouped bases, residual energies.
- `planar_trimul/fock_h2.py` Theorem 1 (lift, skeleton fit, surrogates, counterexample).
- `planar_trimul/hankel_balance.py` Theorem 2 (DC peel, balanced product truncation, fp16 chain).
- `planar_trimul/wormhole_h2.py` Theorem 3 (scoring, selection, evolving plan, rank schedules).
- `planar_trimul/fermion_boson_attn.py` Theorem 4 (MLX).
- `planar_trimul/recycle_defect.py` Theorem 5 (recycle runner, sigma-delta feedback).
- `tests/test_v6_theorems.py`; `experiments/exp15_five_theorems.py`; `experiments/v6_guard.py`;
  `experiments/make_figures_v6.py`; `results/v6_*.json`; `figures/v6_*_{dark,light}.png`.

## 6. Open items

- Theorem 2 is the only construction with a large, general gain. It is not yet inside the H^2
  far field. It runs on whole products. The next test uses per-far-block cross-Gramian bases in
  `H2Operator`, measured on P2-type blocks and on the v5 drift benchmark.
- Theorem 3 needs a trigger: the split block was given, not detected. Next test: open wormholes when
  the total far residual energy jumps between consecutive blocks.
- Theorem 4 wins only from N 4096. The fermion gathers dominate (fermions-only is half the time); a
  banded Metal kernel for the near band is the next lever. Multi-head and backward passes are not
  implemented.
- Theorem 1 and the sigma-delta part of Theorem 5 are negative results; no follow-up is planned.
