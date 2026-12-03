# Zero-sum kernel method for Core-4: basis, local gate, GPU script

**Nothing here is a proof, and there is no exact `python3 -IS` certificate in this folder.** Everything is floating point (PyTorch, NumPy, HiGHS). The script was run on CPU only; it was **not** run on a GPU. Nothing outside this folder was modified.

Short answers:

1. The nine requested terms are exact zero-sum (residual at most 4e-15 on seven frames) but **fail the local gate**: no `α` makes the kernel non-positive even on the 2,102-point starting pool.
2. A systematic family (66 terms by default, 104 or 142 with `--xdeg 4` or `6`) passes the starting pool, but **becomes infeasible after a few cutting-plane rounds** in CPU-scale runs. On this evidence a pointwise zero-sum kernel with these bases does not exist.
3. `zerosum_gpu.py` works end to end on CPU. PyTorch and NumPy evaluators agree to 1.7e-14.
4. Adding positive-definite (Delsarte) terms with `β ≥ 0` **does not fix it** (section 4): still infeasible from round 3 (`--xdeg 2`) and round 7 (`--xdeg 4`).

## 1. Zero-sum basis

Target, ordered form: `Σ_{i,j,k} c_i c_j c_k M(i,j,k;Y) ≤ 0` with `M = D_ijk (UB − (μ_i+μ_j+μ_k)/12)`, `UB` = Core-4 or G1+. `M = 0` on diagonals.

**Why the terms are zero-sum (hand derivation).** Every term has the form `Sym[ f(a,b; Y_a, Y_b) · tr(F(a,b; Y_a, Y_b)(P_c − I/3)) ]`, and `Σ_c c_c (P_c − I/3) = 0` on a Parseval frame. The ray `c` and its `Y_c` appear nowhere else in the term. `Sym` is the average over the six role assignments. Useful identities: `Σ_k c_k D_ijk = 1 − x_ij`, `Σ_{j,k} c_j c_k D_ijk = 2`.

**Requested terms** (`E := D − (1 − x_ab)/3`). Diagonal values are per unit `μ_1+μ_2+μ_3`, ranges over 20,000 random points; they are the same whether `Y_1 = Y_2` or not.

| | Term | `P_1 = P_2` | `P_1 = P_2 = P_3` |
|---|---|---|---|
| Φ1 | `tr(Y_a P_b) − μ_a/3` | −0.111 to +0.221 | −1/9 |
| Φ2 | `Re tr(Y_a P_b P_c) − μ_a/9` | −0.037 to +0.295 | −1/27 |
| Φ3 | `(1 − x_ab)(tr(Y_a P_c) − μ_a/3)` | −0.105 to +0.220 | 0 |
| Φ4 | `x_ab (tr(Y_a P_c) − μ_a/3)` | −0.111 to +0.110 | −1/9 |
| Φ5 | `E (μ_a + μ_b)` | −0.222 to 0 (never positive) | 0 |
| Φ6 | `(D − 2/9) μ_a` | −2/27 (constant) | −2/27 |
| Φ7 | `E tr(Y_a P_b)` | −0.110 to 0 (never positive) | 0 |
| Φ8 | `(Re tr(P_a P_b P_c) − x_ab/3) μ_a` | −0.056 to +0.221 | +2/9 |
| Φ9 | `E λ_max(Y_a)` | −0.111 to 0 (never positive) | 0 |

- Φ3 + Φ4 = Φ1 after symmetrisation, so the nine span eight dimensions.

**Systematic family** (added after the gate failed). For each power `k = 0..XDEG` of `x_ab`, 19 terms:

- `x_ab^k · s · tr(P_a (P_c − I/3))` for the eight scalars `s ∈ {μ_a, μ_b, tr(Y_a P_b), tr(Y_b P_a), λ_max(Y_a), λ_max(Y_b), |Y_a ψ_b|, |Y_b ψ_a|}`;
- `x_ab^k · s · tr({P_a, P_b}(P_c − I/3))` for `s ∈ {μ_a, tr(Y_a P_b), λ_max(Y_a), |Y_a ψ_b|}`;
- `x_ab^k · s · tr(i[P_a, P_b](P_c − I/3))` for `s ∈ {tr(Y_a P_b), |Y_a ψ_b|}` (with `μ_a` or `λ_max(Y_a)` it symmetrises to zero);
- `x_ab^k · tr(O (P_c − I/3))` for `O ∈ {Y_a, {Y_a, P_b}, i[Y_a, P_b], P_a P_b Y_a + h.c., i(P_a P_b Y_a − h.c.)}`.

