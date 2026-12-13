# Alternate scalar proof and replay for the pure-cost bounds

The [correlation theorem](../qutrit-pure-volume-correlation/Result.md) uses a distinct-draw inequality from the [previous proof](../qutrit-pure-triple-sharp/Result.md). Here is a shorter alternative that uses only the single-triple and pair results of that proof. It yields the same four guarantees. The [exceptional-set extension](../qutrit-pure-spectral-tail/Result.md) has its own two interval calculations.

**Analytic reduction.** For the active minimum-purity mixture with $5\le n\le8$, write $t$ for purity and $A=\sum p_i^2$, $B_3=\sum p_i^3$. Under failure, $t>3/8$. Indeed if $t\le3/8$, the active row identity implies $p_i\le t\le3/8$, so $A\le3/8$. We claim
\[
 A-2B_3\ge (1-2A)/16 .
\]
For $A\le5/16$ apply weighted Cauchy with weights $1-2p_i$ to the values $p_i$. This gives $A-2B_3\ge(1-2A)^2/(n-2)\ge(1-2A)/16$. Otherwise $A-2B_3\ge A/4>(1-2A)/16$. Thus
\[
 3(1-t)(1-2A)\ \ge\ 2(1-3A+2B_3).
\]
The left side is the contribution of the distinct triples to the average sum of the three squared chordal distances. The probability of a distinct triple is half the right side. Hence one such sum is at least two, a contradiction.

**Second exact check.** This gives $f=1/2-t\le1/8$ for all four rows. With $d=1/2-b$ and the earlier projection inequalities, [audit.py](audit.py) covers this enlarged domain in $(d,f)$ coordinates by subdivision into four children. On $[l,r]\times[u,v]$ use the determinant lower bound $D=(1/2-r)(l^2+u/2)$ and $k\ge(27D-6v)/(2D)$. A box must have positive denominator and violate the required strict inequality (3) of the correlation theorem, unless the projection inequality already excludes it. The comparison is by squaring only when the target for the square root is nonnegative. At support five the code uses $K=2$ and the safe upper enclosure $.94281$ for $2\sqrt2/3$ in the radical.

[Checked output](audit.log). From this directory use Python 3.10+ without optimization. These four scripts use standard-library arithmetic.

~~~sh
python3 -IS ../qutrit-pure-volume-correlation/verify.py
python3 -IS audit.py
python3 -IS ../qutrit-pure-spectral-tail/verify_tail.py
python3 -IS ../qutrit-pure-spectral-tail/audit.py
~~~

The two pure-cost covers share the determinant identity and the written projection argument. The finite checks do not replace these mathematical steps. The unrestricted Hesse theorem remains open.
