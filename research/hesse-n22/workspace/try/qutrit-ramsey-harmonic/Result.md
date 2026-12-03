# Clock + pair floor, Ramsey squeeze, CP² harmonic bound: comparative verdict

**None of the three levers proves the universal 3/4 statement, and none reduces it.** Each ended in a definite negative with exact supporting checks. Archived folders were not modified. Status labels: **exact** (rational or outward-rounded interval arithmetic, replayed by `verify_ramsey_harmonic.pyz`), **float** (floating-point numerics only).

## 1. The 120-basis library (84 clocks + 36 pair bases)

| Frame | 84 clock | 36 pair | 120 both | Status |
|---|---:|---:|---:|---|
| Hesse | 0.793128 | 0.683013 | 0.793128 | float; pair value is `(1+√3)/4`, exact in the archive |
| Two-pair record | 0.764556 | 0.724531 | 0.786511 | float |
| Reducible 2,2,1,1 leader | 0.772266 | 0.772744 | 0.773752 | float |
| Reducible 2,2,1,1 leader, exact centre | | | **≤ 773759/1000000** | **exact** (`libraries/reducible-120-dual.json.gz`) |
| Three near-double clusters | 0.779383 | 0.756091 | 0.813460 | float |

- **Decisive question answered: no.** The 120-basis library does not stay above 0.785 or above the Hesse value. On one exact frame its visibility is at most 0.773759 over every relabelling.
- Pair bases repair the two-pair collision (0.7646 to 0.7865) but add only 0.0015 at the reducible frame.
- Global CMA-ES on the 120-basis value (8 starts, 4,500 evaluations; `libraries/lib120_search_120.log`): lowest 0.774040, in the reducible 2,2,1,1 neighbourhood. Two Hesse-type starts returned to 0.79313. The certified 0.773759 is below every search value, so the floor found is about 0.7738, a margin of about 0.024 over 3/4.
- Pair-only library (8 starts, 2,500 evaluations; `libraries/lib120_search_36.log`): lowest search value 0.687687. That is above the Hesse value 0.683013, so the search did not converge and the pair-only floor is at most 0.683013. Pair bases alone are below 3/4.
- New verifier `libraries/verify_120.py`: clock enclosures reuse the archived `verify_clock`; each pair basis is enclosed by a residual-over-gap bound using the exact eigenvalues `±s, 0` of `P_i − P_j`.

## 2. Antipodal-Bloch test `Psi` (worker report: `libraries/Clock-pair-bloch-psi.md`)

- **The premise was false.** On isotropic Hesse, `max_i Psi(psi_i)` changes sign at `(3+√6)/8 ≈ 0.681186`, not 3/4 (exact). With pair normals: `(1+√3)/4 ≈ 0.683013` (exact). The value 3/4 appears only when the two vectors in `u^⊥` are not required to be orthogonal.
- Numerical infimum over adversarial contact tuples: 0.683013, at isotropic Hesse (float, 13 runs, several unconverged).
- Proved bound: `v_Bloch ≥ 1/(1+2m) ≥ 1/3`.
- The m = 63/100 tuple scores in (0.799, 0.8) (interval); the two-pair record frame 0.9307 (float).

## 3. Ramsey squeeze (worker report: `ramsey/Ramsey-clique.md`)

- Combinatorics hold: a frame failing the single-triple test has no blue triangle, hence a red K₄ by R(3,4) = 9 and at least 16 red edges by Mantel (exact, 49 checks).
- **No reduction.** The edge bound is attained by an explicit tight frame with blue graph K₄,₅ (exact). Forced red mass is 1.95 against a budget of 9; a red K₄ in C³ is unconstrained; Hesse is all red. The failing set is open and contains every SIC.
- By-products, proved and exact-checked: three sharp one-triple pass criteria (`D ≥ 7889/11264`; `Σ t_i² ≤ (39 − 6√11)/64`; a spectral test).
- Float: the two-pair record frame passes the single-triple test (`V_polar = 0.858`), so it is hard only for the clock library.

## 4. CP² harmonic bound (worker report: `harmonic/Harmonic-orthogonality.md`)

- Orthogonality averaging operator: eigenvalues `λ_k = (−1)^k/(k+1)` (proved; exact-checked to `k = 12`).
- **Best universal bound with no dependence on the number of outcomes: `v = 3/10`** (proved; moments exact-checked).
- Any basis measure with uniform one-point marginals certifies at most `1 − 1/√n`: 2/3 on Hesse. Worst case over tuples is exactly 5/12 (proved).
- Low-degree reweighting caps at 0.7345 on Hesse for degree ≤ 3 (float). Set-measure (double-cap) arguments give no positive universal value (proved).

## Verdict

| Lever | Outcome |
|---|---|
| 120-basis library | Floor about 0.774; certified ≤ 0.773759 on one frame. Above 3/4, below Hesse. No proof. |
| Antipodal-Bloch | Tops out at 0.683 on Hesse. Dead for 3/4. |
| Ramsey + Parseval | True but slack. No reduction of the frame space. |
| CP² harmonic | Proves 3/10. Cannot reach 3/4 at low degree. |

## Replay

~~~sh
python3 -IS verify_ramsey_harmonic.pyz
~~~

Runs the three workers' exact checks and the 120-basis certificate from the bundled data. `build_verifier.py` rebuilds it; the archived `verify_primal.py` is copied into the bundle unchanged.
