# Eight regular weights and one arbitrary weight

At visibility \(143/200\), let the nine qutrit contact slots have weights \(w_i=c_i/3\) summing to one. Relabel one slot as exceptional, with weight \(t\). Suppose each of the other eight weights differs from \((1-t)/8\) by at most \(1/1000\). Then the binary or signed distinct ternary STAR strategy suffices throughout the former middle interval \(8/25\le m\le33/50\). Together with the previously certified tails, this gives every admissible \(m\) for this family, for arbitrary physical costs and compatible rays. The exceptional slot may be absent at \(t=0\), by ignoring its zero contribution. This result assumes no upper bound on its deviation from the other eight.

| Tolerance on each regular weight | Exceptional weight | Cells | Guaranteed surplus under binary failure in the middle |
|---|---|---|---|
| \(1/1000\) | \([0,1/3]\) | 32 | \(2473/50000000\) |
| \(1/300\) | \([0,49/1000]\) | 10 | \(2189/100000000\) |
| \(1/300\) | \([71/1000,123/500]\) | 18 | \(539/50000000\) |
| \(1/300\) | \([147/500,1/3]\) | 13 | \(1041/100000000\) |

For each pivot class and each neighbor class, the table gives a lower plane \(A_\mathrm{class}+Bx+Cy\) for the signed kernel
\[
 w_j U(x)+w_i V(x)+(w_j b_Y(x)-w_i b_X(x))y.
\]
The plane has shared slopes within each pivot class. The verifier takes both endpoints of \(0\le y\le1-x\), then both endpoints of both weight ranges. Multi-affinity in the weights and affinity in \(y\) prove sufficiency of these corner checks for each fixed \(x\). The archived exact polynomial checker verifies the resulting univariate inequalities throughout \([0,1]\).

The row identities are \(\sum_{j\ne i}w_j=1-w_i\), \(\sum_{j\ne i}w_jx_{ij}=1/3-w_i\), and \(\sum_{j\ne i}w_jp_{ij}=1/3\). With \(A_R,A_E\) denoting the two intercepts, the score in one row, normalized by its weight times cost trace, is bounded below by
\[
 w_*-v+3\{A_R+B/3+C/3+(A_E-A_R)t'-(A_R+B)w_i+vh_*w_i^2\}.
\]
Here \(t'=t\) for a regular pivot and \(t'=0\) for the exceptional pivot. Minimizing over the cell uses the exact interval minimum of this quadratic in \(w_i\) and the endpoints in \(t'\). The two resulting constants \(L_R,L_E\) give \(L_R+ts_E(L_E-L_R)\). Binary failure bounds \(ts_E\) between the rational mass bounds in the geometry proof. Their monotonicity in \(t\) allows evaluation at the lower and upper cell endpoints. The verifier checks that the worst endpoint is strictly positive and that consecutive cells join exactly. Every listed rational plane can be verified without an optimizer.

This weight-family certificate supplements the seven-fixture gate already checked for the common signed strategy portfolio. A fixture outside a cell has no role in that cell's continuum proof. The archive checks all 73 rational cells in isolation.

## Relabeling refined copies covers additional multiweight profiles

Let a contact with weight \(w_i\) be split into \(k_i\ge1\) copies of the same ray and cost, each with weight \(w_i/k_i\). The Parseval identity, the normalized trace average and the dual objective survive. Relabeling the outputs of each projective strategy by their original index preserves its score. Hence any certified positive score for the refined contacts suffices for the original tuple. In particular, all the weight-family tests above and the inherited uniform boxes can be applied after a proposed integer refinement. The distinct-triple STAR strategy counts three distinct *labels*. Its positivity holds for coincident rays as well, so linearly dependent refined lists cause no difficulty.

The row-polynomial proof also works with ten refined slots. Every physical tuple with some positive integers \(k_i\) satisfying
\[
  \sum_i k_i=10,\qquad \frac{191}{2000}k_i\le w_i\le\frac{209}{2000}k_i
\]
passes at \(143/200\) for every \(m\), by the signed STAR strategy alone. For example, weights \((0.2,0.2,0.2,0.1,0.1,0.1,0.1)\) use \((2,2,2,1,1,1,1)\), and the same proof allows each weight to vary in the indicated intervals subject to normalization.

The verifier checks the lower plane \(A+Bx+Cy+(D^+-D^-)w_j\), with nonnegative \(D^+,D^-\), at both neighbor-weight endpoints and both directed-cost endpoints. At fixed pivot weight \(w\), the nine other weights give
\[
 (1-w)^2/9\le\sum_{j\ne i}w_j^2\le(l+h)(1-w)-9lh.
\]
The two inequalities follow from Cauchy–Schwarz and \((w_j-l)(h-w_j)\ge0\). Interpolating the plane coefficients in the pivot weight preserves the edge inequalities, since the kernel is affine in that weight. Applying the moment bounds leaves a cubic row polynomial. Each of its Bernstein coefficients is at least \(6799/50000000\) throughout the eight interpolation intervals. The proof requires only ten labeled slots carrying the given total weight. The nine-label extremal reduction is used before the optional refinement, so it imposes no limit on the number of refined copies used to choose a strategy.
