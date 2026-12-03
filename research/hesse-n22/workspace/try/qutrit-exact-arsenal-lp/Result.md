# Arsenal LP for the qutrit 3/4 subtarget: gated masters and exact Y-oracle

**The unrestricted bound v₃ ≥ 3/4 remains open. This attempt fails to certify it.** Master A uses only columns that are affine or concave in the costs, a convex cost oracle and the Equation (P), B2, all-axis J_Y, minimum-trace, upper-trace and maximum-weight cuts. On surviving tuples its sampled obstruction rose above 1/12 by round 5 and was still rising at round 30 (**float**). The full-arsenal Master B behaves the same way, and so do runs restricted to n ≤ 9 rays. Exact rational certificates confirm that the stored rows force τ > 1/12 for every multiplier vector inside a stated box. Stage 2 did not start, because its precondition was τ_A < 1/12. No `verify_subtarget2_exact.py` exists. The project's certified floor is still 177/250.

Labels: **exact** means `fractions.Fraction` arithmetic replayed with `cd /tmp && python3 -IS …`. **float** means numerical PyTorch, HiGHS or Clarabel output. No folder under `try/` other than this one was modified, and no `__pycache__` was written.

## Constants (S = Σ c_u s_u = 1)

| Cut | Value used | Source |
|---|---|---|
| minimum trace | s_u > **651/10000** | `verify_qutrit_075.pyz` certifies the tail 1953/10000 at S = 3 (replayed: bands end at 1953/10000) |
| all-axis pinching | J_Y(u) > 43253/4759518 | `verify_075_direct.pyz`, `pinching_threshold(3) = 43253/1586506` |
| maximum weight | c_u < 992831/10⁶ | `verify_075_direct.pyz`, `large_contact_gate` |
| mean anisotropy | Σ c_u(λ_max − λ_min) > 77/2423 | `verify_075_direct.pyz`, `anisotropy_cap` |
| barycenter | Ȳ ⪰ (43253/14278554) I, s_u < 7846024/2379759 | Gate 0 |

**Correction to the task statement (exact).** The task statement gives the minimum-trace cut as 19539/300000. That value exceeds the certified 19530/300000 = 651/10000 and is not supported by the archive. Everything here uses 651/10000. Gate 0 asserts the inequality between the two.

**B2 (exact derivation, Gate 0 checks).** With pivot k, default i and plane partner j drawn with probability c_j t_kj/2, the basis is the optimally rotated pair on span(r_k, r_j) with labels (k, j), plus the plane normal with label i. These weights sum to 1, and the mean normal projector is Q_k/2. The conditional mean of β^B2 over j ~ c_j/m is therefore this mixture's deficit, which is > 0 on a counterexample. Gate 0 checks both identities, and the closed form of C_opt through its rational part and its radicand.

## Gate 0 — exact

```
cd /tmp && python3 -IS "<abs>/try/qutrit-exact-arsenal-lp/verify_gate0_identities.py"
```

Output: [logs/gate0.txt](logs/gate0.txt). The run takes 9 s.

- **Rational frames.** Four Parseval frames over ℚ(i), from Cayley transforms with n = 4, 5, 7 and 9 and skewed weights. In the n = 9 frame, three weights are about 0.9 and six lie between 0.014 and 0.11. The costs are rational, anisotropic and of full rank on r_u^⊥, normalised so that S = 1. In total 2190 conditional checks pass. They cover:
  - the conditional S-identity E_j[(3−c_k)s_j + c_k s_k] = S;
  - plane, radial, off-diagonal, row-Parseval and three barycenter-coupling zero means;
  - the unconditional pivot-trace, inclusion, line-total and unit columns;
  - Gurvits sums and pair volumes;
  - fixed-axis J_Y reweighting for the axes r_k, r_i and Q_k r_i, with J_Y(u) ≤ 3⟨u|Ȳ|u⟩;
  - the B2 normal mean and the C_opt closed form;
  - reweighting of the mcut and upper-trace columns.
