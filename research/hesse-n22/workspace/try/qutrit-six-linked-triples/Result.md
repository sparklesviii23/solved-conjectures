# Linking marked and unmarked triples at six contacts

**Floating-point negative results.** Three runs at $V=0.79313$ missed a positive margin. They do not prove an upper bound or invalidate the [two marked regions](../qutrit-six-marked-certificate/Result.md). One run deliberately tests a known positive region.

Let the marked effect be $B=aZ$ with $Z$ a rank-one projector and $a\in[a_l,a_h]$. Its complementary cost is arbitrary. Let $X,Y$ be two distinct ordinary contact projectors with weights $u,v$. For the three remaining ordinary labels,
$$
 \sum_k w_k W_k=I-uX-vY-B,\qquad
 \sum_k w_k=3-u-v-\operatorname{tr}B .
$$
Use the conditional pair system in [the prior calculation](../qutrit-six-anchor-kernels/Result.md). Add independent ternary assignments on three ordinary labels using the positive tests at the same visibility.

To link the systems let $M(X,Y,W)$ be a matrix kernel from a positive Gram block, homogeneous-linear in $W$. Write $M(T)$ for the last-slot evaluation. Since it is positive on rank-one projections, linear extension is positive on every positive semidefinite matrix. Consequently
$$
 M(I)-uM(X)-vM(Y)-a_h M(Z)
 \preceq\sum_k w_k M(W_k)\preceq
 M(I)-uM(X)-vM(Y)-a_l M(Z).
$$
For kernels independent of the last ray use the scalar mass relation instead. Multiply a difference by $uv$ and pair with the first cost. On summation, the marked pair side uses $uv$ while the unmarked triple side uses $uvw$. An unordered pair has two orientations. An unordered triple has six, including the three choices of its omitted index. Expanding the oriented sums gives the displayed difference with no additional coefficient. Both systems use their own assignment balance equations. [join.py](join.py) identifies the Gram coefficients used in both calculations.

A [floating-point check](trans.log) compares 1,323 substitutions of the degree-ten terms on a random complex input, including direct summation over an orthonormal basis for $M(I)$. This is a check of the substitution routine, not a proof of all program details.

| Mark interval | Other weights | Search log |
|---|---|---|
| 0.68 to 0.72 | 0.40 to 0.52 | [Known positive window missed](jpos.log) |
| 0.70 to 0.72 | 0.1295 to 0.72 | [No margin](j72.log) |
| 0.85 to 0.90 | 0.1295 to 0.90 | [No margin](j9.log) |

Run the following on macOS with NumPy, SciPy, the earlier numerical modules and a C compiler, in a copy preserving the adjacent folders.

~~~sh
bash search.sh
~~~

The [pure mark tests](../qutrit-six-pure-moments/Result.md) use the same sum with a different enclosure for the last term.
