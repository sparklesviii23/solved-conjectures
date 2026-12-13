# A rational enclosure of the minimum on the symmetric face

**Exact.** Use the [symmetric face](../qutrit-pure-symmetric-cone/Result.md), the same [435 coefficients](../qutrit-pure-symmetric-cone/coeff.json) in units of $10^{-10}$, $V=0.79313$ and $\alpha=(1-V)/3$. Three prices sum to one. Over all tuples on that face with nonnegative shifted loss on every assignment, the minimum $m$ of the quadratic score satisfies

$$
  0.00357936792488\le m <0.00357936792490 .
$$

The upper example has strictly positive loss. The enclosure also holds for the infimum under strict loss. The lower bound previously proved was $0.003$. This certificate uses Python integers and rational arithmetic throughout the acceptance checks. See also the [extension to arbitrary costs on a repeated ray](../qutrit-pure-anchor-repeated/Result.md). Neither result resolves all pairs.

## Lower bound

Use the notation of the symmetric proof. Set $w=4u/3$, $W=1+w^2$, $x=w^2/W$, $r=2v-1$, $a=p/2$, $b=(1-t-p)/2$ on the unit cube in $(u,v,t,p)$. Write $l,m_2$ for the diagonal entries of the matrix $M$ there, $h=a-\alpha$, $H=h^2-a^2d^2$, $D=\det M-a^2d^2/4$, $B=1-2a-\alpha$. The binary and ternary tests proved in that report give $H\ge0$, $h\ge0$ and

$$
 4D+2Bh+2B\sqrt H\ge0,\qquad
 2l+h+\sqrt H\ge0,\qquad 2m_2+h+\sqrt H\ge0 .
$$

For any positive rational $\theta$, $2B\sqrt H\le B^2\theta+H/\theta$ by a square, whatever the sign of $B$. Use this bound in the first test, and the same bound at $B=1$ after doubling the last two. Also $\sqrt H\le h$. This gives the polynomial necessary conditions of [nets.py](nets.py). Multiply them by $W^2$ to clear the denominators. Their separate degrees are at most $(4,1,2,2)$. The score minus the claimed lower bound is multiplied by $W^5$ and has degrees at most $(10,6,2,2)$ as in the original proof. The code uses tensor interpolation over the rationals and degree elevation to put them on that common grid.

On a box let $Q$ denote the transformed score difference and $G_i\ge0$ the necessary tests. Find nonnegative integer multipliers such that all Bernstein controls of
$$
     z_0 Q - \sum_i z_i G_i
$$
are nonnegative. When $z_0=0$ require **strict** positivity of all controls, excluding the box. Otherwise the score bound follows there from the nonnegativity and partition of unity of the Bernstein basis. One multiplier can serve many controls at once. The floating LP in [discover.py](discover.py) selects multipliers and a subdivision direction. The two checkers do not use that program.

The root nets for $Q$ and $-G_i$ round down to multiples of $2^{-52}$. Each split rounds the de Casteljau means down, preserving lower bounds. The code tree in [sharpest.json](sharpest.json) contains the threshold and a full binary subdivision. An internal node gives a coordinate and both children. A leaf gives the sparse list of integer multipliers or the index of a single unit multiplier. The [plain replay](plain.py) uses lists of Python integers and checks each control individually.

The [packed replay](replay.py) works in base $2^{128}$ with a bias of $2^{62}$ in each digit. Initial digits lie in $[0,2^{63})$. Addition before a mean cannot carry into an adjacent digit. A mask removes bits from adjacent digits after division by two. The sum of multipliers is less than $2^{60}$, so the final sign comparisons with the bias removed cannot carry either. The checker compares the first split in every direction against list arithmetic. [Both](sharpest-check.log) [replays](plain.log) check 2,677 leaves, with 1,529 using combinations. The [search](sharpest.log) is numerical.

## Upper example

Take $r=1$, $b=0$, $t=21229669/50000000$, $a=(1-t)/2$ and $w=4716892131892243/3906250000000000$. The ordinary labels have identical costs. Every assignment is therefore either constant or binary. The two constant losses are positive and [upper.py](upper.py) verifies the two positive binary shifts and both strict plane determinants. It evaluates the score using exact fractions. [Check](upper.log).

## Replay

Run here with the adjacent symmetric-cone and pure-quadratic-guard folders from the same commit, in Python 3.10+ without optimization.

~~~sh
python3 -IS replay.py sharpest.json
python3 -IS plain.py sharpest.json
python3 -IS upper.py
~~~

For discovery only run the following in a scratch copy with NumPy and SciPy.

~~~sh
python discover.py .00357936792488 sharpest 1
~~~
