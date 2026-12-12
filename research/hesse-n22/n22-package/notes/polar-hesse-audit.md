# Audit notes: sharp polar bound, local Hesse theorems, polar stability

Section file: `paper/sections/60-polar-hesse.tex` (label `sec:polar-hesse`).
Agent: polarhesse. Snapshot: `research/hesse-n22/workspace/try` at `a8257b9`.
Tool: `tools/polar_constants.py` (SHA-256 `fb6d81f7e08a4182…`), stdlib only, exact.
Logs: `replay/agent-logs/polarhesse/` (index in `SUMMARY.txt`).

## Sources read

| File (relative to TRY) | SHA-256 prefix | Role |
|---|---|---|
| `qutrit-sharp-polar/Result.md` | `f00b1c7e366d8029` | sharp polar theorem, equality, isotropic costs |
| `qutrit-sharp-polar/check.py`, `check.log` | `78f86fc09888f76c`, `4e27c6f58394c939` | consistency tests on 3 frames + Hesse enumeration |
| `qutrit-hesse-local/Result.md` | `5d1e304af27a6194` | 72-basis frame estimate, radii 1/270 and 1/50 |
| `qutrit-hesse-local/verify.py`, `exact.log` | `86ad2873fe0e1b58`, `e3069d10a0da7af8` | exact verifier (inertia 55,17) |
| `qutrit-hesse-local/rank.py`, `rank.log` | `3c47a8d26e671e6b`, `97a4a16d5edd6321` | NumPy floating diagnostic |
| `qutrit-polar-stability/Result.md` | `a172a988945e1cb1` | stability at gap 10^-8, cost criterion |
| `qutrit-polar-stability/constants.py`, `exact.log` | `5f27065e73688514`, `37219f2193559c4f` | rational comparisons |
| `global-door/Sharp-qutrit-isotropic.md` | `217ff2a9e259ae44` | earlier version of the sharp theorem |
| `qutrit-projected-sos/Polar.md` | `91cdfdfb43e997b9` | earlier polar bound 763/100, 463/600 |
| `free-mass-cover/ladder/Ladder.md` | `0240bc497344042a` | 72 of 84 six-ray supports; beta-formula for polar columns |
| `qutrit-clock-84-test/theory/Tube.md` | `681cb5b5d24985b1` | old 1/12000 tube at 3/4 |
| `qutrit-clock-84-test/theory/certify_tube.py` | `2eb2f45150219fa1` | tube constants |
| `qutrit-clock-84-test/verify_clock_84.pyz` | `0d505a6c67317ced` | packaged clock-84 verifier |
| issue #43 comments 39, 40, 42 (`notes/inputs/issue43.json`) | | posted statements of the three results |

## Claim-by-claim

Status labels as in STYLE.md. "Rederived" means every step was checked by hand for this package.

