# A simultaneous angular bound for six rays

**Theorem.** Suppose $u_i$ are unit qutrit columns and $\sum_{i=1}^n a_i[u_i]=I_3$ for positive $a_i$, $n\le6$. Write $[u]=uu^*$. There are three distinct labels $i_1,i_2,i_3$ and an orthonormal basis $e_1,e_2,e_3$ such that
$$
|e_j^*u_{i_j}|^2\ge .865\quad(1\le j\le3).
$$

**Consequences for the six-outcome test.** Consider positive semidefinite costs $A_i$ with $A_i u_i=0$. In the [contact test](six.md) at the Hesse visibility, a strict separator must have at least one label satisfying
$$
\lambda_{\max}(A_i)>.51075\operatorname{tr}A_i .
$$
Otherwise the displayed basis pays at most $.135\cdot.51075\operatorname{tr}A_{i_j}$ at each of its labels, less than or equal to the allowed noise term even at visibility $.79313$. For isotropic costs $A_i=c_i(I-[u_i])$ this proves the test at visibility $.7975$ for **arbitrary nonnegative prices** $c_i$. The [polar estimate](polar-weighted.md) gives a higher visibility for equal prices. These results leave arbitrary spectra unresolved.

All decimals used as bounds in the proof stand for rationals.

## A local estimate

Call a triple successful if it admits the three simultaneous overlaps in the theorem. Let $D$ be its squared determinant, and $X$ the largest of the three squared pairwise overlaps. For an unsuccessful triple,
$$
\begin{aligned}
X\le .42&\ \Longrightarrow\ D<.434,\\
X\le .45&\ \Longrightarrow\ D<4/9 .
\end{aligned}\tag{1}
$$

To prove this put $d=.135$, $w=\sqrt{d/(1-d)}$. We only need the case $D>0$, $X\le.45<4d(1-d)$. Use the [three-angle argument](angular-triples.md) with all three budgets $d$. For precision, its first-contact argument up to the introduction of the reversible matrix uses only positive definiteness and the strict pair inequalities. Since the desired basis does not exist, at a contracted Gram matrix $(1-s)I+sG$ for $0<s<1$ we obtain unit columns forming a matrix $B$ such that $B^*B=(1-s)I+sG$, $B_{ii}=\sqrt{1-d}$, and $B$ times a positive diagonal matrix is positive definite Hermitian.

Use $q_{ij}=|B_{ji}|^2/d$ off the diagonal, with zero diagonal. This is row stochastic. The symmetric matrix $Z$ with entries $z_{ij}=\sqrt{q_{ij}q_{ji}}$ is similar to $q$. Write its three upper off-diagonal entries $x,y,z$ with $x$ largest. Its spectral radius one and the row-sum bound give $x\ge1/2$. As in the three-angle proof,
$$
x^2+y^2+z^2+2xyz=1,\quad
\sqrt D <\det B\le (1-d)^{3/2}(1-w^2 H),
\quad H=x+y+z-2w\sqrt{xyz}.
$$
For the pair $i,j$ realizing $x$ the two terms in $(B^*B)_{ij}$ involving the diagonal entries are aligned, by the Hermitian condition. The remaining term has absolute value $d\sqrt{(1-q_{ij})(1-q_{ji})}\le d(1-x)$. Thus
$$
\sqrt X\ge 2\sqrt{d(1-d)x}-d(1-x).
$$
The right side increases in $x$, so $X\le.42$ implies $x<.927$ and $X\le.45$ implies $x<.98$.

Set $t=\sqrt{yz}$. The determinant relation gives
$$
H=x+\sqrt{1-x^2+2(1-x)t^2}-2w\sqrt{x}\,t,\qquad
t^2\le(1-x)/2 .
$$
For $1/2\le x\le.62$ the unrestricted minimum on $t\ge0$ is
$$
x+\sqrt{(1+x)(1-x-2w^2 x)}.
$$
This follows by differentiation, and the concave function displayed is greater than $1.169$ at both endpoints. For $.62\le x<1$ the minimum over the stated range of $t$ is at its upper endpoint. Indeed the derivative there is nonpositive by $1-x\le 4w^2x$, and the expression is convex in $t$. Hence
$$
H\ge x+\sqrt{2(1-x)}(1-w\sqrt x).
$$
This function is concave on $[.62,1)$, with second derivative $-(1-w/x^{3/2})/(2(1-x))^{3/2}$. Its values at $.62,.927,.98$ exceed $1.22,1.163,1.101$ respectively. All endpoint comparisons follow by squaring positive quantities. Using $H\ge1.163$ or $H\ge1.101$ in the determinant bound gives (1).

## The overlap graph

Suppose no triple succeeds. Pad to six unit columns with zero weights if necessary. To do so repeat existing columns, so no successful triple is introduced. Indeed two copies of a unit column cannot each have squared overlap above $1/2$ with different basis columns. Index the columns so $a_1\ge\cdots\ge a_6$, hence $\sum a_i=3$. Write
$$
x_{ij}=|u_i^* u_j|^2,\qquad D_{ijk}=|\det(u_i,u_j,u_k)|^2,
\qquad B=.58,\quad G=.434.
$$
Put an edge between $i,j$ exactly when $x_{ij}>.42$. By the [maximum determinant theorem](max-volume.md) and (1), there is even an edge with $x_{ij}>.45$. Every triple without an edge has $D_{ijk}<G$ by (1). Every triple containing an edge has $D_{ijk}\le B$ by projection off one endpoint.

