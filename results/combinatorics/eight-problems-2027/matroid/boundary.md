# A three-dimensional interface for binary correlation

Here is another unbounded-rank class for the weighted $8/7$ conjecture. The construction permits arbitrarily many dense binary blocks with overlaps in a common three-dimensional space. It includes McBee's binary two-block construction by embedding its three distinguished directions in that space. The proof uses a degree-four certificate, regardless of block size.

## Theorem

Let $U$ be three-dimensional over the binary field with independent marks $e,f$ in $U$. Allow arbitrary weighted ordinary columns in $U$. For each of finitely many indices $j$, choose a subspace $H_j\subseteq U$, a private space $D_j$ of any finite dimension and a common positive weight $w_j$. Include every nonzero vector of $D_j\oplus H_j$ once with that weight. All private spaces and $U$ are in direct sum. Repeated columns in distinct blocks are distinct elements. The marks are additional columns.

If these columns span the ambient space then the odds ratio for the two marks, whenever defined, is at most $8/7$. Nonnegative limits of the weights with fixed basis sizes are also allowed when the denominator stays positive. The theorem concerns the marked pair in $U$.

## Eliminating private coordinates

In a basis the columns chosen in each block must project onto that block's private space and be independent. Their span meets $U$ in a subspace $W\subseteq H_j$. Once those conditions hold, completing the basis is exactly the condition that all the $W$ and the remaining chosen columns in $U$ together form a direct sum equal to $U$. This follows by eliminating each private projection separately. Thus each block contributes a weight for every possible $W$, and multiplication of these tables retains only direct sums. Divide each table by the positive weight for $W=0$. All four basis counts acquire the same factor.

For one block let $d=\dim D$, $h=\dim H$, $k=\dim W$. Before normalization the weight for a fixed $W$ is
$$
2^{d(h-k)}\,|\mathrm{GL}_{d+k}(2)|\,w^{d+k}/(d+k)! .
$$
Indeed the span modulo $W$ is the graph of any map $D\to H/W$. Its inverse image has dimension $d+k$, and every unordered basis of this image contributes. The ratio from $k$ to $k+1$ is $2^k(2^{d+k+1}-1)w/(d+k+1)$. Write $u$ for the ratio from zero to one. The normalized table has entries $1,u,bu^2,cu^3$ up to the available dimension, where
$$
z=1/(2^{d+1}-1),\quad b=2(d+1)(2+z)/(d+2),\quad
c=4b(d+1)(4+3z)/(d+3).
$$

We use $3\le b\le4$ and $c-28(b-2)\le8(b-3)^2$. For $d=0,1,2,3$ these are checked directly. For $d\ge4$ the first bounds follow from $(d+1)z\le1$ and $4(d+1)\ge3(d+2)$. The second follows since multiplying its slack by $(d+2)^2(d+3)/8$ gives
$$
(d^3+8d^2+13d+6)z^2+(d^3+10d^2+7d-2)z+2d^2-6d-4\ge0 .
$$

## Effective weights

A table supported on a subspace $H$ can be expanded as a product, with nondirect sums dropped, of the following formal factors. These identities are in the commutative algebra with basis indexed by subspaces, identity the zero space, and product zero when the two subspaces meet nontrivially.

* For each nonzero point in $H$, include a choice of that point with weight $u$, or the empty choice with weight one.
* For each plane in $H$, include a choice of the whole plane with weight $(b-3)u^2$, or the empty choice.
* When $H=U$ include a choice of $U$ with weight $(c-28(b-2))u^3$, or the empty choice.

The point choices alone give three bases per plane and 28 per three-space. There are seven planes in $U$ and four outside points for each one. This proves the expansion including the last coefficient. Repeated factors for one subspace simply add their nonempty weights. Increasing the final weight of $U$ only increases the count with neither mark and has no effect on the other three counts.

For all blocks with $H=U$ set $w^2=\sum (b-3)u^2$. Their total weight for $U$ in the expansion is at most $8w^3$, since $0\le b-3\le1$ and $\sum y_j^3\le(\sum y_j^2)^{3/2}$ for $y_j\ge0$. For each plane $H$ let $p_H^2$ be the corresponding sum over blocks with that exact interface. Take nonnegative roots. Each such root is at most the sum of the corresponding $u$ values. Thus the effective point weights take the form
$$a_i=x_i+w+\sum_{H\ni i}p_H,\qquad x_i\ge0.$$
The effective additional plane weights are $p_H^2+w^2$. It suffices to set the effective additional full-space weight to $8w^3$.

## The certificate

Identify $U$ with the three-bit vectors and the marks with 1 and 2. Index the planes by nonzero normals $h$, so $H_h=\{i:i\cdot h=0\}$. Put $O_h=\sum_{i\notin H_h}a_i$ and
$$
B_h=p_{H_h}^2+w^2+\sum_{i<j,\ i,j\in H_h\setminus\{0\}} a_i a_j .
$$
Then the counts for both, just the first, just the second and neither are
$$
I=O_4,\qquad P=\sum_{e\notin H_h}B_h,\qquad Q=\sum_{f\notin H_h}B_h,
$$
$$
S=\sum_{i<j<k,\ i+j+k\ne0}a_i a_j a_k+
\sum_h(p_{H_h}^2+w^2)O_h+8w^3 .
$$
All indices here are nonzero and the point sum in the independence test is binary. Run `python3 -IS boundary.py`. The checker expands $8PQ-7IS$ and subtracts the monomial-weighted squares in boundary.json. Each row gives the numerator and denominator of a positive factor, a list of multiplier indices, and pairs of monomial indices and signed coefficients in the squared polynomial. Variables 1 through 7 are $x_i$, 8 through 14 are the $p_{H_h}$ in normal order, and 15 is $w$. All remaining coefficients are nonnegative. This completes the proof.