The nine requested terms lie in the span of degrees 0 and 1. Full diagonal ranges for all terms are in `verify.log`.

**Verification** (`verify.log`; Hesse, flagged tetrahedron, flagged trine, random `n = 4, 5, 7, 9`; all `n³` ordered triples, diagonals included, random `Y` on every ray).

| Basis | Terms | Worst zero-sum residual | Torch vs NumPy |
|---|---:|---:|---:|
| `--xdeg 2` (default) | 66 | 2.7e-14 | 1.7e-14 |
| `--xdeg 4` | 104 | 9.9e-14 | 1.7e-14 |
| `--xdeg 6` | 142 | 1.1e-13 | 1.7e-14 |

Residual is `|Σ c c c Φ| / max(Σ c c c |Φ|, 1e-3)`. The requested nine alone: at most 4e-15.

## 2. Local feasibility gate

Pool: all triples of Hesse, flagged tetrahedron and flagged trine (six random `Y` each, plus isotropic `Y`), 816 diverse triples (random, Hesse-like, flag-like, near-collinear, near-orthogonal, coplanar), 600 pair- and triple-diagonal points. 2,102 points. LP: minimise `t` subject to `K_α/μ_T ≤ t` on the pool. Feasible iff `t ≤ 0`.

| Basis | `t` on the starting pool | Verdict | Heaviest binding points |
|---|---:|---|---|
| none | +0.00910 | | Hesse triple |
| requested Φ1..Φ9 | +0.003499 | **infeasible** | Hesse triples (0.46, 0.13), coplanar, flagged tetrahedron |
| requested + 22 hand-picked terms (first attempt) | +0.000923 | **infeasible** | random triple, Hesse triples |
| requested + degree 0 (28) | +0.002159 | **infeasible** | Hesse, random |
| requested + degree ≤ 1 (47) | −0.000761 | feasible on pool | |
| requested + degree ≤ 2 (66) | −0.001511 | feasible on pool | |

- The obstruction to the requested nine is not on the diagonals. It is Hesse triples with a triple-specific `Y`, balanced against coplanar and flagged-tetrahedron points.

**After cutting planes** (CPU, 30,000 samples, 384 Adam starts, 120 steps, 6,000 diagonal checks per round; `local_core4_xdeg*.log`).

| Basis | First infeasible round | `t` at round 14 | Oracle maximum of `K/μ_T` in the last rounds |
|---|---:|---:|---|
| 66 terms (`--xdeg 2`) | 2 | +0.006833, still rising | 0.015 |
| 104 terms (`--xdeg 4`) | 8 | +0.002461, still rising | 0.030 to 0.040 |

- `t > 0` on a finite pool is a floating-point lower bound for `min_α max K_α/μ_T`: for that basis no `α` works. The coefficient box is not the cause: with `--bound 1e6` the 66-term run gives `t = +0.0043` at round 8 (box `1e3`: +0.0048).
- Binding points at the end: Adam-refined flag-like, coplanar, near-orthogonal and random triples, plus pair-diagonal points. No single stratum.
- For scale: `1/12 = 0.0833`. The 66-term basis misses by about 8% of the constant, the 104-term basis by at least 3%.
- A richer basis keeps helping (first failure moves from round 2 to round 8). Whether some finite basis closes the gap is open. A basis with arbitrary functions of `(P_a, Y_a, P_b, Y_b)` can fit any finite generic pool, so pool feasibility alone will never settle it; only a basis that survives the oracle counts.

## 3. Script and smoke test

`zerosum_gpu.py`: single file, `torch`, `numpy`, `scipy` only, `float64`/`complex128`, uses `cuda` when available.

