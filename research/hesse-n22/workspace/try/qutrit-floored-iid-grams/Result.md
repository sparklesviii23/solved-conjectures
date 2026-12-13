# Spectral floors for three independent draws

**Floating tests only.** At .79313 the smallest floor with a positive fit and no fresh violations in the first six-label sweep was .30. At .25 two fresh triples had negative score. None of the sixteen nine-label fits had a usable positive gap. No universal endpoint is inferred. Combined with the [analytic obstruction](../qutrit-min-bias-anchor/Result.md) at every floor from .09 to .35 for the prescribed anchor tests, these results give no overlap for the two proposed methods.

## Setup

This uses the [conditional cost Grams](../qutrit-iid-global-mean/Result.md) without a global mean variable. The payoff search is restricted to local triples that may fail all constant, binary and assigned ternary tests. If the floor is d and an ordinary two-dimensional cost block has coordinates \(a,b,c+ig\), the exact conic constraint is
\[
  \|(a-b,2c,2g)\|_2\le(1-2d)(a+b).
\]
It is equivalent to \(A_i\succeq d s_i I\) on the complementary plane. [floor.py](floor.py) changes the leading coordinate of each of the three Lorentz cones. The row cost traces sum to one. Equal-label constraints are retained.

Write \(x_{jk}=\operatorname{tr}P_jP_k,\ J_{jk}=\mathbf1_{j=k},\ H=\sum_i p_i^2\) and \(\nu=\mathbb E x_{jk}^2-1/6\). The extra terms are
\[
 q_i(1/6+\nu_0-x_{jk}^2),\quad q_i(1/N-J_{jk}),
 \qquad
 q_i\in\{s_i^2,\ 2\operatorname{tr}A_i^2-s_i^2,\ (1-2d)^2s_i^2-(2\operatorname{tr}A_i^2-s_i^2)\}.
\]
Each q is nonnegative. Taking the two opposite slots independently from i proves nonpositive mean for \(\nu\ge\nu_0\) with at most N labels. The six-label runs also include \(q_i(.168-J_{jk})\), since the previously proved [weight window](../qutrit-six-weight-window/Result.md) handles the interior. Outside the window, one \(3p_i\) differs from .5 by at least .1. Cauchy applied to the other five gives \(H\ge.168\). At most five labels give \(H\ge1/5\). No such extra term is used at N=9.

## Initial tests

The oracle uses conic linear optimization and conditional-gradient searches, so it can miss adverse costs. Each fitted margin is only the value of a finite training problem. A fresh row means its geometry is absent from the model's training rows. Negative scores below −1e−7 are counted. The floor is imposed exactly in the formula and to solver accuracy in the saved data.

| N | d | training margin | fresh negatives | minimum fresh score |
|---|---:|---:|---:|---:|
| 6 | .05, .10, .15, .20 | below 1e−7 | no stress | — |
| 6 | .25 | .003920 | 2 / 518 | −.001744 |
| 6 | .30 | .006874 | 0 / 511 | .001968 |
| 6 | .35 | .009095 | 0 / 503 | .006586 |
| 6 | .40 | .010043 | 0 / 494 | .009096 |
| 9 | .30, .35, .40, .45 | below 1e−7 for every defect floor | no stress | — |

The nine-label defect floors were .03, .01, .003 and .001, tested for each d. A preliminary .35 model failed [2 of 493 fresh tests](six35-fresh.log). The next six- and nine-label fits included the 38 lowest-scoring geometries from that test. The next fresh sample used a different seed. See [six-label sweep](sweep6.log), [nine-label sweep](sweep9.log), [minimum at .25](s25-fresh.log), [minimum at .30](s30-fresh.log) and [score replay](audit.log). A negative local score does not supply a resolving frame or a counterexample to N22.

## Replay

From this directory use Python 3.11 or later with NumPy, SciPy and Clarabel. First re-evaluate all saved scores. The remaining commands regenerate the initial sweep. Solver-dependent results can vary.

~~~sh
export PYTHONPATH=../qutrit-iid-global-mean:../qutrit-iid-cost-grams:../qutrit-matrix-game-six:../qutrit-pure-anchor-envelope:../qutrit-anchor-game:../qutrit-coherent-anchor:../qutrit-six-adaptive-library
python3 audit.py
python3 floor.py six35 .35 6 0 32 3
python3 floor.py six10 .1 6 0 32 3
python3 stress_floor.py six35 8 19730 1 24
python3 sweep.py six 3
python3 sweep.py nine 3
~~~
