# Four qutrit ray contacts by interpolation on a tetrahedron

**Lemma.** Let at most four weighted unit rays resolve the identity in dimension three. Suppose each label has a positive semidefinite cost annihilating its ray. Some labelled orthonormal basis has nonpositive shifted loss at $V=211/250=.844$, so also at $V_*$. The loss of a column $R$ bearing label $i$ is $\operatorname{tr}(A_iR)-a\operatorname{tr}(A_i)$, with $a=(1-V)/3=13/250$.

The lemma concerns complementary costs on optimizing contacts. A measurement initially given as four rays can have a separating functional whose optimizer has other ranks. Thus the lemma by itself gives no universal four-outcome visibility bound.

## Coordinates

Three active rays already give a projective measurement. For four, let $X$ be the three-by-four matrix of weighted column factors, so $XX^*=I$. The Gram matrix $X^*X=I-hh^*$ has a unit kernel vector $h$ which can be made real nonnegative by rephasing the columns. Relabel in decreasing order of its entries. Write
$$h=(1,x,y,z)^T/\sqrt{1+x^2+y^2+z^2},\qquad 1\ge x\ge y\ge z\ge0.$$
Up to a common unitary the contact directions are the columns
$$
v_1=(-x,-y,-z)^T,\quad v_2=(1,-z,y)^T,\quad
v_3=(z,1,-x)^T,\quad v_4=(-y,x,1)^T.
$$
Indeed their Gram matrix divided by $1+x^2+y^2+z^2$ equals $I-hh^*$. Put $Q_i$ for the orthogonal projector onto $v_i^\perp$.

When $h_1^2\ge 2/5$, omit label one. The other three columns of $X$ have frame operator $S=I-X_1X_1^*$ with spectrum in $[2/5,1]$. Left multiplication by $S^{-1/2}$ makes them an orthonormal basis. Its column $u$ at $i$ has original ray $S^{1/2}u$, so
$$
\|Q_i u\|^2\le\|u-2S^{1/2}u/(1+\sqrt{2/5})\|^2
\le\left(\frac{1-\sqrt{2/5}}{1+\sqrt{2/5}}\right)^2<13/250.
$$
This suffices since the cost is supported on that complement.

## Interpolation

For every omitted label $j$ choose a weight $w_j>0$ and positive semidefinite real symmetric matrices $M_{ij}$ for $i\ne j$ of trace $w_j$ summing over $i$ to $w_j I$. Such a triple, divided by its weight, is a mixture of labelled orthonormal bases by the trace-one argument in [the cyclic theorem](cyclic.md). Set $E_i=\sum_{j\ne i} M_{ij}$ and $F_i=13\operatorname{tr}(E_i)I-250E_i$. The weights need no normalization. It suffices that $Q_i F_i Q_i\succeq0$, since pairing with $A_i$ and summing yields the required sign for the total weighted loss.

Let $C(v)$ be the real matrix of $u\mapsto v\times u$. Check the stronger inequality
$$
C(v_i)^T F_i C(v_i)+\beta v_i v_i^T\succ0,\qquad \beta=20\cdot10^{10},
$$
using the integer units of the table. On $v_i^\perp$ the first factor $C(v_i)$ is invertible as a map to the same plane and the added term vanishes. Real symmetric positivity also applies to complex vectors.

On each retained tetrahedron linearly interpolate all weights and matrices from the four vertices. The input requirements hold by convexity and the directions themselves are affine. Writing $v_p,F_p$ for the data at a vertex $p$ for a fixed label, it suffices to check positive definiteness of
$$
\sum_{(p,q,r)}\left[C(v_p)^T F_q C(v_r)+\beta v_p v_r^T\right]
$$
over the six permutations, with multiplicity, of each three-element multiset of the four vertices. Indeed these are positive multiples of the coefficients in the homogeneous cubic expansion in barycentric coordinates, using $1=\sum_q \lambda_q$ in the second term. The barycentric monomials are nonnegative and some are positive.

## Reproduction

Run `python3 -IS check_rays.py`. The table `rays.txt` has 166 vertex records. Each row starts with the three coordinates scaled by 4096. Then for each $j$ in order it gives $w_j$ and entries $11,12,13,22,23$ for each of the first two matrices in increasing order of $i\ne j$. The trace fixes the remaining diagonal and subtraction from $w_jI$ gives the last matrix. Semidefinite optimization supplied these integers. Only the exact data are used.

Starting at the ordered tetrahedron, the checker accepts a cell analytically if every vertex has $x^2+y^2+z^2\le3/2$, which suffices by convexity. Otherwise it checks all cubic matrices by exact leading principal minors. If that fails it bisects a longest edge and checks both halves. Both tests are homogeneous in the common coordinate scaling. The run covers 23 tetrahedra analytically and 461 by interpolation.
