# Variance and simultaneous deletion tests for six contacts

**Exact consequences.** Suppose $\sum_{i=1}^6 a_iP_i=I$ with nonnegative
weights and rank-one qutrit projectors, $A_i\succeq 0$, $A_iP_i=0$.
Let $s_i=\operatorname{tr}A_i$. Assume strict positive loss on every
labelled orthonormal basis at $V=0.79313$, with shift $\alpha=(1-V)/3$.
The same restrictions therefore hold for strict loss at $v_H<V$.
Then
$$
       \boxed{\quad a_i>0.13174,\qquad a_i+a_j>0.38715\quad(i\ne j).\quad}
$$
This strengthens the [five-outcome deletion bound](../qutrit-five-outcome-796/Result.md).
The [four-outcome theorem](../qutrit-four-outcomes-830/Result.md) is used
for the pair bound. Both results require arbitrary outcome ranks.

## One deleted label

All prices are positive by a constant assignment. Assigning one column
$P_j$ to $j$ and both others to $i$ gives $s_j/s_i<R=1/\alpha-2$.
Fix a label of weight $a$ and projector $X$, put $x_j=\operatorname{tr}(XP_j)$
and $q_j=\operatorname{tr}(XA_j)$ for the remaining labels.
For $a<1$, applying the five-outcome theorem at $W=0.796$ to the remaining
effects conjugated by $I+hX=(I-aX)^{-1/2}$ gives
$$
 \sum_{j\ne i} a_j h^2 x_j q_j
 > \gamma\sum_{j\ne i} a_j s_j(1+t x_j),
 \quad h=1/\sqrt{1-a}-1,\quad t=a/(1-a),\quad
 \gamma=(W-V)/(3W).
$$
Indeed strict loss holds on the simulating mixture, and the original costs
kill the unfiltered rays. The previous deletion theorem gives $a>0.1295$.
Use $q_j\le s_j(1-x_j)$, $K=\gamma/h^2$ and $z=(1-Kt)/2$.
Let $\mathbf E$ average over $j\ne i$ with probabilities $a_j/(3-a)$.
Then $\mathbf E x=m=(1-a)/(3-a)$ and
$$
 z^2-K>\frac{\mathbf E [s(x-z)^2]}{\mathbf E s}
  \ \ge\ \frac{(m-z)^2}{\mathbf E s\,\mathbf E(1/s)}
  \ \ge\ (m-z)^2\frac{4R}{(R+1)^2}.
$$
The second step is weighted Cauchy. For the last, rescale all prices into
$[1,R]$, average $s+R/s\le1+R$, and apply AM-GM.
[thresholds.py](thresholds.py) proves the opposite inequality on
$[0.1295,0.13174]$ by 224 adjacent rational intervals. It uses
$K=\gamma(1-a)(1+\sqrt{1-a})^2/a^2$, which decreases with $a$.

## Two labels

Write $a\le b$ for their weights, $x$ for their squared overlap and
$r=0.3868$. If $b\ge r$ the pair claim already follows. Otherwise the
norm of the deleted sum must exceed $r$ by the four-outcome filter theorem.
The two-column Gram determinant test gives
$$
 abx>(r-a)(r-b).
$$
Thus $a+b>r$ and $r(a+b-r)>ab(1-x)$.
Merge the smaller label into the larger one and simulate the resulting
five-outcome POVM at $W$. Write $s_b$ for the receiving price.
Taking expected loss and using $A_b\preceq s_b(I-P_b)$ gives
$$
 a(1-x)>\gamma(a+b+(3-a-b)/R).
$$
Since $b>r/2$ and $R>1$, substitution gives
$a+b>r+(\gamma/2)(r+(3-r)/R)>0.38715$.

~~~sh
python3 -IS thresholds.py
~~~

[Exact comparisons](thresholds.log). The two underlying outcome theorems
have separate replay commands in their linked reports.

## Numerical tests of the stronger restrictions

**Floating only.** [cuts.py](cuts.py) uses the single deletion formula,
multiplied by $a^2/h^2$ after moving the right side to the left. It weakens
the resulting subtraction using $(1+\sqrt{1-a})^2\ge4-3a$.
For fixed $i$ the lower bound is summed over all other slots, so a
nonnegative multiplier depending on a second slot can multiply that whole
sum. In the triple representation include the second slot once and the
third slot with multiplicity four. For the pair test, if $a,b\ge l/3$,
$$
 abx\ge(r-a)(r-b)-\left(\frac{1-r}{1-l/3}\right)^2
                  ((a+b)/2-l/3)^2 .
$$
For $a,b\le r$ use the deletion result. For opposite sides the right side
is nonpositive. If both exceed $r$, apply AM-GM and the monotonicity of
$(t-r)/(t-l/3)$ on $[r,1]$ in the tested ranges $l/3<r$.
The program also uses $a+b\ge r$ and the ordinary complementary minor.
The largest run adds the [three-ray bound](../qutrit-determinant-columns/Result.md)
$\sum_{\rm pairs} x_{ij}>4\alpha(1-\alpha)$ for every triple.
The scalar moment cuts use the
[second weight moment](../qutrit-six-weight-moment/Result.md) and
[price moment](../qutrit-six-cost-moment/Result.md).

[Full range](all.log), [weights in 1/3 to 2/3](mid.log) and
[larger basis](large.log) missed positive margins. Their weight floor in
the general search was the previous $0.1295$. These runs do not exclude
a better certificate or supply a counterexample. To repeat on macOS with
the preceding numerical environment use Bash in a disposable copy.

~~~bash
export PYTHONPATH="../qutrit-support-descent:../qutrit-conditional-harmonics:../qutrit-aggregate-bases:../qutrit-beyond755:../qutrit-four-kernels:../qutrit-four-minors:../qutrit-independent-labels:../qutrit-four-gram:../qutrit-mean-fields:../qutrit-color-blocks:../qutrit-gram-stream:../qutrit-weight-five:../qutrit-weight-four:../qutrit-three-weights:../qutrit-anchor-lift:../qutrit-anchor-weights:../qutrit-nested-anchor:../qutrit-schur:../qutrit-gram-higher:../qutrit-cost-quadratic:../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands"
export DYLIB=../qutrit-anchor-weights/scatter.dylib
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o "$DYLIB"
export CONTACTS=6
export PYTHONPATH=../qutrit-six-orbit:$PYTHONPATH
export PYTHONPATH=../qutrit-six-weight-window:../qutrit-six-cost-moment:../qutrit-six-weight-moment:$PYTHONPATH
IT=49 TOL=2e-8 SAVE=all EXTRA=6 BOX=4 python cuts.py 4 8 6 4
IT=49 TOL=2e-8 SAVE=mid LEFT=1 RIGHT=2 EXTRA=6 BOX=6 python cuts.py 4 8 6 4
IT=49 TOL=2e-8 SAVE=large EXTRA=6 TRIO=6 BOX=4 ANG=1 python cuts.py 4 12 10 6
~~~
