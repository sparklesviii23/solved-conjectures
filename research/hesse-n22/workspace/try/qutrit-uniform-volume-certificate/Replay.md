# Verification of the determinant and weight inequalities

Use the notation of [Result.md](Result.md). Run from this directory.

~~~sh
python3 -IS replay.py
python3 -IS audit.py
~~~

The [primary](check.log) and [audit](audit.log) logs were obtained with assertions enabled. [audit.py](audit.py) checks four center identities by polynomial division, checks the weight expansion, reconstructs all polarization entries, rejects malformed bounds and checks the common-multiplier rule. It supplements the primary checker.

## 1. Tree coverage

[proof.gz](proof.gz) is a gzip-compressed text stream. Coordinates are integers in units $1/O$ with $O=2^{42}$. The root is $[0,1]^3$ in the overlaps. Read it and its children in preorder.

* An S splits all three intervals in halves. Visit the eight children in lexicographic order, taking the first coordinate as the slowest index. Skip children whose left endpoints are out of sorted order. Every point with sorted coordinates lies in a retained child, including ties. Symmetry covers all orders.
* An E must have empty physical determinant interval.
* A positive integer gives the number of immediately following rows covering the possible determinant interval. A row starts with a kind, a left endpoint and a right endpoint. The checker requires coverage from the computed lower endpoint to the upper endpoint without gaps. Kinds 0 and 1 invoke the two local inequalities after checking containment. Kind 2 uses $g=\lfloor O/3\rfloor/O$. Kind 3 gives one positive number $t$ and sixteen lower bounds, alternating the two determinant endpoints in lexicographic overlap-corner order.

With lower overlap endpoints $x,y,z$ and side length $h$, (3) gives
$$
 \max(0,1-x-y-z-3h-B)\le D\le\min(1-z,1-x-y-z+B)
$$
where $B$ rounds $2\sqrt{(x+h)(y+h)(z+h)}$ up in units $1/O$. The checker uses an integer square root followed by a one-unit increase. The tree must end at the last required row.

## 2. Weight triangles

At each vertex of a box use (4). All vertex coordinates and trial scores are between zero and one. For $g\le1/3$ the test is automatic. Otherwise [triangle.py](triangle.py) uses barycentric variables $v_i$ on a triangle, with $\sigma=\sum v_i$ and $b_i=\sigma-v_i$. On $\sigma=1$ the substitution $a_i=b_i/2$ parametrizes exactly the weight triangle. An upper bound for $64 F_+$ is the homogeneous quartic
$$
 (4g\sigma^2-\sum b_i^2)^2-4\sum_i(1-x_i)b_j^2 b_k^2-16\sqrt{gD}\,\sigma b_1 b_2 b_3.
$$
Round the square root down to a multiple of $1/O$. To get 24 times a normalized Bernstein coefficient, take four coordinate unit vectors with the prescribed multiplicities. Evaluate the quartic at all subset sums of these vectors, with sign $(-1)^{|S|}$ for subset $S$. This polarization is applied separately to the coefficients of $g^2,g,1,x,y,z,\sqrt{gD}$. The common remaining denominator is $O^2$.

Nonpositive controls suffice. Otherwise bisect the edge from the first to the second vertex. For each of these endpoints form the child whose vertices are that endpoint, the old third vertex, and the midpoint. The fifteen new controls are evaluations of the symmetric four-linear form at the new vertices with multiplicities. Each midpoint argument adds the two endpoint evaluations and divides by two. The code scales all controls by 16 per subdivision to keep integers. Its recursion cap is a failure condition. A positive control alone never proves a violation. If all children pass, the parent passes.

## 3. Interpolation and the Gram constraint

The sixteen scores now satisfy (4) at all box vertices. Multilinear interpolation gives a function $g$ on the four-dimensional box. For every fixed $a$, joint convexity gives $F_+(g)\le0$ throughout, so $g_*\ge g$ on the physical part with $D>0$.

Use Bernstein degrees $(5,5,5,3)$ for the desired gap
$$
 B_0=D^2(9g-T)-W_0 .
$$
For each rational parameter corner, expand $W_0$ in ordinary powers of $D$ up to two. At the root, change each overlap coordinate to Bernstein degree five by replacing the monomial $x^j$ by the control $\binom ij/\binom5j$ at index $i$. Take the maximum of the four corner values at each coefficient, rounding it up in units $2^{-60}$. This gives an upper polynomial because the Bernstein factors and $D^k$ are nonnegative. Subdivide by the de Casteljau recurrence, keeping the factor $2^5$ per axis per split as a common denominator. Round $T$ up using the upper endpoint in [weights.py](weights.py).

For a control index $i,j,k$, evaluate the two trilinear endpoint scores by interpolation at fractions $i/5,j/5,k/5$. Let $G_l,G_r$ be the resulting lower values of $9g-T$ at determinant endpoints $l,r$. The four controls of $3D^2(9g-T)$ are
$$
 3l^2G_l,\quad l^2G_r+2lrG_l,\quad r^2G_l+2lrG_r,\quad 3r^2G_r .
$$
If the polynomial in $D$ is $u+vD+wD^2$, put $B(l,r)=u+v(l+r)/2+wlr$. Its degree-three controls multiplied by 3 are
$$
 3B(l,l),\quad B(l,l)+2B(l,r),\quad B(r,r)+2B(l,r),\quad 3B(r,r).
$$
Subtract to get lower controls for $B_0$. Common positive factors are cleared in the code.

If some lower controls are negative, choose either sign throughout the box and use
$$
 C_\pm=t+xyz/t\ \pm(D+S-1)\ \ge0
$$
on the physical region by (3). Here $t>0$ is supplied with the box. These functions are affine in each separate coordinate. Their Bernstein controls are their values on the tensor product of the control grids. The checker seeks a **single** $\lambda\ge0$ such that each lower gap control is at least $\lambda$ times the corresponding control of $C_\pm$. All rows of a given kind share the same positive scale within the box. A negative gap demands a negative corresponding control and imposes a lower bound on $\lambda$. Take the largest such lower bound and check every row by cross multiplication. Success implies $B_0\ge\lambda C_\pm\ge0$ throughout the physical region. The proof uses 11,643 such interval checks.

## 4. Optional tree regeneration

The numerical coefficient search is described [separately](../qutrit-uniform-volume-envelope/Result.md). The following tree generator can run after copying the files to an empty working directory. It requires a C++20 compiler supporting signed 128-bit integers. It creates a header, executable and uncompressed proof stream.

~~~sh
python3 -IS generate.py
c++ -std=c++20 -Wall -Wextra -O3 -ftrapv discover.cpp -o discover
./discover
python3 -IS -c 'import gzip,pathlib; assert gzip.open("proof.gz","rb").read()==pathlib.Path("proof.txt").read_bytes()'
~~~

[Discovery log](discover.log) and [rational input log](generate.log). The C++ program uses degree-four midpoint subdivision into four children, finite precision with directed rounding, and a binary search for feasible lower bounds. The primary Python replay reconstructs the root from the rational polynomials, rechecks every used bound by a different two-child subdivision and verifies coverage. It reads no generated header or compiler output.
