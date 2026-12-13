# A marked qutrit effect of trace at least 49/100

**Exact computer-assisted result.** Let $B+\sum_{i=1}^{5}u_iP_i=I$ with $B\succeq 0$, $\operatorname{tr} B\ge 49/100$, $u_i\ge0$ and rank-one qutrit projectors $P_i$. Let the costs satisfy $A_i\succeq0$, $A_iP_i=0$, $A_B\succeq0$, $A_B B=0$. Suppose $B$ has rank two or $A_B$ has rank at most one. There is an orthonormal basis of projectors $R_b$ with a labeling $j(b)$, possibly repeated, such that
$$
 \sum_{b=1}^3 \operatorname{tr}(A_{j(b)}R_b)\le
 \frac{20687}{300000}\sum_{b=1}^3\operatorname{tr} A_{j(b)}.
$$
This is the contact inequality at $0.79313>v_H$.

A cost of zero gives the inequality by using its label three times. If an ordinary weight is zero the [five-outcome result](../qutrit-five-outcome-796/Result.md) suffices. In the remaining case $A_B$ is rank one. Rescale it to trace one. Set $s=3-\operatorname{tr}B$. The [existing certificates](../qutrit-six-pure-moments/Result.md) cover $s\le2.50$. The [pair reduction](../qutrit-six-pure-support/Proof.md) and [cost calculation](../qutrit-six-pure-extended/Proof.md) apply unchanged to the two new closed intervals.

| $s$ | Data | Verified lower gap in units of $10^{-12}$ |
|---|---|---:|
| 2.50 to 2.505 | [retry](retry.json.gz) | 7396691 |
| 2.505 to 2.51 | [d12510](d12510.json.gz) | 3047183 |

The [checker](../qutrit-six-pure-extended/replay.py) deducts both rounding errors. These gaps are in the units of the certificates. They do not measure visibility. The [coverage test](coverage.py) checks the endpoints and all 16,228 positive blocks. See [exact log](coverage.log) and [corruption tests](audit.log). From this directory with the sibling checker installed, run

~~~sh
python3 -IS coverage.py
python3 -IS reject.py
~~~

**Numerical discovery.** The [single interval](d1251.log) and the [first shorter run](d12505.log) missed. Increasing the iteration budget from 95 to 145 on the first half gave a positive estimate after 124 iterations. The [second half](d12510.log) reached a positive estimate earlier. Both candidates required separate checks of the equality residuals and the final packed integers. See [retry](retry.log), [first correction](fixretry.log), [second correction](fix12510.log), and [discovery commands](search.sh).

In the six-outcome rank-two reduction the gap now has $0.1295<\|B\|\le\operatorname{tr} B<0.49$. The case of six general rank-one effects and the unrestricted Hesse theorem remain open.
