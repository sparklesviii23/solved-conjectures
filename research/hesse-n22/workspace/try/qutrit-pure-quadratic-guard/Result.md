# Two local failures on a common horizontal line

**Exact negative results.** Two proposed 435-coefficient functions fail the pointwise condition in the [pure-anchor argument](../qutrit-pure-anchor-envelope/Result.md) at $V=0.79313$. The second failure escaped both a search over 8,558 retained geometries and a separate lifted search. The examples below are local triples of costs. They do not form a counterexample to the Hesse conjecture.

## Exact data

Let $\alpha=(1-V)/3$. In the ordered basis $e_0,e_1,e_2$, take the costs
$$
 A_0=t[e_0],\qquad A_\pm=a[h_\pm]+b[e_2],\qquad b=(1-t)/2-a,
$$
where $[v]=vv^*$,
$$
 q_\pm=\sqrt{x}e_0+\sqrt{1-x}\,e^{\pm i\phi/2}e_1,\qquad
 h_\pm=\sqrt{1-x}e_0-\sqrt{x}\,e^{\pm i\phi/2}e_1,\qquad
 \cos\phi=r,\quad 0\le\phi\le\pi .
$$
Each cost is positive semidefinite and $A_\pm q_\pm=0$. The horizontal directions lie on the same complex line. The parameters in the table are integers in units of $10^{-6}$.

| Candidate | $x$ | $r$ | $t$ | $a$ | $l$ | $k$ |
|---|---:|---:|---:|---:|---:|---:|
| next | 598752 | −256458 | 202697 | 315764 | −69015 | −86842 |
| edge | 224146 | −1000000 | 124273 | 416370 | 124171 | 0 |

All basis assignments have strictly positive shifted loss. Constant assignments give $V$ times the relevant positive price. For two labels $i,j$ with prices $p,q$, assigning $i$ once and $j$ twice requires checking
$$
 A_i-A_j+((V+\alpha)q-\alpha p)I\succ0.
$$
For an anchor and an ordinary label this splits into a scalar and a two-by-two matrix. For the two ordinary labels the absolute value of either nonzero eigenvalue of the difference is $a\sqrt{2x(1-x)(1-r)}$.

For an assignment using all three labels, let $E_i$ be the two-dimensional compression of each basis projector to the first plane. Then $\sum E_i=I_2$. With $M_0=t[e_0]$ and $M_\pm=a[h_\pm]-b I_2$, the unshifted loss is
$$
 2b+\sum_i\operatorname{tr}(M_i E_i).
$$
Take
$$
 Y=\begin{pmatrix}l&k\\ k&\alpha-2b+10^{-5}-l\end{pmatrix}.
$$
The exact test verifies $M_i-Y\succ0$ using both diagonal entries and the determinant. The cross term in the two ordinary determinants is $-2ka\sqrt{x(1-x)(1+r)/2}$. The shifted loss is at least $2b+\operatorname{tr}Y-\alpha=10^{-5}$. This verifies feasibility of both local examples.

The [integer lists](coeff.json) give the candidate coefficients in units of $10^{-10}$. [certify.py](certify.py) evaluates the diagonal-cost, equal-latitude restriction of the [quadratic features](../qutrit-pure-quadratic-envelope/features.py). The five radial weights are Chebyshev polynomials of degrees zero to four at $2x/0.637415-1$. The first 135 entries use the cost monomials $t^2,ta,tb,a^2,ab,b^2,0$, each multiplied by the three factors $x-1/3,\sqrt{x(1-x)}\,r,(1-x)/2$ and doubled, with six further zero entries per radial weight. The next 192 entries use the negative squared profiles on $(t,a,b,0)$ and its first radial multiple, with multipliers $r,1/2,2r^2-1$. The last 108 use negative squared profiles on $(t,a,b)$ with the real harmonics of a unit complex number, $T_{i-2j}(r)$ for $3\le i\le6$, $0\le j\le i/2$. Each profile list starts with single coordinates and then takes their pairwise differences and sums.

The checker bounds square roots by integer square roots at denominator $10^{14}$. Both the score and the determinant are affine in the respective radicals. The [exact upper scores](exact.log) are below $-0.026$ for the first candidate and $-0.00065$ for the second. Run

~~~sh
python3 -IS certify.py
~~~

## Numerical discovery

Starting from the [lifted candidate](../qutrit-pure-quadratic-envelope/b7.log), [guard.py](guard.py) added repeated labels, common horizontal lines and boundary cases. Its [new fit](next.log) failed on [one of 6,170 retained rows](stress.log). This led to extra tests and [another fit](edge.log). A [fresh search](facets.log) reported zero misses on 8,558 retained rows. The [separate lifted test](liftcheck.log) retained 710 of 1,024 geometries with no observed miss. These are conditional numerical checks. The solvers can skip rows and the searches do not cover the full domain.

[symmetric.py](symmetric.py) directly optimizes on the two-dimensional compression above. It gave negative values for [next](smnext.log) and [edge](smedge.log). In the second example the two horizontal vectors are antipodal. Perturbing the parameters into the strict feasible set gave the rational witnesses. [export.py](export.py) compares the restricted formula against the general feature implementation before rounding. See the [agreement log](export.log). The following numerical commands require NumPy, SciPy, Clarabel and the sibling search directories. Use a separate copy to avoid changing archived candidates.

~~~sh
export PYTHONPATH=../qutrit-pure-quadratic-envelope:../qutrit-anchor-game:../qutrit-coherent-anchor:../qutrit-six-adaptive-library:../qutrit-pure-anchor-envelope
python guard.py ../qutrit-pure-quadratic-envelope/b7 next 7 5 6 2 1 5 24 198 >next.log
python fresh.py next 1355 5 10 stress >stress.log
python prolong.py next edge 7 5 6 2 1 5 16 842 >edge.log
python face.py edge 4876 4 10 facets >facets.log
python ../qutrit-pure-quadratic-envelope/bound.py edge 10 7 523 5 6 2 1 >liftcheck.log
for k in next edge;do python symmetric.py $k 250 >sm$k.log 2>&1;done
python export.py
~~~
