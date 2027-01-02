# Two lemmas used in the four-ray simulation

## Four-ray coordinates

Three active rays already give a projective measurement. For four, let $X$ be the three-by-four matrix of weighted column factors, so $XX^*=I$. The Gram matrix $X^*X=I-hh^*$ has a unit kernel vector $h$ which can be made real nonnegative by rephasing the columns. Relabel in decreasing order of its entries. Write
$$h=(1,x,y,z)^T/\sqrt{1+x^2+y^2+z^2},\qquad 1\ge x\ge y\ge z\ge0.$$
Up to a common unitary the contact directions are the columns
$$
v_1=(-x,-y,-z)^T,\quad v_2=(1,-z,y)^T,\quad
v_3=(z,1,-x)^T,\quad v_4=(-y,x,1)^T.
$$
Indeed their Gram matrix divided by $1+x^2+y^2+z^2$ equals $I-hh^*$. Put $Q_i$ for the orthogonal projector onto $v_i^\perp$.

## Balanced triples

A triple of positive semidefinite qutrit matrices of trace one summing to identity lies in the convex hull of ordered orthonormal bases of projectors. For if all ranks are at least two, the direct sum of the spaces of traceless Hermitian perturbations supported on the three respective ranges has real dimension at least nine. Their sum lies in an eight-dimensional space, so some nonzero perturbation preserves every trace and the total. Both signs work for sufficiently small steps, ruling out extremality. If one effect has rank one, the other two are complementary trace-one matrices on its two-dimensional orthogonal complement. Diagonalizing them gives a mixture of two bases. This proves the assertion by finite-dimensional convexity.