- **Grouping.** With the key `tuple(sorted(set(t)))`, (a,b,b) and (b,a,a) merge into {a,b}. The grouped expectation equals the row expectation, and the group count is C(n,2) + C(n,3).
- **Barycenter.** The 43253/4759518 → 43253/14278554 → 7846024/2379759 arithmetic. The averages of Δ^baa and of the linear part of (P) over v ~ c_v/3, including the v = u terms (3/4)s_u. And (I + P_u − P_v)/6 ⪰ 0, so Δ^P ≥ 1/12 at Y = Q/6.
- **Mutations.** 6/6 rejected: S-identity weight, B2 normal mean, C_opt sign, old grouping key, baa coefficient 5/6 → 4/5, upper-trace numerator.
- **Not re-verified here.** The Schoenberg disk-polynomial kernel columns and Master B's nonlinear columns are inherited from `../qutrit-conditional-parseval-lp`.

**Audit of the archived dual witnesses (exact on the stored binary64 data).** A row is counted when an explicit rationalised vector q gives s_u + q*(Y_v−Y_u)q/q*q − (2s_u+s_v)/12 ≤ 0.

| Old master | Active rows | Rows on a (P)-violating tuple | Dual-weight share | Violation inside the row's own labels |
|---|---:|---:|---|---|
| cpu-check G1-summed | 31 | 30 | [0.995665, 0.995666] | 17 rows, 0.383955 |
| cpu-check Core-4-summed | 29 | 26 | [0.992056, 0.992057] | 19 rows, 0.655658 |
| cpu-check G1-ordered / Core-4-ordered | 31 / 31 | 31 / 31 | 1 / 1 | 18 / 19 rows |
| rtx25 G1-summed | 31 | 30 | [0.988872, 0.988873] | 22 rows, 0.560476 |
| rtx25 Core-4-summed / G1-ordered / Core-4-ordered | 31 / 36 / 30 | all | 1 | 23 / 34 / 22 rows |

The diagnosis in the task is confirmed: nearly all old dual weight sat on tuples that no counterexample can have.

## Masters — float

[features_arsenal.py](features_arsenal.py) · [oracle_arsenal.py](oracle_arsenal.py) · [run_arsenal.py](run_arsenal.py)

**Columns.** Master A has 167 columns, all affine or concave in Y:
- τ;
- free columns: pivot trace, inclusion, line total, unit, row Parseval, radial and vector (real and imaginary parts) in {p, q, a_ki, s_i, s_k}, ten plane operators, three off-diagonal vectors, and barycenter q, plane and a, weighted by 1 and c_k, plus t_ki and x_ki for row Parseval;
- positive columns: (P) and baa on (k,i), (i,k), (i,j); mcut and upper trace; barycenter (P) and upper trace; B2; fixed-axis J_Y on r_k, r_i and φ̂_ki; and the Schoenberg kernels (t_ki t_kj)^p K_{d,o}(z)·S.

Master B adds the nonlinear B2/p and √B columns, Bessel, centred modes, kernel·factor columns, the anisotropy cut and J_Y on the top eigenvector of Y_k, for 273 columns. Losses are Core-6 = min of three Givens and three anchored branches, and G1. Rows use pair-merged summed groups.

**Domains.**
- Master A uses every certified gate except anisotropy, which is convex in Y and could not be imposed in Stage 2.
- Master B adds the anisotropy gate.

**Separation.**
- *Population.* A population of surviving tuples is seeded by Hesse with Q/6 costs, Hesse with the archived e = 79/200 costs, and Clarabel "repair" solves that maximise the minimum gate margin over Y on fresh frames.
- *Perturbation and SPSA.* Each perturbation goes through the exact radial bisection toward Q/6 for (P) and mcut, then all gates are checked. Two-sided SPSA runs on (V, A) through that projection.
- *Convex oracle.* For each of the six worst frames (Hesse included) and the top two groups, the exact convex Y-program runs over the closed Master-A set. That is n(n−1) real-embedded (P) LMIs, B2 SOC hypographs, mcut and upper trace, and J_Y cutting planes refined by an all-axis float search. The objective is the group row @ x_A + loss, which matches the torch row to about 10⁻⁹.
- *LP.* HiGHS dual simplex, with multipliers boxed at |x| ≤ 10⁴.