For an index $i$ let $N_i$ be its neighbors and $R_i$ all indices other than $i$ and its neighbors. The following three inequalities are necessary, with $c_{jk}=B$ on edges, $G$ otherwise. All subset sums are unordered.
$$
\begin{aligned}
a_i+(1-B)\sum_{j\in N_i}a_j &\le1,\\
B\sum_{j\in N_i} a_j+\sum_{\{j,k\}\subseteq R_i}c_{jk}a_ja_k &\ge1,\\
B\sum_{\{i,j\}\text{ edge}} a_i a_j+
G\sum_{\{i,j,k\}\text{ without edges}}a_i a_j a_k&\ge1 .
\end{aligned}                                                    \tag{2}
$$
The first follows from $\sum_j a_j x_{ij}=1$. For the others use
$$
\sum_k a_k D_{ijk}=1-x_{ij},\quad
\sum_{j<k}a_j a_k D_{ijk}=1,\quad
\sum_{i<j<k}a_i a_j a_k D_{ijk}=1 .
$$
These are projection onto the line perpendicular to the pair and Cauchy–Binet in dimensions two and three. The first is also true for parallel rays. In the middle identity, cover all triples with a neighbor of $i$ by the pair sums for its incident edges, allowing overcounting. In the last identity cover all triples containing any edge by the corresponding pair sums. This gives (2).

## At most one edge by exact subdivision

The supplied integer checker proves (2) inconsistent for every labelled graph with at least two edges. Here is the full verification procedure. The nonnegative sorted weight vectors summing to three form the simplex with six vertices
$$
(3/j,\ldots,3/j,0,\ldots,0)\qquad(1\le j\le6)
$$
having $j$ nonzero coordinates. Indeed the barycentric coefficients are $j(a_j-a_{j+1})/3$ with $a_7=0$.

For each of the $2^{15}-16$ graphs use this initial simplex. Discard a simplex when some inequality in (2) is strictly violated throughout, using the following sufficient tests.

* For a linear inequality test each vertex.
* For a quadratic one test every pair of vertices with repetition, replacing each monomial by the average over the two assignments of vertices to its factors. A linear term is averaged at the two points.
* For the last inequality test every triple of vertices with repetition. Use all six permutations of the three arguments for cubic monomials, and average quadratic terms over the six ordered pairs of argument positions.

In each case taking the average over independent vertex draws with the barycentric probabilities yields the value at the specified point. Thus strict violation at all tested tuples implies strict violation at every point. If no test discards the simplex, bisect a longest edge and recurse on both halves. Every midpoint is checked for exact divisibility.

Run the following in this directory.

~~~sh
g++ -std=c++17 -O3 -ftrapv check_angles6.cpp -o check_angles6
./check_angles6
~~~

There are 66,530 terminal simplices and maximum depth 20. The common coordinate denominator is $M=20\cdot 2^{16}$, and the coefficient denominator is $N=1000$. Quadratic expressions scaled by $2NM^2$ fit signed 64-bit arithmetic, since normalized coordinates sum to three and all coefficients are at most one. Even a bound of $60NM^2$ suffices. Cubic expressions scaled by $6NM^3$ use signed 128-bit arithmetic, with products of two coordinates computed in 64 bits. All terms together are below $300NM^3$.

## The single edge

Call its endpoints $i,j$ and put $s=a_i+a_j$. Here $1-x_{ij}<.55$. Projecting away each endpoint in turn, as in the middle line of (2), and averaging gives
$$
1\le .55\,s/2+G\,\tfrac38(3-s)^2.
$$
This uses the elementary symmetric sum bound on the four remaining weights. Each weight is at most one. The right side is convex and less than one at $.818$ and $2$, so $s<.818$.

Consider one of the four other anchors $k$ of weight $a$. Project every other column to $u_k^\perp$. The projected outer products have a nonnegative combination equal to $I_2$, of total coefficient mass $3-a$. A mass-minimizing combination at an extreme point has at most four positive terms by the dimension of Hermitian matrices of size two. Such a minimizer exists by intersecting with the given finite mass bound, and zero projections may be discarded. Write $T=\max(G,D_{ijk})\le .55$. In the Cauchy–Binet expansion at these new weights every pair determinant is at most $G$ except possibly the single pair $i,j$.

Pad to four coefficients with zeros and let $z$ be the sum of the two coefficients in the exceptional pair, or any two if that pair is absent. If the total mass is $S$, the determinant identity gives
$$
1\le T z^2/4+G z(S-z)+G(S-z)^2/4
\le \frac{G(3-a)^2}{4}\left(1+\frac1{3-T/G}\right).
$$
The second step maximizes a concave quadratic. The final bound decreases in $a$ and increases in $T$. Direct substitution makes it strictly less than one at the four pairs
$$
(a,T)=(.522,.434),\ (.583,.55),\ (.569,.526),\ (.554,.499).
$$

Thus every outside weight is below $.583$. At most two are at least $.522$, since three such anchors would give $\sum_k a_k D_{ijk}\ge3\cdot.522\cdot.434>.55$. The two largest outside weights then sum to more than $3-.818-2\cdot.522=1.138$. The larger exceeds $.569$ and the other exceeds $.554$. Their contribution to the pair sum is more than
$$
.569\cdot.526+.554\cdot.499>.55,
$$
the final contradiction. This proves the theorem.

