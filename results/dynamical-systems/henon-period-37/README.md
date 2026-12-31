# 558 · Galias and Tucker - Real cycles of least period 37 for the classical Hénon map

**Status** · Proved by exhaustive interval subdivision

[Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Source credits](CREDITS.md) · [Lean](Proof.lean) · [Verification log](verification.txt)

**Theorem.** For $H(x,y)=(1-\tfrac75 x^2+y,\tfrac3{10}x)$ there are exactly **799,372** distinct real periodic orbits of least period 37 in the whole plane. Each orbit is counted once up to cyclic shift. Equivalently, $H^{37}$ fixes **29,576,766** real points.

The proof is computer-assisted. A subdivision with integer interval arithmetic counts the orbits. Two additional searches use a floating-point interval implementation with directed rounding.

## Prior work and scope

Galias and Tucker [reported the numerical count in Table 1 of NOLTA 2014](https://researchmgt.monash.edu/ws/portalfiles/portal/314454024/314452279_oa.pdf#page=2). Their exhaustive check covered periods through 30. Graham's [whole-plane enumeration](https://github.com/6/clank-lab/blob/233c8c8ae6df1b40a460333009954329bbd64cde/results/henon-periodic-orbits/data/whole-plane.txt) established the counts through period 36. His [saddle theorem](https://hexagonmath.org/pdf/2612.01625v1#page=11) covers higher periods by restricting the search to possible exceptions to hyperbolicity. [Silveira's interval study](https://zenodo.org/records/18824095) checks orbits located by symbolic search through period 42. The distinction between verifying the orbits returned and proving completeness is discussed on [page 3 of Graham's paper](https://hexagonmath.org/pdf/2612.01625v1#page=3). The present assertion certifies completeness for period 37. The existence of attracting cycles at higher periods is a separate question.

## Reduction to a compact polynomial system

Set $p=37$. Subscripts are taken modulo $p$. A zero of the system

$$
 F_i(x)=14x_i^2+10x_{i+1}-3x_{i-1}-10=0,\qquad 0\le i<p
$$

corresponds bijectively to a fixed point $(x_0,3x_{p-1}/10)$ of $H^p$. Indeed, $H$ carries $(x_i,3x_{i-1}/10)$ to $(x_{i+1},3x_i/10)$, and the forward orbit determines all the $x_i$. At an index attaining $M=\max_i|x_i|$, the equation implies $14 M^2\le 10+13 M$, hence $M\le10/7$. The cube $[-3/2,3/2]^p$ contains every zero strictly in its interior.

Rotation permutes the zeros. It suffices to cover all zeros satisfying $x_0\ge x_i$ for every $i$. A box with an upper bound on $x_0$ strictly below a lower bound on some $x_i$ can be discarded. This rule retains every tied maximum.

## Integer interval enumeration

The initial cube is subdivided into closed cells. In each cell, a working box $X$ contains every zero still eligible in that cell. At a split, the cell and working box are cut at the same coordinate value. The children cover the parent, have disjoint interiors and can share a face. Each counted enclosure must lie strictly inside the associated cell, in all coordinates, so a shared face cannot duplicate a counted zero.

For $j=i-1$ and $k=i+1$, intersect the three coordinate intervals with the bounds obtained from

$$
 10x_k=10+3x_j-14x_i^2,\quad
 3x_j=10x_k-10+14x_i^2,\quad
 14x_i^2=10-10x_k+3x_j .
$$

When the sign of $x_i$ is unknown, the last relation gives a symmetric bound. Otherwise use the corresponding square root branch. Inconsistent bounds exclude the cell. Intersections that change a sign or sufficiently reduce a width trigger further local updates. Stopping this contraction early preserves inclusion. Split first at zero in the first sign-indefinite interval, or at a dyadic midpoint in a widest interval.

### Existence and uniqueness in a terminal cell

When the widths permit, choose a dyadic centre $m\in X$ and expand $X$ slightly to a box $B$. The Jacobian has cyclic rows with entries $(-3,28x_i,10)$ in columns $i-1,i,i+1$. The solver verifies regularity of all matrices $J(z)$ with $z\in B$ and encloses

$$
 m-J(z)^{-1} F(m)\ \in Y,\qquad z\in B.
$$

For all $s,t$ the quadratic identity $F(s)-F(t)=J((s+t)/2)(s-t)$ holds. This gives three tests.

1. Every zero in $B$ belongs to $Y$ by taking $t=m$. Replacing $X$ by $X\cap Y$ is valid.
2. Two zeros in $B$ must coincide, since their midpoint lies in $B$.
3. If $Y\subseteq B$, the continuous map $s\mapsto m-J((s+m)/2)^{-1}F(m)$ carries the compact convex box $B$ into itself. A Brouwer fixed point is a zero by the same quadratic identity.

Thus when $Y\subseteq B$ and $Y$ is strictly inside the cell, the cell contains the certified zero, and $B$ contains every remaining eligible zero of the cell. Such a zero is counted as a strict representative if the lower endpoint of $Y_0$ exceeds every other upper endpoint. It is rejected if the opposite strict inequality holds at any coordinate. If neither condition holds, subdivision or another contraction is attempted, with a separate counter for isolated zeros whose comparison is undecided. Failure to resolve a box at the available precision stops the program with an error.

### Cyclic linear solve and rounding

The solver can rotate the indices locally for elimination. Write $y$ for a power-of-two multiple of the Newton correction, $r$ for the correspondingly scaled negative residual and $d_i$ for each diagonal. Keep $y_0$ as a parameter. Beginning with $t_1=-3$, reduce the remaining rows to

$$
 d_i y_i + t_i y_0 + 10 y_{i+1}=r_i.
$$

Eliminating $y_i$ adds $10h$ to the next diagonal, sets $t_{i+1}=ht_i$ and adds $hr_i$ to the next right side, with $h=3/d_i$. Add $10$ to $t_{p-1}$ for the wrap. Back substitution gives $y_i=u_i-v_i y_0$ for $i>0$. The final equation is

$$
 (d_0+3v_{p-1}-10v_1)y_0=r_0+3u_{p-1}-10u_1.
$$

Every pivot interval, including this last coefficient, must exclude zero. Consequently each point matrix is invertible, and interval evaluation of the same operations encloses every solution. An unsuccessful pivot or a range check causes a different rotation or subdivision. Neither can exclude a cell.

Endpoints are integers divided by $Q=2^{46}$. Products and residuals use signed 128-bit intermediates. Each interval arithmetic result used in the solve has endpoint numerators at most $2^{60}$ in absolute value, so unscaled products have absolute value at most $2^{120}$. Coordinate contractions stay within $[-3/2,3/2]$. Temporary bounds before intersection are smaller than $128Q$ in the scaled coordinates. The C++20 signed shifts round downward, and negation gives upward rounding. The square root routine checks and adjusts its initial floating-point estimate by comparing integer squares until $14r^2\le v<14(r+1)^2$. Floating-point accuracy cannot affect an accepted square root.

## Count

| Search | Cells visited | Strict representatives | Isolated zeros with undecided extremum |
|---|---:|---:|---:|
| Integer interval Newton, maximum | 15,603,595 | 799,372 | 2 |
| [P1, maximum](MAXIMUM.txt) | 14,643,087 | 799,372 | 2 |
| [P1, minimum](MINIMUM.txt) | 12,225,021 | 799,372 | 2 |

The two constant vectors arise from $14s^2+7s-10=0$, with distinct real roots $s=(-7\pm\sqrt{609})/28$. Each must occur in a separate terminal cell and neither can be a strict representative. They account for both undecided comparisons. Thus every nonconstant orbit has a unique strict maximum and contributes exactly one representative. Since 37 is prime, every nonconstant orbit has least period 37. This gives $2+37\cdot799372=29576766$ fixed points of the iterate.

The two P1 runs use Graham's Krawczyk enclosure and a different branching order. The minimum run reverses the order comparisons. Both report zero unresolved cells and zero edge cases. They check the integer calculation independently of the cyclic elimination.

## Verification

Run [bash verify.sh](verify.sh) with Elan to execute every check. The [Lean file](Proof.lean) verifies the integer compactness inequality, the quadratic row identity over integers, the divisors of 37 and the final orbit arithmetic. The real-variable proof above and the finite interval computations establish completeness.

The [integer enumeration](dyadic.cpp) and the [floating-point cross-check](extrema.cpp) use separate linear solvers. The latter adapts Graham’s program under the [Apache License 2.0](LICENSE). See [source credits](CREDITS.md) for the modifications and original revision.


Run from this directory with Python 3 and a C++20 compiler supporting signed 128-bit integers. Set the environment variable CXX to select a compiler. The floating-point cross-check requires IEEE binary64 with directed rounding.

- Run `python3 verify.py` for a complete integer enumeration at every prime from 3 to 37 and comparison with the saved P1 summaries.
- Run `python3 verify.py --full` to repeat both floating-point interval searches and their exact rational arithmetic tests as well.
- To isolate the main proof, run `c++ -O3 -std=c++20 dyadic.cpp -o dyadic` followed by `./dyadic 37`. No input tables or libraries are required.
