# Can a single pure cost support a separating six-tuple?

**Numerical search at 0.79313.** No positive separating value was found. The [exact trace bound](../qutrit-six-pure-moments/Result.md) leaves open small rank-two effects. This experiment targets that interval. It also permits the marked effect to degenerate to rank one.

Take $A_0=s_0 e_0e_0^*$ and $B=\operatorname{diag}(0,a,b)$ with $a\ge b\ge0$. Fix $t=a+b$. The five ordinary rays and weights come from the rows of
$$
 U\operatorname{diag}(1,\sqrt{1-a},\sqrt{1-b}),\qquad U^*U=I_3.
$$
This preserves the identity resolution during optimization. For each configuration use the [assignment game](../qutrit-anchor-game/Result.md), with the sum of the six prices set to six. It maximizes the least shifted loss over the allowed assignments, including constants, over complementary PSD costs. A strictly positive value for all assignments would be a candidate obstruction. The restricted game uses all binary assignments and only those distinct triples that contain the pure label. This restriction can only increase the value.

The outer optimizer uses the derivative of the polar normalization and a quadratic penalty on ordinary weights below 0.1295. The penalty guides the search. It does not impose a hard lower bound. The logs show the penalized objective first and the raw game value next. The [derivative test](grad.log) compares analytic directional derivatives with finite differences at three scales. Numerical sensitivities are visible in the smallest differences.

| Trace | Restricted game | All assignments |
|---|---:|---:|
| 0.19 | −0.03028330 | −0.02795942 |
| 0.35 | −0.02877832 | −0.02819897 |
| 0.46 | −0.02751417 | |
| 0.50 | −0.02982286 | |

These are [recomputed values](audit.log) on the saved frames. The two columns use independently optimized configurations, so their order at a fixed trace has no implication for a fixed-frame comparison. The largest identity residual was below $1.6\cdot 10^{-15}$. There were 36 [restricted](basic.log) and 10 [all-assignment](all.log) starts including real starts. Neither the global optimum nor a uniform negative margin follows from these runs.

With NumPy, SciPy, Clarabel and the adjacent modules present, replay the saved frames with

~~~sh
export PYTHONPATH=../qutrit-anchor-game:../qutrit-coherent-anchor:../qutrit-six-adaptive-library
python audit.py
~~~

Run `bash search.sh` to regenerate the data in a separate copy. The [pair envelope](../qutrit-pure-anchor-envelope/Result.md) tests necessary local conditions for the restricted game.
