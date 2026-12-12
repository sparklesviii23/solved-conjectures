# Arbitrary four-outcome qutrit measurements at 83/100

**Exact computer-assisted theorem.** Every qutrit POVM with at most four
outcomes, with no restriction on the effect ranks or traces, has a simulation
by a convex combination of labelled orthonormal bases at visibility $W=83/100$.
The simulated effects are $W E_i+(17/300)\operatorname{tr}(E_i)I$.
Together with the [merged flag obstruction](../qutrit-merged-flag-witness/Result.md)
this bounds the universal four-outcome visibility in
$[0.83,0.830795972920)$.

## Separation and interval reduction

Apply the [separating-cost reduction](../qutrit-pure-cost-exclusion/Result.md#reduction)
at $\alpha=(1-W)/3=17/300$. A strict failure gives an extreme maximizing
POVM and positive semidefinite costs with $A_iE_i=0$. On every labelled
orthonormal basis the total of
$\operatorname{tr}(A_i R)-\alpha\operatorname{tr} A_i$
would be positive. Here $R$ denotes a column projector. No cost vanishes.
A rank-three effect is impossible and two effects of rank at least two
would allow a two-sided perturbation on a common ray. Splitting the
nonzero effects spectrally handles total rank at most four by the
[four-contact certificate at 0.833334](../qutrit-six-filter-deletion/Result.md)
([replay](contact.log)).

For ranks $(2,1,1,1)$ let $B$ be the rank-two effect, normalize its cost
to a pure projector $Z$ and put $I-B=\sum_{i=1}^3 u_iP_i$ with ordinary
rank-one projectors $P_i$. Write $s=\sum u_i$, $x_i=\operatorname{tr}(ZP_i)$.
The binary and constant tests in the linked reduction give price ratio
$R_*=1/\alpha-2$ and
$$
 x_i<1-\alpha(3-4\alpha)-2\alpha\sqrt{2(1-\alpha)(1-2\alpha)}
       <\xi=696261/10^6 .
$$
Thus $1=\sum u_i x_i$ implies $s>1.436$.

When $s\ge 2.4$, remove $B$. Its norm is at most its trace $3-s\le 3/5$.
The three remaining terms have sum $S=I-B$ of condition number at most $5/2$.
Conjugation by $S^{-1/2}$ makes them an orthonormal basis measurement.
Use the [filter estimate](../qutrit-four-filter-primal/Result.md#3-a-condition-on-arbitrary-contact-sets)
from visibility one to $W$, which contradicts strict loss.
[constants.py](constants.py) verifies the inequality by squaring positive sides.

## Five closed intervals

For $s\in[1.436,2.4]$ use the
[ordered-pair proof for three ordinary labels](../qutrit-four-filter-primal/Result.md#2-one-rank-two-effect-and-three-rank-one-effects)
and the [full Gram and sign expansions](../qutrit-pure-cost-exclusion/Result.md#the-conditional-calculation).
In particular, conditional on $X=P_i$ with weight $u$, a uniform second
slot $Y=P_j$ of weight $v$ gives conditional expectations
$I-uX-2vY\mapsto B$ and $u+2v\mapsto s$. The unused weight is at most one,
so $u+v\ge l-1$ for each lower endpoint $l$. Positivity of $B$ and
$B\preceq I-Z$ give the same conditional tests. Each interval certificate
is checked including its upper and lower endpoints.

The following sharper error accounting is used in this and the accompanying
five-outcome proof. In the notation of the
[residual proof](../qutrit-pure-cost-exclusion/Result.md#exact-residual-bound),
let $\tau=\operatorname{tr} T_2$, $L=\sum T_i-\tau I$,
$r_i=\operatorname{tr}T_i-\tau$, $\bar r=\sum r_i/3$ and
$D_i=((\bar r-r_i)I-L)/3$. Bound the norm of each $D_i$ **after** forming
the polynomial. Use the same determinant reduction of identity terms as
in the linked proof. Each directed inner product involving the pure ray
has modulus at most $21/25$ since $(21/25)^2>\xi$. Charge each occurrence
of such a factor at that radius. The other scalar and outer factors have
norm at most one.

Let $e$ be the largest of the three upper bounds. Adding $D_i+eI$ to
each $T_i$ makes all three positive with common trace $\tau+3e$ and sum
$(\tau+3e)I$. They are now a positive mixture of triples of basis projectors.
The checker takes the smaller of two rigorous charges.

* Leave the cost residual as it was and add $2e(2R_*+1)$, since each
  correction lies between $0$ and $2eI$.
* Incorporate $D_i+\alpha r_i I$ into the coefficient paired with cost
  $A_i$, then charge the remaining $eI$ by $We(2R_*+1)$. Indeed
  $\operatorname{tr}D_i=-r_i$.

Each charge includes the corresponding absolute cost residual. The
first two prices are at most $R_*$ and the pure price is one.
[replay.py](replay.py) checks 23,352 positive definite Gram matrices by
integer elimination and all five corrected margins. The minimum lower
margin in certificate units is $188821383/10^{12}$. The
[previous estimate](loose.log) on the first candidate gave a negative
lower bound and was inconclusive. The [exact log](exact.log) and
[Gaussian integer and mutation checks](audit.log) give the final results.

## Consequences for larger frames

For any finite resolving frame at $V=0.79313>v_H$, deleting effects of
combined norm at most $0.3868$ suffices if at most four labels remain.
The same limits at $0.794$ and $0.796$ are $0.3832$ and $0.3747$,
respectively. This is the same filter estimate with starting visibility
$0.83$. The remaining effects may be split into spectral slots sharing
a cost and then merged. See [constant checks](constants.log).
The unrestricted qutrit theorem is still open.

## Exact replay

~~~sh
python3 -IS constants.py
python3 -IS ../qutrit-support-descent/replay.py ../qutrit-six-filter-deletion/four.gz 416667/500000 4
python3 -IS replay.py
python3 -IS audit.py
# Optional diagnostic of the former bound
python3 -IS loose.py
~~~

## Floating discovery

The following Bash commands use the numerical environment of
[the four-outcome search](../qutrit-four-filter-primal/Result.md). Run
in a separate copy on macOS. The numerical fit and [packing](pack.log)
are independent of verification. Platform differences may change the fit.

~~~bash
export PYTHONPATH="../qutrit-support-descent:../qutrit-conditional-harmonics:../qutrit-aggregate-bases:../qutrit-beyond755:../qutrit-four-kernels:../qutrit-four-minors:../qutrit-independent-labels:../qutrit-four-gram:../qutrit-mean-fields:../qutrit-color-blocks:../qutrit-gram-stream:../qutrit-weight-five:../qutrit-weight-four:../qutrit-three-weights:../qutrit-anchor-lift:../qutrit-anchor-weights:../qutrit-nested-anchor:../qutrit-schur:../qutrit-gram-higher:../qutrit-cost-quadratic:../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands"
export DYLIB=../qutrit-anchor-weights/scatter.dylib
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o "$DYLIB"
export CONTACTS=6
export PYTHONPATH=../qutrit-six-orbit:$PYTHONPATH
export VIS=.83 XI=.696261 MD=min2 IT=65
for args in '1.436 1.55 b155' '1.55 1.65 b165' '1.65 1.8 b180' '1.8 2.1 b210' '2.1 2.4 b240'
do
  set -- $args
  LO=$1 S=$2 SAVE=$3 python capac.py 8 >$3.log 2>&1
  tail -1 $3.log
done
python pack.py
~~~
