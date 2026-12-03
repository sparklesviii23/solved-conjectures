# Statement 2 checkpoint — stopped December 2, 2026

**Verdict.** Statement 2 remains open. Stop pursuing the three formulas as implemented. The optimized polar-plus-anchored library still has no observed failure in this search. CPU only. No search job remains active.

| Status | Test | Lowest visibility found | Outcome |
|---|---|---:|---|
| float | Combined library, 41 direct searches | 0.76884034 | 0 below 0.75 |
| float | A, volume-polar mixture plus one steered anchor correction | 0.68698232 | 121 of 261 below 0.75 |
| float | B, ridge cancellation, nonnegative clipping and the determinant fallback | −0.48536278 | 144 of 261 below 0.75 |
| float | C, trace-weighted polar and optimized anchored payoffs, equal total component weights | 0.71169920 | At least 114 of 261 failed on an explicit sampled cost |

**float.** The 41 starts comprised the ten worst saved cases, the library barrier, and 30 fresh starts. Each received 40 geometry proposals scored by the combined conic solver. The 261 formula-test records comprise 220 saved geometries and 41 search endpoints, with possible overlaps. C's minimum includes targeted fixed-trace polishing. Its failure count is from the initial sweep. Negative visibility for B is the raw value of one construction's leakage score. All 42 two-label choices lose on the costs used to disprove C. [Search checkpoints](adversaries.jsonl) · [Rule evaluations](rules.jsonl) · [Polished costs](polish.json)

**exact.** A rational-projector example has a unique admissible conditioning witness, condition number exactly two, and two zero weights. Every repeated label loses on one cost. Rule C has visibility strictly below **0.747** there. [Witness](counterexample.json) · [Checker](verify.py)

**exact.** On a second explicit geometry, for **every** admissible conditioning witness, both the weighted polar payoff and the weighted mean of optimally rotated anchored payoffs give visibility **below 0.73** on the same cost. All repeated labels lose. The triple masses here are proportional to the product of conditioning weights, squared triple volume, and sum of the three cost traces. Any global convex split between these two averages therefore fails. The individual mixture blocks remain available to a solver that can choose their masses independently. [Witness and bounds on weights](box.json) · [Checker](verify_box.py)

**exact verification.** The first checker verifies the conditioning sandwich and the forced weights, encloses the polar factors, evaluates anchored losses using the two-dimensional Hermitian discriminant, and checks all repeated-label inequalities. Uniqueness follows because axial mass is at least one half on every ray and strictly larger on the final two. At condition number at most two, equality forces the axial eigenvalue to be one half and the two transverse eigenvalues to be one quarter. The off-diagonal equations determine the remaining weights. The second checker bounds every admissible weight using nonnegative combinations of the necessary inequalities $u^*S u\le2v^*S v$ for unit vectors, then bounds each triple's signed contribution over that box.

From the project root, replay the saved certificates without starting a search.

~~~sh
exp="$PWD/try/qutrit-close-k7"
(cd /tmp && python3 -IS "$exp/verify.py" --mutations)
(cd /tmp && python3 -IS "$exp/verify_box.py" --mutations)
~~~

The search, formula sweep and optional cost-polish entry points are search.py, rules.py and polish.py, run from this folder with NumPy, SciPy, Clarabel and CVXPY. No universal construction or counterexample to the optimized library was obtained before stopping.
