# The sharp maximum determinant of six weighted qutrit rays

**Theorem.** Let $u_1,\ldots,u_n$ be unit vectors in $\mathbb C^3$, with $n\le6$. Write $[u]=uu^*$, and assume $\sum_i a_i[u_i]=I_3$ for positive weights $a_i$. Put $h=\max_i a_i$ and $D_{ijk}=|\det(u_i,u_j,u_k)|^2$. For **any** heaviest label $i$,
$$
\max_{j,k\ne i} D_{ijk}\ \ge\begin{cases}
1/(9h(1-h)) & 1/2\le h\le3/5,\\
8/(3(3-h)^2) & 3/5\le h\le1.
\end{cases}
$$
In particular the maximum over all triples is at least $4/9$. Equality for this last bound holds precisely for the two trines below, up to unitary transformations, vector phases and permutations.

This is an exact geometry theorem toward question 3, independent of the [moment argument](volume.md) and [balanced sign argument](balanced-volume.md). A large determinant alone does not impose the full cost inequalities for a projective simulation.

## Project and merge

Fix a heaviest label $i$ and use its orthogonal plane. Write $v_j$ for the orthogonal projection of $u_j$ into this plane. Discard zero projected vectors. The remaining vectors admit the resolution
$$
\sum_{j\ne i}a_j[v_j]=I_2 .
$$
For any nonnegative solution $b$ of the same equation, Cauchy–Binet gives
$$
1=\sum_{j<k}b_jb_k |\det(v_j,v_k)|^2
=\sum_{j<k}b_jb_k D_{ijk}\le M e_2(b),
\qquad M=\max_{j,k\ne i}D_{ijk},
$$
where $e_2(b)=\sum_{j<k}b_j b_k$. On $m$ positive coordinates of sum $s$,
$$
e_2(b)\le\frac{m-1}{2m}s^2.
$$
Write $s_0=3-h$. There is an extreme solution $b$ minimizing the sum with mass at most $s_0$. Indeed the solution polytope is bounded since every remaining $v_j$ is nonzero. Its real constraint rank is at most four, the dimension of Hermitian matrices of size two. Every extreme solution therefore has at most four positive coordinates, by a two-sided null perturbation. This proves $M\ge8/(3s_0^2)$ and settles the range $h\ge3/5$.

For the rest assume $1/2\le h<3/5$. All six labels must be present since the weights total three. If the constraint rank is at most three, the previous minimum-sum endpoint gives $M\ge3/s_0^2>1/(9h(1-h))$, since $27h(1-h)>(3-h)^2$ in this interval. If there are at most four nonzero projected vectors, apply Cauchy–Binet directly to their physical weights. They are at most $h$ each, so $e_2\le6h^2\le9h(1-h)$, strictly for $h<3/5$.

We may now take exactly five nonzero projected vectors and constraint rank four. The polytope is a line segment and the strictly positive physical vector is an interior point. One endpoint has a zero at some index $j$ and the other has a zero at a different index $k$. Apply the linear map that **adds coordinates $j,k$ into one coordinate** to both endpoints and the physical vector. Each endpoint keeps the same $e_2$ because $b_j b_k=0$ there. The merged physical vector $c$ therefore satisfies
$$
e_2(c)\ge1/M .
$$
Indeed the superlevel set $e_2(x)\ge1/M$ in the nonnegative orthant is convex, equivalently
$$
\sum x_j\ge \sqrt{\|x\|^2+2/M}.
$$
The right side is strictly convex, by the strict triangle inequality for nonparallel vectors $(x,\sqrt{2/M})$. In particular two distinct merged endpoints would give strict inequality at $c$.

Now $c$ has sum $3-h$ and three of its four coordinates are at most $h$. The remaining coordinate is at least $3-4h\ge h$. The largest possible $e_2$ is attained with the three capped coordinates at $h$ and the remaining one at $3-4h$. Transferring mass from the larger to a smaller coordinate until it reaches its cap decreases the squared norm. Hence
$$
1/M\le e_2(c)\le3h^2+3h(3-4h)=9h(1-h).
$$
This proves the claim. The lower bound is strictly above $4/9$ unless $h=1/2$.

## Equality

Suppose every determinant is at most $4/9$. Necessarily all six weights are $1/2$. Apply the argument at **each** label $i$. The rank is four and the merged endpoints must coincide with the merged physical weights $1,1/2,1/2,1/2$. Consequently the original endpoints only differ in exchanging weights $1,0$ between $j$ and $k$. Subtracting their planar resolution equations shows $[v_j]=[v_k]$, so $D_{ijk}=0$. Equality in the two Cauchy–Binet bounds forces every other triple containing $i$ to have determinant $4/9$. Thus the zero triples partition the six labels into two sets $A,B$ of size three.

The pair identity
$$
1-|u_i^*u_j|^2=\tfrac12\sum_{k\ne i,j}D_{ijk}
$$
follows by projecting the resolution onto the line perpendicular to the pair. For a dependent pair both sides vanish. It gives squared overlaps $1/3$ within each group and $1/9$ across groups. The group sums $S_A=\sum_{i\in A}[u_i]$ and $S_B=2I-S_A$ each have rank two and trace three. Hence $S_A$ has eigenvalues $1,2,0$ in a suitable orthonormal basis. In these coordinates the two groups are supported in the first two and the first and third coordinates, respectively. Their common-axis squared amplitudes must be constant within each group by the nonzero constant cross-overlaps. They sum to one in each group, so each is $1/3$. Rephasing the first amplitudes to be positive, the three remaining phases in each group sum to zero. Three unit complex numbers summing to zero form a rotated set of cube roots of unity.

We obtain exactly the following family with $\omega=e^{2\pi i/3}$ and $j=0,1,2$.
$$
(1,\sqrt2\,\omega^j,0)^T/\sqrt3,\qquad
(1,0,\sqrt2\,\omega^j)^T/\sqrt3.
$$
Conversely their projectors sum to $2I_3$. A triple within one group is dependent and any other triple has squared determinant $(4/27)|1-\omega|^2=4/9$.