The runs used CPU only; this Mac has no CUDA. The `--device cuda` path is untested.

| Run | Sizes n | A-Core-6 | A-G1 | B-Core-6 | B-G1 | First round > 1/12 (A / B) |
|---|---|---:|---:|---:|---:|---|
| run1, initial pool | 4–10, 12 | 0.075842 | 0.075919 | 0.075008 | 0.075023 | |
| run1, round 30 | 4–10, 12 | **0.094703** | **0.094922** | **0.090589** | **0.090701** | 5 / 8 |
| run2-n9, initial pool | 4–9 | 0.068957 | 0.068957 | 0.068065 | — | |
| run2-n9, round 30 | 4–9 | **0.091778** | **0.092165** | **0.087422** | — | 8 / 12 |

The τ values rose in every round. At round 30 the largest residual against the previous multipliers was still 0.0081 (run1, A-Core-6), so the masters had not converged. run1 drew 5760 perturbations (3312 Master-A survivors) and run2-n9 drew 4320 (2395). Each run made 720 oracle solves, all optimal; 683 and 670 of them passed the float all-axis J check after cutting planes. The run2-n9 initial value equals E[Core-6] on Hesse with Q/6 costs, 0.0689572 = (1 − t₃)/3. [run1 log](run1/log.txt) · [run2 log](run2-n9/log.txt) · [round histories](run1/results.json)

## Exact — obstruction on the stored rows

[export_obstruction.py](export_obstruction.py) refits each master on its stored active rows. The refit has unbounded free multipliers and gives the same τ. It then greedily drops rows while τ stays above 1/12, and writes the dual. [verify_obstruction.py](verify_obstruction.py) reads every binary64 entry as an exact rational and normalises the rationalised dual w ≥ 0 so that Σ w A_τ = −1 exactly. It then proves:

τ ≥ Σ w·loss − B·(Σ_free |ρ_c| + Σ_pos max(0, −ρ_c)), with ρ = wᵀA,

for every multiplier vector with max|x_c| ≤ B. The leak term ρ cannot vanish exactly, because columns that are numerically dependent in binary64 are only approximately dependent.

| Certificate | Rows | Exact τ lower bound at B = 10⁴, floor of 10⁹τ | Bound stays > 1/12 for max\|x_c\| ≤ |
|---|---:|---:|---:|
| run1 A-Core-6 | 68 | 94702687 | 5.5·10¹² |
| run1 A-G1 | 68 | 94922240 | 4.8·10¹² |
| run1 B-Core-6 | 83 | 90561473 | 3.3·10¹¹ |
| run1 B-G1 | 82 | 90668169 | 5.7·10¹² |
| run2-n9 A-Core-6 | 67 | 91741842 | 2.1·10⁹ |
| run2-n9 A-G1 | 67 | 92155946 | 1.4·10¹² |
| run2-n9 B-Core-6 | 83 | 87420660 | 2.4·10¹² |

Each certificate rejects 3/3 mutations: shifted loss, negated weight, corrupted free column. [Certificates](certificates/) · [run1 replay](logs/verify-obstruction-run1.txt) · [run2 replay](logs/verify-obstruction-run2-n9.txt)

**Scope (exact).** These are statements about the stored row coefficients. The rows come from float features of float tuples. Most support tuples are oracle optima lying on the closed boundary, where Δ^P = 0 and E_j β^B2 = 0. The rows depend continuously on Y, so strictly surviving neighbours have nearby rows; that step is a float argument, not a certificate.

## Anatomy of the obstruction — float

[diagnose_support.py](diagnose_support.py) · [logs/diagnose-*.json](logs/)

