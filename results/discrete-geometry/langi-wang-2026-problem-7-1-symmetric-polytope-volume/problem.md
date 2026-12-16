# Symmetric containment and Busemann volume

**Source.** Zsolt Lángi and Shanshan Wang, [Variants of a theorem of Macbeath in finite-dimensional normed spaces](https://doi.org/10.1112/mtk.70078), Problem 7.1, page 16. Theorem 3.4 treats smaller numbers of vertices.

## Question

Fix integers $d\ge2$ and $d+3\le n\le2d-1$. Determine the least Euclidean volume of a convex polytope $B=-B$ in $\mathbb R^d$ that contains a convex polytope $P$ of volume one with exactly $n$ vertices.

## Form of the answer

For any given vertex list, the least containing symmetric body is the convex hull of the list and its negative. The ratio of its volume to the inner volume is invariant under invertible linear maps. The paper uses this to reduce the calculation to $d(n-d)$ coordinates.

The resulting expression uses real roots of univariate integer polynomials and sign variations. It does not assume that a minimizing polytope has a prescribed combinatorial type. The product of binomial coefficients in Section 1 gives an upper bound. The proof does not claim that this bound always gives the minimum.
