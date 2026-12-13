# Equality on a regular cycle

Use the notation of [Result.md](Result.md). For the cycle without axis remainders, the largest simulable visibility is strictly greater than $V=v_H$ except when
$$
 m=3,\qquad x_0=x_1=x_2=1/2,\qquad (z_0z_1z_2)^3=-1 .
$$
These exceptional measurements are Hesse up to a diagonal unitary and label permutations. The argument includes the upper bound.

## A supporting functional

The binary case follows from its stronger bound. For $m\ge3$ work in the nine real coordinates given by two diagonal triples and the three real coherences. Take the set of attainable twirled measurements in these coordinates, restricting the coherences to be real. Add the cone allowing each coherence to be decreased by an arbitrary nonnegative amount. This closed convex set is the sum of a compact convex set and a closed cone. A point of it with nonnegative coherences is attainable by independent within-group relabeling. The set has full dimension since all triples of nonnegative diagonal vectors summing to $\mathbf1$ are available with zero coherence, by a computational basis measurement and label randomization.

Suppose the cycle has no simulable visibility greater than $V$. At $V$ the target lies on the boundary of this set, since all its coordinates are continuous in visibility. A nonconstant supporting functional, maximized there, can be written
$$
 \sum_{i=0}^2 (H_i\cdot D_i+s_i F_i),\qquad s_i\ge0 .
$$
The diagonal coefficients are defined up to adding the same vector to every $H_i$. The signs follow from downward closure. Any convex representation attaining the maximum must use only maximizers with positive weight. A strict reduction in a coherence with $s_i>0$ is impossible.

In the polytope interpolation of the main proof, if all vertices used are noncentral LP records, the same interpolation gives the higher visibility $79313/100000$. Hence some central record is used with positive weight. Its arithmetic-mean construction has positive weights on every ordered double assignment and on the cyclic real basis. Undo all reductions and consider that seven-template mixture, which can only increase the functional. Thus all seven templates must individually maximize the functional.

## The weights on the coherences coincide

Write $(a,b,c)$ for the squared moduli of the single column with double edge 0 and single edge 1 in the central construction. These entries are positive and satisfy
$$
 3ab<c,\qquad 3a<bc .
$$
Both signs are checked in the exact field in [center.py](center.py). For a nearby triple $(a',b',c')$ of sum one, the double and single formulas give feasible coherences
$$
 f(a',b',c')=(\sqrt{a'b'}+\sqrt{3c'})/2,\qquad
 j(a',b',c')=\sqrt{b'c'} .
$$
At the given column these bounds dominate the two coherences used by the central template. They too maximize the functional, by its nonnegative coefficients. Differentiating along $(1,0,-1)$ therefore gives
$$
 \Delta+s_0 f'+s_1 j'=0,\qquad
 \Delta=(H_1-H_0)\cdot(1,0,-1),
$$
$$
 f'=(\sqrt{b/a}-\sqrt{3/c})/4>0,\qquad j'=-\sqrt{b/c}/2<0 .
$$
For the reversed assignment with double edge 1, use single column $(c',b',a')$ and the same parameter change in the primed triple. Both the single-minus-double diagonal coefficient and the coordinate displacement change sign. Thus $\Delta+s_1 f'+s_0 j'=0$. Subtracting proves $s_0=s_1$. Cyclic shifts give equality of all three.

If these coefficients were zero, varying the single column locally in the full simplex would force every $H_h-H_g$ to be a multiple of $\mathbf1$. Comparing the two orders of the same pair forces that multiple to vanish, since their group masses are $(2,1)$ and $(1,2)$. The functional would be constant. Consequently all three coherence coefficients are positive.

## The Hesse witness fixes the diagonal coefficients

First consider the Hesse measurement itself. Its nine unit-ray projectors are denoted by $P_i$. For any assignment of a basis to three labels the score $\sum_{j=1}^3 \langle u_j,P_{i_j}u_j\rangle$ is at most $T/3$. Indeed if their span has dimension at most two, bound all three projectors by the projector onto their joint span, giving at most two. Otherwise the three labels are distinct and not collinear. Their Gram matrix $G$ has unit diagonal, squared off-diagonals $1/4$ and determinant $3/8$. To see the determinant, use unnormalized columns. Two on one edge and one on another give determinant modulus $|1-\omega|=\sqrt3$. One on each edge gives the modulus of one minus a cube root, which is either zero or $\sqrt3$. Three on one edge would span at most a plane. Column normalization divides the squared determinant by eight.

Thus $2G$ has the same eigenvalues as $R$ in the central construction, by trace, trace of the square and determinant. The positive definite $B$ commutes with $R$ and $BRB=2TI$. The identity $\operatorname{tr}(RB)=2T$ is checked in [center.py](center.py). Hence $\operatorname{tr}\sqrt G=\sqrt T$. The diagonal entries of $\sqrt G$ coincide, since it is a polynomial of degree at most two in $G$ by interpolation on the spectrum and both $G$ and $G^2$ have constant diagonal. Write $H=(\sum_j P_{i_j})^{1/2}$. The polar decomposition gives $\operatorname{tr}(P_{i_j}H^{-1})=\sqrt T/3$. Therefore $P_{i_j}\preceq(\sqrt T/3)H$ by rank one. Summing the three column bounds gives the claimed $T/3$.

The noisy Hesse POVM has score $1+2v$, equal to $T/3$ at $V$. This proves the upper bound. In the compressed coordinates this functional is
$$
 \sum_i (h_i\cdot D_i+F_i),\qquad h_i=(e_i+e_{i+1})/2.
$$
Every central double assignment and every local variation used in the derivative argument is available in this Hesse model at order three. The central mixture attains the upper bound, so the Hesse functional maximizes on the very same six assignments. This comparison uses only these common templates, even if the original order or phases are different.

Let $s>0$ denote the common coefficient of the putative supporting functional. Subtract $s$ times the Hesse functional. The difference is purely diagonal. Both functionals are stationary on the same local variations of the single column with all its coordinates positive. Hence every difference $(H_h-s h_h)-(H_g-s h_g)$ is a multiple of $\mathbf1$. The difference functional has the same value on all six templates. By switching the order of the pair, that multiple must be zero. Thus, up to a constant, the original functional is exactly $s$ times the Hesse functional on these coordinates.

## Equality forces the parameters

On the target cycle at $V$ the diagonal part of the Hesse functional is fixed because $\sum_i(x_i+1-x_{i+1})=3$. The sum of the coherences is at most
$$
 V\sum_i \frac{x_i+1-x_{i+1}}2=\frac{3V}2 .
$$
Equality is necessary since the active double templates have score $T/3$, and equality requires $x_i=1-x_{i+1}$ for every edge. The odd cycle forces $x_i=1/2$ throughout.

Finally the cyclic real template, which also has positive weight, can be improved in every coherence if $m>3$, or if $m=3$ and the residual argument grid is not centered about zero between two adjacent grid points. This follows from the strict chord inequality away from the midpoint. Its three unshifted row products are positive. Thus at $m=3$ the exceptional condition is $\arg(z_0z_1z_2)=\pi/3$ modulo $2\pi/3$, or $(z_0z_1z_2)^3=-1$. Label shifts then set the product to $-1$ and diagonal phases set all three initial phases to $-1$. Conversely this is Hesse, whose upper bound was just proved.