- **Evaluators.** Torch (batched, closed forms: spreads via traceless parts, polar factor via `G^{-1/2} = (e_1 G + e_3)^{-1}(G + e_2)` from `eigvalsh`). NumPy reference (per point, explicit bases, SVD polar, eigen-decompositions, operators as matrices). Triples with `D ≤ 1e-6` use `min L_a` in place of UB; this is conservative since `min L_a ≥ UB`.
- **Oracle per round.** `--samples` stratified points (six strata), `--diag` pair- and triple-diagonal points with tied and free `Y`, then Adam ascent (`--steps`) from the top `--starts` points over the three rays and three `Y` factors; diagonal starts stay on the diagonal. The 50 worst points (5 per stratum, 10 strata) go to the pool.
- **Loop.** HiGHS LP, log line `round | pool | t | oracle max`, JSON checkpoint after every round (`α`, `t`, binding points, ten worst points with coordinates).
- **Modes.** `--mode core4`, `--mode g1plus`. `--verify` (identities and agreement), `--gate` (LP on the starting pool only). No exact-optimum mode.

**Smoke test** (CPU, `smoke.log`): `--samples 2000 --starts 64 --steps 50 --rounds 3 --diag 2000`, 12.7 s total.

| Check | Result |
|---|---|
| main term, Core-4, torch vs NumPy, 320 points over all strata | 1.0e-15 |
| main term, G1+, torch vs NumPy | 1.3e-15 |
| all `Φ_ℓ`, torch vs NumPy | 1.7e-14 |
| loop | rounds 0 to 3 complete, checkpoint written; `t` = −0.0015, −0.0003, +0.0005, +0.0009 |
| `--mode g1plus`, one round | completes |

**Commands for the RTX PRO 6000.** Check first, then run:

~~~sh
python3 zerosum_gpu.py --verify --xdeg 4
~~~

~~~sh
python3 zerosum_gpu.py --mode core4 --xdeg 4 --samples 500000 --starts 4096 --steps 300 --rounds 25 --diag 100000 --out zerosum_results.json
~~~

- `--xdeg 4` is recommended over the default 2, which already fails locally. `--xdeg 6` (142 terms) is the next step if 4 fails; `--mode g1plus` gives the kernel more room.
- Not tested: CUDA execution, per-round time on the GPU, memory at `--chunk 100000` (lower `--chunk` if needed).
- Reading the output: the run succeeds only if a round ends with "no violator found". If `t` turns positive and keeps rising, that basis is dead.

## 4. Delsarte upgrade: positive-definite terms with `β ≥ 0` (added later)

**Verdict: no.** Adding the positive-definite terms does not keep `t ≤ 0`. Both bases still turn infeasible in the 15-round local test, at almost the same level as before. No full-scale GPU command is recommended for this kernel family.

**Sign convention.** A term `Θ` with `Σ_{i,j,k} c_i c_j c_k Θ ≥ 0` on every frame enters as `K = M + α·Φ + β·Θ` with `β ≥ 0`: then `K ≤ 0` pointwise gives `Σ M ≤ −β Σ Θ ≤ 0`. In the brief's notation `Θ = −Ψ`.

**Zonal polynomials.** `Z_m(x) = P_m^{(1,0)}(2x − 1)/(m + 1)`, exact integer coefficients before the division; `Z_1 = (3x − 1)/2`, `Z_2 = (10x² − 8x + 1)/3`. On Parseval frames `Σ c_i c_j Z_2` equals `(10/3) Σ c_i c_j (x_ij² − 1/6)`, the Welch form.

**Terms added** (36 columns at `--psd 6`), symmetrised over the three roles:

- one-ray weight times zonal kernel of the other two: `w(Y_c) Z_m(x_ab)` for `w ∈ {μ, λ_max, λ_min}`, `m = 2..6` (15 columns);
- pair kernels of degree 1 in `Y`: `w(a,b) Z_m(x_ab)` for `w ∈ {√(μ_a μ_b), tr(√Y_a √Y_b), √(λ_max(Y_a) λ_max(Y_b))}`, `m = 0..6` (21 columns). Each `w` is itself a positive-definite kernel, and the product with `Z_m` stays positive definite (Schur).

**Verification** (`verify_psd.log`; Hesse, flagged tetrahedron, flagged trine, random `n = 4, 5, 7, 9`, and a six-ray frame with a split ray `P_1 = P_2`):

