# Arbitrary exceptional costs in the strongly biased regime

**Exact with rational checks.** Let $E_i$ be a finite qutrit resolution of the identity and $A_i\succeq0$ with $A_i E_i=0$. Give label $i$ probability $\operatorname{tr} E_i/3$. A zero cost wins by constant assignment. Otherwise, on labels of positive mass, let $\epsilon_i$ be the second largest eigenvalue of $A_i$ divided by its trace. Set $V=79313/100000>v_H$.

In any row of the [checked table](tail.log), let $\eta$ be the exceptional probability and $U$ the pure-cost guarantee. If
\[
  \Pr\{\epsilon_i>(U-V)/(1+2U)\}\le\eta,
\]
some labelled orthonormal basis has nonpositive total cost after subtracting $(1-V)\operatorname{tr}A_i/3$ at every slot. Hence it also wins at $v_H$. There are no restrictions on the costs within the exceptional set other than the original contact hypothesis.

| Exceptional probability allowed | $U$ | Maximum fraction outside that set |
|---:|---:|---:|
| .01 | .935 | 14187/287000 |
| .04 | .92 | 12687/284000 |
| .075 | .90 | 10687/280000 |
| .10 | .88 | 8687/276000 |
| .125 | .85 | 5687/270000 |
| .15 | .82 | 2687/264000 |
| 1/6 | .798 | 487/259600 |

These extend the [uniform result](../qutrit-pure-volume-correlation/Result.md) in a different direction. In particular any strict contact separator at Hesse must have $\sum_i(\operatorname{tr}E_i/3)\epsilon_i>.00512$. Indeed all sixteen tail inequalities in the full table must fail. Integrate their lower bounds on the quantile function, taking the largest fractions first. The checker sums each successive increase in exceptional probability times the corresponding decreasing cutoff. This leaves intermediate-bias cases open.

## Proof

Take top eigenprojectors $Z_i$ on the retained labels. As in the [determinant correlation proof](../qutrit-pure-volume-correlation/Result.md), a pure-cost guarantee at $U$ suffices by domination with prices $(1-2\epsilon_i)\operatorname{tr}A_i$. Take a minimum-purity mixture $\rho$ of the retained projectors, with eigenvalues $a\ge b\ge c$ and purity $t$. If $t\le1/2$ that proof gives at least .9391. If $t=1$ all retained top projectors agree and their effects are supported on one plane of trace two, impossible since the retained total trace exceeds two.

Suppose $1/2<t<1$, and put $g=t-1/2$. Then $a>t>b\ge c$, since $a\ge t$ and equality requires a uniform nonzero spectrum. For $C=\rho-tI$, all retained unit top eigenvectors $z_i$ obey $z_i^*Cz_i\ge0$ by first variation. Therefore $C^{-1}$ is nonpositive on $z_i^\perp$. Indeed, in the eigenbasis of $C$, the positive-coordinate squared modulus of a vector $y\perp z_i$ is at most
\[
 \frac{(t-b)|z_{i2}|^2+(t-c)|z_{i3}|^2}{|z_{i1}|^2}
 \left(\frac{|y_2|^2}{t-b}+\frac{|y_3|^2}{t-c}\right).
\]
The first factor is at most $a-t$. The retained effects are supported on these orthogonal planes. The omitted effects have total trace at most $3\eta$, so
\[
 \operatorname{tr}C^{-1}
 =\frac{(3t-1)g}{(a-t)(t-b)(t-c)}
 \le\frac{3\eta}{a-t},\qquad
 (3t-1)g\le3\eta(t-b)(t-c).                                      \tag{1}
\]

Assume no basis gives the pure guarantee at $U$. On the active support the equality $\operatorname{tr}(\rho Z_i)=t$ permits reduction to at most eight directions by Carathéodory. Obtain $B$ as in [verify_tail.py](verify_tail.py) by using $\ell=.095$ in the three-label test of the determinant correlation proof. Its projection observation gives $b<B$. Indeed $t-b\ge(a-b)/2$ and $B<1/2$. The three-label argument only needs $0<\ell<1/4$ and the verified deletion and purity bounds.

The determinant $\Delta=abc$ equals $b((1/2-b)^2-g/2)$. The checks below first ensure $\Delta>0$ throughout the remaining region, so no rank-two boundary has been dropped. The determinant-weighted estimate (2) in the earlier proof applies with $f=-g$. The same algebra works because $1-6f>0$ and $k=27/2+3g/\Delta>0$. For the grouped off-diagonal coefficient, if the distinguished eigenvalue $c'$ exceeds $3/4$, use $|a'-b'|\le1-c'$ for the other two. Then
\[
 c'(1-3c')^2+(3-4c')(a'-b')^2\ge(3/4)(5/4)^2-(1/4)^2>0.
\]
Thus no upper bound of $2/3$ on $a$ is needed. The distinct probability is at most $42/64$ for eight or fewer directions. Jensen and the triple test therefore require
\[
 7/4-7g/2-(1+6g)/(8k)+\sqrt{12(1-U)\,6\Delta\,64/42}<9U^2/4 .       \tag{2}
\]
Both exact checks contradict this inequality.

## Replays

Use standard Python 3.10+ and assertions.

~~~sh
python3 -IS ../qutrit-pure-volume-correlation/verify.py
python3 -IS verify_tail.py
python3 -IS audit.py
~~~

[First check](tail.log) bounds $(b,g)$ on rectangles $[l,r]\times[u,v]$. Clip the endpoints using $0\le ac\le r(1-l)$. The lower bound $A=\max(0,(1/2-r)^2-v/2)$ on $ac$ gives $c\ge A/(1-l)$. Iterating $c\ge A/(1-l-c_{\rm lower})$ tightens it. Discard boxes violating $c\le b$ or (1). Every remaining accepted box has $lA>0$. For $k$ use $\Delta\le r((1/2-l)^2-u/2)$, and for the square root use $lA$. Check the reverse strict sign of (2) with the square root rounded down.

[Second check](audit.log) uses $(b,c)$ instead. On the ordered triangle $g=2((1/2-b)^2-(1-b-c)c)$ is convex and nonincreasing in both coordinates. Its lower-left value bounds it above, and the supporting tangent there gives a lower bound. Discard using (1) and the eigenvalue order, then use product bounds for $\Delta$ and a squared comparison for (2). Both checks use rational arithmetic and abort on unresolved boxes. [pilot.py](pilot.py) is only a floating-point exploration.