1. `lem:polar-constants` (minimal cubics, isolation). **Written proof**, rederived. Minimal polynomial of v_H: `72v^3-36v^2-18v+1` (irreducible: rational root test over the 24 candidates ±1/q, q|72). T_H root of `T^3-12T^2+36T-24`, b_H root in (3,4) of `x^3-9x-9`, `b_H^2=3T_H/2`. Bracket `0.79312841385727225603 < v_H < ...604` from 200 exact bisections. Tool Part A.
2. `lem:polar-trace` (identity `((t^2-3)/2)^2 = 3-S+2t sqrt D`, monotonicity of phi, inequality (5)). **Written proof**, rederived (source sharp-polar §3). Tool Part B checks the symmetric-function identity and the formula for phi'. Added: the strict form for `t^2 < tau`, needed for the case nu = 0 of part (1) of the theorem (the source states only the nonstrict form and says "equality is required throughout").
3. `lem:polar-score` (polar basis, dominating matrix Y = q sqrt(VV^*)). **Written proof**, rederived (source sharp-polar §5). The constant-diagonal step needs only equal pairwise overlaps in the triple.
4. `lem:det-moments` (E D = 2/9, E D(S-3/4) = -nu, E D(S-3/4)^2 <= 3nu, E D^2 >= 1/12 + 5nu^2, nu-split). **Written proof**, rederived (source §§1–2). Tool Part B checks all scalar algebra as polynomial identities in nu. `check.py` tests the identities on three explicit rational frames (consistency only, not a proof).
5. `lem:hesse-data`. **Written proof** plus exact enumeration (tool Part C: 12 dependent / 72 independent triples, each pair in one dependent triple, 24 independent triples per label, frame sum 3I, HS-Gram (3I+J)/4).
6. `lem:hesse-rigidity` (equality classification). **Written proof**, rederived (source sharp-polar §4). Details added: the Gram-matrix matching of a dependent triple with `(1,-omega^r,0)/sqrt2` (kernel vector `(1,omega,omega^2)`), the Fourier step `Re(omega^{-r} conj(alpha) beta)=0 => conj(alpha) beta = 0`, the frame count, the determinant `1 - a a' omega^r`, and the normalizing diagonal unitary. Stated as a separate lemma because `thm:polar-stability` uses it too.
7. `thm:sharp-polar`. **Written proof**, rederived. The gap polynomial `(8b/9-8/3)nu + (20T-25/18)nu^2 + 20nu^3` is verified symbolically modulo `b^2 = 3T/2` (tool Part B); `8b/9-8/3 > 0.3657`.
8. `cor:isotropic-polar`. **Written proof**. Part (2) is stated with the polar objective Lambda (slightly stronger than the source's `T+nu`; same proof with the best triple).
9. `lem:hesse-W` (dim W = 55, B_J in W). **Written proof**, rederived. Tool Part C verifies exactly that `K -> ([K,P_i])_i` has rank 8 over Q(omega) and that the nine Hesse projectors are independent.
10. `prop:hesse-frame` (sum B_J = 0, frame bound (9/10)^2 on W). **Computer-assisted (exact)**: `verify.py`. Independent recheck (tool Part D) from a different polar formula (Ladder.md beta-formula), in Q(beta)(omega): orthonormal polar columns, `V0^* Y` positive definite, `tr(P_i R_Ji) = T/9`, the stationarity identity `sum_i [P_i, R_Ji] = 0`, rows in W, zero sums, Gram entries enclosed to width < 1e-40, rounded to 1e-15, exact inertia. Result: 55 eigenvalues above 41/50; the 55th eigenvalue lies in [0.83184188, 0.83184257]; exactly 55 above 1e-9.
11. `thm:hesse-local` (1) radius 1/270 Frobenius on the input effect tuple; (2) radius 1/50 operator norm on each dual contact ray, arbitrary costs. **Computer-assisted (exact)** through item 10; the rest is a written proof, rederived. Constants: `(10/9)*4*(4/5)/270 = 32/2430 < (1-3/270)/72`; `600 (4/5)^2 (9/2500) = 1.3824 < 1.6084 = 2(81/100)(1-9/2500)^2`. Margins with the true v_H: eps < 1/256.8, operator radius < 0.0218.
12. `cor:hesse-threshold` (v*(E^H) = v_H, hence v_3 <= v_H). **New in this package**: not stated as such in the three sources. Upper bound: written proof from `thm:sharp-polar`(4) by pairing with `(Q_i)`. Lower bound: case eps = 0 of `thm:hesse-local`(1), i.e. the uniform mixture of the 72 polar bases, which uses only the exact zero sum `sum_J L_J = 0` (checked by `verify.py` and by the tool). See decision D1.
13. `thm:polar-stability` (gap eta = 10^-8 forces n = 9, |p_i-1/9| <= 4r/3, rays within operator distance 1/50 of Hesse). **Written proof**, rederived step by step (moment gap, weights, determinant bands, pair counts, cyclic-phase rounding, averaging, Eisenstein lattice, alignment). Every rational comparison is listed in `tab:polar-stability-constants` and checked twice (`constants.py` and tool Part F, written independently from my derivation).
14. `cor:polar-cost` (L(9 - T - eta) <= (1 - v_H)s, in particular 6L <= (1 + 8e-9)s). **Computer-assisted (exact)** because the stable case uses `thm:hesse-local`(2).
15. `rem:old-tube` (1/12000 at 3/4). Stated from `Tube.md`; **not rederived**. Its constants script and the packaged archive were replayed (exit 0). The text says so explicitly.

## Numerical-only items

- `qutrit-hesse-local/rank.py` / `rank.log`: NumPy floating diagnostic. Not replayable here (no NumPy; no installs allowed; `-I -S` blocks site-packages). Not used in any proof. The tool reproduces its eigenvalue counts for the Gram matrix of the L-rows in exact arithmetic at six thresholds (55, 39, 31, 28, 24, 16).
- `qutrit-sharp-polar/check.py`: exact arithmetic, but only consistency tests on examples; the theorem is analytic.

## Gaps and discrepancies found

No mathematical error was found in the three sources. No `[GAP]` marker was needed in the section. Points recorded:

1. `verify.py` checks `Y^*Y = D I` but not that Y is the *polar* factor; that follows from the written Cayley–Hamilton derivation. The tool additionally checks `V0^* Y` positive definite.
2. `verify.py` does not check the stationarity identity `sum_i [P_i, R_Ji] = 0`; the source proves it analytically (maximality of the polar basis). The tool checks it exactly for all 72 triples.
3. The source sharp-polar §3 treats nu = 0 by "equality is required throughout"; the existence claim for nu = 0 needs the strict monotonicity of phi. The section supplies it (`lem:polar-trace`(3), proof of `thm:sharp-polar`(1)).
4. Stale/misleading summary: `MASTER_RESEARCH_LOG.md` line 24 (at `a8257b9`) lists "N22 Sub-target 3: All 9-outcome rank-1 qutrit POVMs at t_3 — Proved in `1/12000` tube around phased SICs". The 1/12000 tube (`Tube.md`) is at visibility **3/4**, not t_3, and only for equal-weight rank-one inputs. The neighbourhood at t_3 is `thm:hesse-local`(1): Frobenius radius 1/270 around Hesse only.
5. `paper/sections/70-restricted.tex` line 181 says `thm:hesse-local` and `thm:polar-stability` "give neighbourhoods of the Hesse measurement at the exact threshold". Only `thm:hesse-local`(1) is a neighbourhood of the measurement. `thm:hesse-local`(2) and `thm:polar-stability` concern dual contact rays (costs), not input measurements. Suggested wording: "Theorem hesse-local(1) gives a Frobenius neighbourhood of radius 1/270 of the Hesse measurement at the exact threshold; Theorems hesse-local(2) and polar-stability exclude strict failure at v_H for contact systems near Hesse."
6. `Sharp-qutrit-isotropic.md` (older note, not used) claims a qualitative uniform neighbourhood of the isotropic cost class via compactness and "the previously certified nine-outcome Hesse POVM neighborhood, which passes for arbitrary costs". That cited neighbourhood concerns input measurements, not contact rays with arbitrary costs. The quantitative replacement is `cor:polar-cost`, which uses `thm:hesse-local`(2). Not used in the paper.
7. Number 72 appears with two meanings: 72 independent triples (polar bases here) and 72 six-ray supports in `Ladder.md` (their complements). Recorded in `rem:72`.

## Replays (all `python3 -ISB`, empty directory, Python 3.15.2)

| Verifier | Exit | Time | Output |
|---|---|---|---|
| `check.py` (from extracted tree) | 0 | 0.18 s | identical to `check.log` |
| `verify.py` | 0 | 0.58 s | identical to `exact.log` |
| `constants.py` | 0 | 0.06 s | identical to `exact.log` |
| `rank.py` | 1 | 0.08 s | ModuleNotFoundError: numpy |
| `certify_tube.py` | 0 | 0.05 s | 37/6786 < 4/711 |
| `verify_clock_84.pyz` | 0 | 7.5 s | all checks passed |
| `tools/polar_constants.py` | 0 | 19.9 s | PASS |

Corruption tests (one rational changed, nonzero exit expected): check.py ×3, verify.py ×4 (+1 positive control: shift 0.831 passes, 0.832 fails, consistent with lambda_55 = 0.831842), constants.py ×3, certify_tube.py ×1, tool ×2. All behaved as expected.

## Decisions for the lead

- D1. Keep `cor:hesse-threshold` (v*(E^H) = v_H, v_3 <= v_H) here, or move it to the introduction/ledger. It is derived in this package, not stated in the sources.
- D2. The section refers to "the certificate appendix" in words and to `tab:claim-ledger`; insert the appendix label if one exists.
- D3. Preamble needs amsmath, amssymb (`\mathfrak`, `\mathbb`), amsthm (`\qedhere`). The section was linted structurally (environments, braces, `\[ \]`, labels) but not compiled: no TeX distribution with packages is installed, and tectonic would need a large download.
- D4. Wording fix in `70-restricted.tex` line 181 (item 5 above).
