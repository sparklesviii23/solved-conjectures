# A pure-cost cut for rank-two effects

**Exact necessary condition.** In the [contact separation](../qutrit-three-quarters/Result.md) at $v=79313/100000$, suppose a nonzero cost has rank one. Rescale to make it $F=ff^*$ with $\|f\|=1$. At every other positive contact $P_j$ let $s_j$ be the trace of its cost in this normalization and $x_j=\operatorname{tr}(F P_j)$. Put $\alpha=(1-v)/3$. Strict loss on every assignment implies
$$
 x_j < 1-\alpha(3-4\alpha)-\alpha\left[(1-\alpha)s_j+2(1-2\alpha)/s_j\right]
 \le \xi
$$
with $\xi=1-\alpha(3-4\alpha)-2\alpha\sqrt{2(1-\alpha)(1-2\alpha)}<0.637415$.

Indeed assign one column to $j$ and both others to the pure cost. Its best total cost is at most
$$
 1+s_j-\lambda_{\max}(F+s_jP_j)
 =\tfrac12\left(1+s_j-\sqrt{(1-s_j)^2+4s_jx_j}\right),
$$
since $A_j\preceq s_j(I-P_j)$. This must exceed $\alpha(2+s_j)$. Rearranging, squaring and applying AM–GM gives the bounds. All traces are positive under strict loss.

Consequently any effect $B$ of the maximizing POVM attached to this pure cost has
$$
 1=\sum_j a_j x_j<\xi(3-\operatorname{tr} B),\qquad \operatorname{tr}B<1.4312,
$$
where the other effects have been spectrally split as $a_jP_j$. Here $BF=0$ and all effects sum to $I$. In particular the pure cost is automatic when the maximizing effect has rank two, because the cost vanishes on its support and cannot vanish everywhere. The conclusion also applies at $v_H$ since a strict separator there remains strict at the larger test visibility.

[Exact endpoint log](binary.log). The check is standard-library only.

~~~sh
python3 -IS binary.py
~~~

## Restricted search with four other contacts

A possible rank pattern for an extreme five-label maximizer is one rank-two effect and four rank-one effects. [pure.py](pure.py) keeps the rank-two effect as the residual $3B=3I-\sum_j u_jP_j$ with $u_j=3a_j$ and imposes $Bf=0$. Thus in a word with an edge incident to $f$, a summed ordinary vertex appearing exactly once with weight $u_j$ can be contracted by $\sum_j u_jP_j f=3 f$. The ordinary labels are averaged over injections. The pure cost is treated as an explicit projection. Ternary assignments using the pure label and those using only ordinary labels have separate balance constraints.

[hard.py](hard.py) tests further nonnegative factors $3-u_j$, $0.638-x_j$ and the residual positive matrix. The lower bound $\sum_j u_j>4.7$ follows from the pure-cost cut. The [small](test6.log) and [larger](test10.log) numerical searches and the [extra](extra.log) and [extended](e10.log) localizers gave no positive margin at 0.79313. These are exploratory negative results. The five-label case with a rank-two maximizer is not settled by the cut.

Use the earlier numerical environment and the [six-slot modules](../qutrit-six-orbit/Result.md). The compiler command is for macOS.

~~~sh
export PYTHONPATH="../qutrit-support-descent:../qutrit-conditional-harmonics:../qutrit-aggregate-bases:../qutrit-beyond755:../qutrit-four-kernels:../qutrit-four-minors:../qutrit-independent-labels:../qutrit-four-gram:../qutrit-mean-fields:../qutrit-color-blocks:../qutrit-gram-stream:../qutrit-weight-five:../qutrit-weight-four:../qutrit-three-weights:../qutrit-anchor-lift:../qutrit-anchor-weights:../qutrit-nested-anchor:../qutrit-schur:../qutrit-gram-higher:../qutrit-cost-quadratic:../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands"
export DYLIB=../qutrit-anchor-weights/scatter.dylib
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o "$DYLIB"
export CONTACTS=6
export PYTHONPATH=../qutrit-six-orbit:$PYTHONPATH
for k in 6 8 10
do
  SAVE=test$k python pure.py $k 6 6
done
for v in .3 .65 .75 .78
do
  VIS=$v SAVE=bound$v python pure.py 6 6 6
done
D=6 LO=4.7 TR=3 SAVE=extra python hard.py 8 6 6
D=6 LO=4.7 TR=3 VIS=.75 SAVE=extra75 python hard.py 8 6 6
D=6 LO=4.7 TR=3 CH=1 SAVE=e10 python hard.py 10 8 6
~~~
