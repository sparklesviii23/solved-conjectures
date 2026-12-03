# A cost-independent lower bound for signed STAR

Every cost on each of the seven reference geometries satisfies the \(143/200\) simulation test, throughout the middle interval \([8/25,33/50]\). The same conclusion holds on explicit neighborhoods of their weights and squared overlaps. The two Hesse fixtures use the same kernel geometry.

Set \(h_{ij}=3w_j(w_j b_Y(x_{ij})-w_i b_X(x_{ij}))\) for \(j\ne i\) and \(h_{ii}=0\). The directed STAR row divided by \(w_i s_i\) equals \(C_i+\operatorname{tr}(G_iK_i)\), where \(K_i=\sum_jh_{ij}P_j\) and
\[
 C_i=w_*-v+3v h_*w_i^2+3\sum_{j\ne i}w_j(w_jU(x_{ij})+w_iV(x_{ij})).
\]
For the complementary plane write \(Q=I-P_i\), \(p=\operatorname{tr}(P_iK_i)\), \(a=\operatorname{tr}K_i-p\), \(N=\operatorname{tr}(K_i^2)=\sum_{jk}h_{ij}h_{ik}x_{jk}\). The exact trace square of the two-dimensional compression is \(N-2\langle K_i^2\rangle_i+p^2\le N-p^2\), by positivity of the pivot-state variance. The least eigenvalue formula bounds the row from below by
\[
 L_i=C_i+\tfrac12(a-\sqrt{2N-2p^2-a^2}).
\]
This treats the entire signed row as a single Hermitian operator. Nonincident overlaps \(x_{jk}\) enter its quadratic moment.

Under strict binary failure the inherited trace ceilings and floors apply. Write \(t_i=w_i s_i\), so the \(t_i\) sum to one. For a trial interval \([l,h]\) enclose the admissible \(t_i\) between
\[
 \max\{w_i l,\ w_i(1-v)/[v(2-3w_i)]\},\quad
 \min\{w_i[3/(1-v)-2]h,\ w_i(1+2v)/(1-v+3vw_i),\ 1-(1-w_i)l\}.
\]
The last ceiling uses the traces of all other labels. To minimize \(\sum_i t_i L_i\) over this outer box, start at all lower bounds and allocate the remaining mass in increasing \(L_i\) order until it is exhausted. Exchanging mass from a larger coefficient to a smaller one proves this linear program exactly. A positive result gives the dichotomy that a binary assignment passes or distinct ternary STAR passes.

First, the verifier checks the positive dichotomy bound at each fixture's own minimum trace. Next it expands all \(w_i\) and all off-diagonal \(x_{ij}\) independently by the stated absolute radius, with rational outward rounding. It encloses the full middle interval at once. The mass floor and ceiling functions used in interval propagation are increasing in \(w_i\). The result applies to any physical matched tuple in the box, including arbitrary orientations and traces of its costs.

| Geometry | Certified radius in weights \(w_i\) and squared overlaps \(x_{ij}\) | Certified middle-interval surplus under binary failure |
|---|---:|---:|
| Central \(m=0.63\) fixture | \(10^{-5}\) | \(17733/10^7\) |
| Belt | \(10^{-5}\) | \(26811/10^7\) |
| Heterogeneous | \(10^{-6}\) | \(1567/(5\cdot10^6)\) |
| Polar-failure fixture | \(10^{-4}\) | \(41389/10^7\) |
| Portfolio | \(10^{-5}\) | \(26399/10^7\) |
| Isotropic and mixed Hesse | \(10^{-4}\) | \(84967/10^7\) |

These boxes certify full families. They impose geometric conditions, so they do not by themselves extend the unrestricted interval union. The replay uses rational interval operations and a certified upper square root. [Verifier](geometry_rows.py)
