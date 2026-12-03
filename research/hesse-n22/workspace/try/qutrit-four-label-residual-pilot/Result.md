# Four-label responses on conditioned seven-ray geometries

This pilot asks whether a mixture of labelled orthonormal bases can meet visibility $3/4$ using only four of seven available labels. The mixture may depend on the ray geometry. For each used label $i$, let $E_i$ be its mean effect, $P_i$ its ray projector, and $Q_i=I-P_i$. Checking $Q_i E_i Q_i\preceq [(1-v)/3]\operatorname{tr}(E_i)Q_i$ simultaneously gives a response to every tuple of PSD costs supported on the corresponding planes. Unused labels have zero effect. Label indices below start at zero.

## Exact result on the archived triple obstruction

The four labels **0, 2, 5, 6** of [the archived seven-ray geometry](../qutrit-three-ray-selflock/Result.md) admit a mixture at **visibility $4/5$** for every supported cost. The earlier verifier gives a strict conditioning witness for these seven rays and a separate separating cost for each of the 35 distinct-label ternary blocks. It also gives a seven-label response. The new mixture uses four rational blocks, including one with a repeated label.

The same mixture gives **visibility $3/4$** when each of the four projectors moves independently by at most **$3/100$** in operator norm. The other three rays may be chosen arbitrarily. For a fixed effect of trace $t$, the center certificate gives $\|Q_i\sqrt{E_i}\|\le\sqrt{t/15}$. Moving the projector by $d$ increases this norm by at most $d\sqrt{t}$. The checker verifies $\bigl(\sqrt{1/15}+3/100\bigr)^2\le1/12$ by rational arithmetic.

The checker reconstructs each block as three positive Hermitian slots of equal trace whose sum is a scalar identity. Its docstring derives why these are mixtures of labelled orthonormal bases in dimension three. The central result and perturbation bound use exact integer ray coordinates and rational matrix arithmetic. [Certificate](certificate.json) · [Checker](verify.py)

## Exact result on the conditioning boundary

Take an orthonormal basis $e_0,e_1,e_2$. Suppose the available rays include $(e_0\pm e_1)/\sqrt{2}$ and three rays $(e_0+z_j e_2)/\sqrt{2}$, where $|z_j|=1$ and the convex hull of the three phases contains the origin. Any further rays are arbitrary. **Four of the five specified rays suffice at visibility $3/4$ for every supported cost.** Each of the four selected projectors can also move independently by $1/125$ in operator norm. This family includes the exact failure of the old trace-and-volume weighting at [boundary-0](../qutrit-close-k7/Result.md).

To select the four labels, keep the antipodal phase pair in the $e_0,e_1$ plane. In the $e_0,e_2$ plane, take the endpoints of the largest cyclic gap among the three phases. The three gaps sum to $2\pi$, so the largest is at least $2\pi/3$. A gap greater than $\pi$ would put all three phases in an open semicircle, contradicting the convex-hull assumption. This includes coincident and antipodal endpoint cases. Changing the phase of $e_2$ makes the selected pair $e^{\pm i\theta}$ for $\pi/3\le\theta\le\pi/2$. The choice of labels uses only the geometry.

The checker verifies an all-cost response at visibility $4/5$ at nine rational values of $t=\tan(\theta/2)$ from $4/7$ to $1$. For either moving ray, the projector distance between $t,u$ equals $|t-u|/\sqrt{(1+t^2)(1+u^2)}$. The nearest center on this mesh costs at most $(3/112)(49/65)$ in projector distance. Adding $1/125$ leaves the total below $3/100$, the radius paid for by the central margin. This covers the closed interval, including angles between centers. [Rational interval certificates](family_certificates.json) · [Family checker](family_verify.py) · [Exact replay and mutation log](verification.log)

## Float comparison on three archived geometries

Each subset search optimized the unrestricted labelled-basis mixture on four selected labels at $v=3/4$. The reported margin is the common **absolute eigenvalue slack** in the four compressed effect inequalities. It has different units from visibility. A passing count uses the numerical threshold $10^{-8}$.

| Geometry | Four-label subsets with positive margin | Best subset | Best margin |
|---|---:|---|---:|
| Archived triple obstruction | 17 / 35 | 0, 2, 5, 6 | 0.01342915 |
| Unique conditioning weights, `boundary-0` | 6 / 35 | 0, 1, 3, 4 | 0.02027614 |
| Both proposed weighted averages fail, `box` | 9 / 35 | 2, 4, 5, 6 | 0.00706399 |

The three winning solves reported `Solved`. Across all subsets, 91 reported `Solved` and 14 reported `AlmostSolved`. The two weighting counterexamples and their exact scope are documented in the [earlier checkpoint](../qutrit-close-k7/Result.md). [Numerical scan](scan.py) · [Full numerical log](scan.log)

## Replay

Set `D` from the Hesse workspace root.

```sh
D="$PWD/try/qutrit-four-label-residual-pilot"
(cd /tmp && python3 -IS -B "$D/verify.py" --mutations)
(cd /tmp && python3 -IS -B "$D/family_verify.py" --mutations)
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B "$D/scan.py"
```

The exact checkers use the Python standard library. The numerical scan uses NumPy, SciPy, Clarabel and the adjacent archived lock solver. Its package versions appear in `scan.log`.

## Next test

On the remaining archived seven-ray geometries, especially cases with conditioning number exactly two, optimize the best of all 35 four-label subsets at visibility $3/4$. A proposed universal four-label selection rule needs to work for every admissible geometry. One admissible seven-ray example with exact separating costs for all 35 quartet mixture problems would disprove that strengthening. Each quartet can have its own separating cost. In that case the full seven-label mixture is still available. Positive samples instead motivate a geometric selection rule and a proof on a continuous region, as in the largest-gap construction above. The universal seven-ray claim and the unrestricted $3/4$ target remain open.