| Check | Result |
|---|---|
| smallest `Σ_{i,j} c_i c_j Z_m(x_ij)`, `m ≥ 1` | −4.1e-15 |
| `Σ c_i c_j Z_1` on every Parseval frame | 0 to 1e-15 (zero-sum, as it must be) |
| `Σ c_i c_j Z_2` on Hesse | −1.3e-15 (Hesse is a 2-design) |
| smallest normalised frame sum of a `Θ` column | −7.1e-16 |
| torch vs NumPy, all columns except `tr(√Y_a √Y_b)` | 3.5e-14 |
| torch vs NumPy, `tr(√Y_a √Y_b)` columns | 6.0e-9 (matrix square root is not Lipschitz at rank-deficient `Y`) |

**Local 15-round cutting-plane test** (same settings as before: 30,000 samples, 384 starts, 120 steps, 6,000 diagonal checks; `local_psd_xdeg*.log`).

| Basis | First infeasible round | `t` at round 15 | Without PSD terms (section 2) |
|---|---:|---:|---|
| 66 zero-sum + 36 PSD (`--xdeg 2 --psd 6`) | 3 | +0.005693 | round 2, +0.006833 at round 14 |
| 104 zero-sum + 36 PSD (`--xdeg 4 --psd 6`) | 7 | +0.004638 | round 8, +0.002461 at round 14 |

The two trajectories collect different pools, so the last column is not a like-for-like comparison. The fair one is on a fixed pool (`pool_compare.log`, pools saved at round 14):

| Columns allowed | `t`, `--xdeg 2` pool (2,722 points) | `t`, `--xdeg 4` pool (2,732 points) |
|---|---:|---:|
| zero-sum only | +0.006090 | +0.004498 |
| + `μ_c, λ_max(Y_c), λ_min(Y_c)` times `Z_m`, `m ≥ 2` | +0.006090 | +0.004498 |
| + pair-weighted `Z_m` only | +0.005616 | +0.004453 |
| + all 36 PSD columns | +0.005616 | +0.004452 |

- The requested terms `μ_3 Z_m(x_12)` (and their `λ_max`, `λ_min` variants) buy exactly nothing: the LP sets their coefficients to zero.
- The pair-weighted kernels help by 0.0005 and 0.00005. That is 8% and 1% of the gap.
- Active coefficients at the end: `√(λ_max λ_max) Z_1, Z_2, Z_3` at degree 2; `λ_min(Y_c) Z_3` and `√(λ_max λ_max) Z_3` at degree 4.
- Why they are weak here (interpretation): a positive-definite term is positive on the diagonal, where the main term is zero, so every unit of `β` must be paid for by zero-sum terms at `P_1 = P_2`; the pair-diagonal points are among the binding constraints in both runs.

**Not tested.** Matrix-valued (non-zonal) positive-definite kernels built from `P_i ⊗ P_i` coupled to `Y_i`; larger `--psd`; G1+ mode with PSD terms; any GPU run.

**New flags.** `--psd N` (highest zonal degree, default 6, 0 switches the PSD columns off), `--save-pool`. The earlier script is kept as `zerosum_gpu_v1_zero_sum_only.py`.

## Not done

- Any GPU run.
- A basis that survives the oracle; any exact certificate.
- Exact-optimum mode.
- Proof that the systematic family spans all zero-sum kernels of its degree.

## Files

- `zerosum_gpu.py` (current, with PSD terms); `zerosum_gpu_v1_zero_sum_only.py`
- `verify_psd.log`, `local_psd_xdeg2.log`, `.json`, `_pool.npz`; `local_psd_xdeg4.log`, `.json`, `_pool.npz`; `pool_compare.py`, `pool_compare.log`
- `verify.log`, `gate.log` (first attempt, 22 terms), `gate_subsets.py`, `gate_subsets.log`, `gate_core4.json`
- `smoke.log`, `smoke_core4.json`, `smoke_g1plus.json`
- `local_core4_xdeg2.log`, `.json`; `local_core4_xdeg4.log`, `.json`; `local_core4_xdeg2_bound1e6.json`
