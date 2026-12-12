# Two unequal six-contact regions above the Hesse visibility

**Exact computer-assisted theorem.** Suppose $\sum_{i=1}^6 a_iP_i=I$ for rank-one qutrit projections, with $A_i\succeq 0$ and $A_iP_i=0$. After any relabelling, either row suffices.

| One weight $a_1$ | Each of the other five weights | Verified lower gap in certificate units |
|---|---|---|
| $[0.68,0.72]$ | $[0.40,0.52]$ | $6353061/10^{12}$ |
| $[0.70,0.78]$ | $[0.40,0.50]$ | $17917199/10^{12}$ |

In either case there is a basis of projectors $R_b$ and a labelling $i_b$, repetitions allowed, with
$$
 \sum_{b=1}^3 \operatorname{tr}(A_{i_b}R_b)
 \le \frac{20687}{300000}\sum_{b=1}^3 \operatorname{tr} A_{i_b}.
$$
Thus visibility $79313/100000>v_H$ works under either weight condition. The costs can have arbitrary ranks, directions and traces on the complementary planes. The gaps are in the polynomial certificates. They give no increment to visibility.

For example, the profile $(0.70,0.46,0.46,0.46,0.46,0.46)$ lies outside the [central window](../qutrit-six-weight-window/Result.md), and with equal cost traces it misses the [previous moment cut](../qutrit-six-cost-moment/Result.md) because $0.70^2+5(0.46)^2=1.548<1.65$. This profile is realizable. Take $e_3$ as the first ray, and the five columns $(1,\zeta^j,\sqrt{0.3}\,\zeta^{2j})/\sqrt{2.3}$ with $\zeta=e^{2\pi i/5}$ as the others. The geometric sums vanish in the off-diagonal entries of the resolution.

This is a contact theorem. The general six-contact and unrestricted qutrit cases remain open. The [five-outcome theorem](../qutrit-pure-cost-exclusion/Result.md) has no weight restrictions.

## Proof and replay

[Derivation](Details.md) · [independent verifier](replay.py) · [exact log](exact.log). There are 10,535 positive definite Gram matrices and 334 signed rank identities per region. The proof uses all five other slots through conditional moments. It allows bases assigned entirely to labels other than the distinguished one.

The first candidate for the first region had a positive numerical estimate. Its [exact residual check](rejection.log) failed. Congruence corrections to the positive matrices reduced the numerical residual. A new integer file passed the unchanged test. The negative control checks that the original file fails specifically on the gap. A separate [finite-field audit](audit.log) tests 360 contraction identities on a rational complex frame by summing all 120 permutations of the ordinary slots. This is a diagnostic of the algebra. The [first region](band.json.gz) and [second region](high.json.gz) are checked directly by rational arithmetic.

From this directory use Python 3.10+ and the standard library with assertions active. The first command checks both regions. The last checks [two redundant subregions](extras.log).

~~~sh
python3 -IS replay.py
python3 -IS reject.py
python3 -IS audit.py
python3 -IS replay.py slice.json.gz part.json.gz
~~~

See the [discovery code and logs](../qutrit-six-marked-resolution/Result.md), including unsuccessful tests and the candidate repair. The solver is unnecessary for verification.
