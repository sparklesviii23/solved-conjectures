# Adversarial witness audit

`adversarial.py` uses a separator independent of the column-generation LP. It validates the two-label spectral formula with rational eigenvalue enclosures via Hermitian congruence and exact inertia on the stored Hermitian witnesses. The continuous search uses 1024 Haar-random restarts with adaptive labels, basin hops on 64 elite bases per round, and all six two-column optimizations per Jacobi sweep. It visits every three- and four-label multiset with four fixed-label starts. The observed scores test proposed numerical ceilings. The global certificate ceilings in the zipapp use separate exact proofs.

| Witness | Three-label multisets | Four-label multisets | Basin hops | Jacobi sweeps | Largest observed score minus tested ceiling |
| --- | ---: | ---: | ---: | ---: | ---: |
| Sharp Flagged Hesse | 360 | 210 | 768 | 80 | $1.18\times10^{-14}$ |
| Ququart SIC | 1680 | 1820 | 512 | 60 | $2.00\times10^{-15}$ |
| Coupled Hesse with two flag branches, 11 outcomes | 495 | 330 | 768 | 100 | $5.63\times10^{-7}$ |
| Coupled Hesse with three flag branches, 12 outcomes | 660 | 495 | 768 | 100 | $7.19\times10^{-7}$ |
| Coupled Hesse with one flag branch, 10 outcomes, angle 0.16 | 360 | 210 | 768 | 100 | $5.59\times10^{-7}$ |
| Coupled Hesse with one flag branch, 10 outcomes, angle 0.35 | 360 | 210 | 768 | 100 | $2.14\times10^{-6}$ |
| Coupled Hesse with two flag branches, alternate 11-outcome witness | 495 | 330 | 768 | 100 | $2.59\times10^{-5}$ |
| Polished Hesse with one flag branch, 10 outcomes, angle 0.02 | 360 | 210 | 768 | 100 | $1.04\times10^{-7}$ |
| Polished Hesse with two flag branches, 11 outcomes, angle 0.02 | 495 | 330 | 768 | 100 | $1.40\times10^{-7}$ |
| Polished Hesse with three flag branches, 12 outcomes, angle 0.02 | 660 | 495 | 768 | 100 | $2.01\times10^{-12}$ |
| Polished Hesse with four flag branches, 13 outcomes, angle 0.02 | 858 | 715 | 768 | 100 | $1.38\times10^{-7}$ |
| Same 13-outcome frame, alternate iteration-limited witness | 858 | 715 | 768 | 100 | $1.89\times10^{-15}$ |
| Doubly-flagged bridge, 6 outcomes, angle 0.09 | 60 | 15 | 768 | 100 | $0.08017848$ |
| Two tetrahedra bridge, 8 outcomes, angle 0.09 | 168 | 70 | 768 | 100 | $0.01681251$ |

The Hesse candidate witnesses had slightly higher support scores than originally detected. The 10-, 11-, and 13-outcome polished Hesse witnesses reached $0.7823356985335485$, $0.7823549270856525$, and $0.7823674346203889$ in the independent runs. The 12-outcome witness and the alternate 13-outcome witness agreed with their reported ceilings within numerical resolution. Separate transported witnesses give exact upper bounds for those candidates. The exact structured intervals are independent of these floating-point separation runs. The two unstructured restricted-primal values $0.7762526293$ and $0.7816232073$ were lower bounds for incomplete basis pools. The independent violating basis searches reach witness crossings $0.8564311125$ and $0.7984357201$. For each of the ten candidate ceilings exceeded by more than $10^{-9}$, the zipapp verifies a Gaussian-rational basis whose score exceeds the cap interpreted at the stored precision. Transported examples using copies of Hesse labels share the sharp Hesse ceiling because duplicating a witness matrix introduces no possible new basis score.

## Exact certificate interface

Supply a rational fixture to `python3 -IS /absolute/path/verify_ququart_hunt.pyz /path/to/fixture.json`. Scalar fractions use JSON integers or strings. Complex matrix entries may be pairs `[real,imag]`. The `effects` list is checked for positivity and exact normalization.

For a primal certificate supply a `primal` object with the target `visibility`, a mixture `scale`, and `strategies`. Each strategy gives a nonnegative `weight`, four `labels`, and a rational `unitary` or a skew-Hermitian `chart`. For charts, set `chart_denominator` on the primal object. The verifier checks unitarity, weights, and residual positivity via a finite Pauli basis simulator.

For a dual certificate supply a `dual` object with a Hermitian `witness` list, rational `cap`, and a `majorants` list. Each majorant record gives a sorted label multiset under `labels`, a common Hermitian `matrix` $M$, and scalar `shifts` for the distinct labels in increasing order. The verifier uses Gaussian-rational arithmetic to check $M+s_aI-W_a\succeq0$ and $\operatorname{tr}(M)+\sum_a r_as_a\le\mathrm{cap}$. This certifies an all-basis ceiling and gives a visibility upper bound if the depolarized target score has positive slope.

The strict refutation threshold for a rational fixture is $78233/100000$. Its certified dual visibility upper endpoint must be strictly smaller. No submitted candidate passed this criterion.