- **No single tuple is the obstruction.** Every support tuple has its own Gurvits expectation E[loss]/S below 1/12: from 0.0151 to 0.0505 for run1 A-Core-6, and from 0.0266 to 0.0582 for run2-n9 A-Core-6. τ > 1/12 arises only because one multiplier vector must serve all tuples. Per-tuple slack is at least 0.025.
- **The adversary sits on the new cuts.** In both runs, at least 99.6% of Master A's dual weight is on tuples where Δ^P_min = 0 and E_j β^B2 is at its boundary 0. For Master B the shares are 96–97% for each. Every support tuple also passes the anisotropy gate, so that gate does not separate them.
- **Where the weight sits.** About 90% of the weight is on triple groups. With n ≤ 9, the weight is 80% on n = 9 and 16% on n = 8. In run1 it is 68% on n = 12 and 24% on n = 10.
- **Multipliers.** In every master, 10–11 multipliers sit at the 10⁴ box. They are chiefly row Parseval, vector p and radial q. For every master, the unbounded refit on the stored rows reproduces τ to 10⁻⁹, so the box does not set the bound.

## Stage 2 — precondition failed; local test (float)

[test_augmented_7d.py](test_augmented_7d.py) maximises a group row exactly (Clarabel) over the augmented local domain, for fixed geometry. The domain is:
- MCUT ≤ s_u, and 5/18 − ⟨r_u|Ȳ|r_u⟩ − s_u/12 ≥ 0;
- Δ^P ≥ 0 inside κ;
- tr Ȳ = 1/3, Ȳ ⪰ (43253/14278554) I, and Ȳ ⪰ (1/3)Σ_κ c_u Y_u;
- barycenter (P);
- optionally, `--lock`, the 3-label SDP dual for "every basis labelled from κ fails".

The geometry search is multistart Powell over the 7-parameter D̂₃ and the 3-parameter D̂₂. On the final run2-n9 A-Core-6 multipliers, the polished maxima are **+0.4688 on D̂₂** and **+0.9168 on D̂₃**. Of the feasible samples, 87% and 100% violate the row. [Log](logs/stage2-local-run2-n9.txt) · [run1 round 11](logs/stage2-local-run1-r11.txt)

The local relaxation is therefore far looser than the global sample. Even a certificate that passed globally would need many more local constraints or a much larger column family. The `--refine` mode adds these local rows to the master; it was not run, because the global master already fails.

## Deviations from the task statement

- **Minimum trace.** 651/10000 instead of 19539/300000; see above.
- **Anisotropy gate.** Master A samples without it, so that its domain matches what Stage 2 can impose; Master B keeps it.
- **Frame sizes.** The added run2 uses n ≤ 9, which suffices by the nine-contact reduction (`../qutrit-three-quarters-nullstellensatz/System.md`). Both size ranges fail.
- **Hardware.** CPU only.
- **Modes.** Summed mode only; the old ordered mode was dropped.
- **Added zero-mean columns.** unit S − cond, barycenter couplings, imaginary vector parts, and the Q_k Y_i r_k off-diagonal.

## Reproduction

```
# exact (stdlib only)
D="<abs>/try/qutrit-exact-arsenal-lp"
cd /tmp && python3 -IS "$D/verify_gate0_identities.py"
cd /tmp && for f in "$D"/certificates/*.json; do python3 -IS "$D/verify_obstruction.py" "$f"; done

# float (Python 3.13.5, numpy 2.5.5, scipy 1.18.1, torch 2.15.0 CPU, cvxpy 1.9.4, clarabel 0.11.1)
cd "$D"; export PYTHONDONTWRITEBYTECODE=1
python run_arsenal.py --rounds 30 --batch 24 --spsa 3 --oracle 6 --repairs 16 --output run1
python run_arsenal.py --rounds 30 --batch 24 --spsa 3 --oracle 6 --repairs 16 --sizes 4,5,6,7,8,9 \
    --masters A-Core-6,A-G1,B-Core-6 --seed 9 --output run2-n9
python export_obstruction.py run2-n9/A-Core-6.npz certificates/run2-n9-A-Core-6.json
python diagnose_support.py run2-n9/A-Core-6.npz
python test_augmented_7d.py run2-n9/A-Core-6.npz --samples 60 --polish 3
```

Saved per master: active rows with labels, multipliers and duals (`*.npz`), support tuples (`*.json`), all sampled rows (`*-allrows.npy`) and round history (`results.json`). Clarabel and HiGHS are not bitwise deterministic across machines, so a replay reproduces the trend rather than the exact τ digits.
