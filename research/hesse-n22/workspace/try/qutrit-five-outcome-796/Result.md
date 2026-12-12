# Arbitrary five-outcome qutrit measurements at 199/250

**Exact computer-assisted theorem.** Every qutrit POVM with at most five
effects is projective-simulable at $W=199/250=0.796$, for all ranks and
traces. Thus some mixture of labelled orthonormal bases has effects
$W E_i+(17/250)\operatorname{tr}(E_i)I$.

**Implication at the Hesse target.** A strict contact separator on six rays
at $0.79313>v_H$ must have **all six physical weights greater than 0.1295**.
This improves the previous [0.0736 cutoff](../qutrit-five-filter-primal/Result.md).
More generally, any subcollection of at most five labels with a positive
reweighting of condition number at most $2000/1741$ suffices for the
contact inequality. The full six-contact and Hesse questions remain open.

## Proof

Use the [separation and extreme POVM reduction](../qutrit-pure-cost-exclusion/Result.md#reduction)
with $\alpha=17/250$. A strict failure gives nonzero complementary
positive costs, and every labelled orthonormal basis would have strictly
positive total loss at this parameter. No two effects of rank at least two
can occur because a common ray permits a two-sided perturbation.
A rank-three effect is impossible. Spectral splitting reduces total rank
at most five to the [five-contact theorem at 0.796](../qutrit-six-filter-deletion/Result.md)
([replay](contact.log)).

In the remaining pattern $(2,1,1,1,1)$ let $B$ be the rank-two effect.
Normalize its cost to a pure projector $Z$ and put
$I-B=\sum_{i=1}^4 u_iP_i$, $s=\sum u_i$, $x_i=\operatorname{tr}(ZP_i)$.
The binary tests give trace ratio at most $R_*=1/\alpha-2$ and
$$
 x_i<1-\alpha(3-4\alpha)-2\alpha\sqrt{2(1-\alpha)(1-2\alpha)}
       <\xi=641905/10^6 .
$$
Thus $1=\sum u_i x_i$ gives $s>1.55$.

If $s\ge2.63$, then $\|B\|\le3-s\le0.37$. Apply the
[four-outcome theorem](../qutrit-four-outcomes-830/Result.md) at $0.83$
to the four remaining terms after conjugation by $(I-B)^{-1/2}$.
The [filter estimate](../qutrit-four-filter-primal/Result.md#3-a-condition-on-arbitrary-contact-sets)
from $0.83$ to $0.796$ gives an assigned basis of nonpositive loss.
This use of the four-outcome result requires a simulation of the filtered
measurement. A bound for complementary costs at its contacts alone would
not give that implication.

On $1.55\le s\le2.63$ use the
[ordered calculation for four ordinary labels](../qutrit-pure-cost-exclusion/Result.md#the-conditional-calculation)
with the new constants. For fixed $X=P_i$ with weight $u$, a second
distinct slot $Y=P_j$ of weight $v$ gives conditional expectations
$I-uX-3vY\mapsto B$ and $u+3v\mapsto s$. The unused two weights are at most
one each, so $u+v\ge l-2$ on the band $[l,h]$. On the plane orthogonal
to the pure ray the eigenvalues of $B$ lie between $\max(0,2-h)$ and
$\min(1,3-l)$. The Gram expansions, signed identities, binary and trace
tests and the ternary correction apply as there. Use the
[sharper error estimate](../qutrit-four-outcomes-830/Result.md#five-closed-intervals)
with $81/100$ for each pure-ray inner product, since $(81/100)^2>\xi$.

[replay.py](replay.py) checks all nine adjacent closed bands, 41,048
positive definite Gram matrices by integer elimination, and the final
cost and ternary errors. The smallest certified lower margin in certificate
units is $177471437/10^{12}$. See [exact margins](exact.log) and
[Gaussian integer checks and five rejected mutations](audit.log).
Thus strict loss is impossible in every rank pattern.

Finally apply the filter estimate from $W$ to $0.79313$ with
$M=2000/1741$. Deleting terms of total operator norm at most $259/2000$
leaves a condition number at most $M$. The corresponding deletion cutoff
at $0.794$ is $0.1093$. The [constant checks](constants.log) include the
four-outcome input and both implications.

## Exact replay

First run the [four-outcome replay](../qutrit-four-outcomes-830/Result.md#exact-replay).
Then in this folder use Python 3.10+ and the standard library.

~~~sh
python3 -IS constants.py
python3 -IS ../qutrit-support-descent/replay.py ../qutrit-six-filter-deletion/five.gz 199/250 5
python3 -IS replay.py
python3 -IS audit.py
~~~

## Numerical discovery

The wide [low](low.log), [upper](upper.log) and [2.5 to 2.6](b26.log)
fits missed a positive margin. Narrowing the bands and using the filter
argument sufficed. Fits [2.63 to 2.65](b265.log) and
[2.65 to 2.703](b270.log) are auxiliary numerical diagnostics only.
The former gave a positive estimate, the latter missed.
The integer data are independent of these two attempted extensions.
For the numerical environment of the four-outcome proof, in a separate
copy on macOS, use the following Bash commands. [Packing log](pack.log).

~~~bash
export PYTHONPATH="../qutrit-support-descent:../qutrit-conditional-harmonics:../qutrit-aggregate-bases:../qutrit-beyond755:../qutrit-four-kernels:../qutrit-four-minors:../qutrit-independent-labels:../qutrit-four-gram:../qutrit-mean-fields:../qutrit-color-blocks:../qutrit-gram-stream:../qutrit-weight-five:../qutrit-weight-four:../qutrit-three-weights:../qutrit-anchor-lift:../qutrit-anchor-weights:../qutrit-nested-anchor:../qutrit-schur:../qutrit-gram-higher:../qutrit-cost-quadratic:../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands"
export DYLIB=../qutrit-anchor-weights/scatter.dylib
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o "$DYLIB"
export CONTACTS=6
export PYTHONPATH=../qutrit-six-orbit:$PYTHONPATH
export VIS=.796 XI=.641905 MD=min2 IT=65
for args in '2.6 2.703 upper' '1.55 2.2 low' '2.5 2.6 b26' '2.2 2.3 b23' '2.3 2.4 b24' '2.4 2.5 b25'
do
  set -- $args
  LO=$1 S=$2 SAVE=$3 python capac.py 8 >$3.log 2>&1
  tail -1 $3.log
done
export VIS=.796 XI=.641905 MD=min2 IT=65
for args in '1.55 1.9 b190' '1.9 2.1 b210' '2.1 2.2 b220' '2.50 2.55 b255' '2.55 2.60 b260' '2.6 2.63 b263' '2.63 2.65 b265' '2.65 2.703 b270'
do
  set -- $args
  LO=$1 S=$2 SAVE=$3 python capac.py 8 >$3.log 2>&1
  tail -1 $3.log
done
python pack.py
~~~
