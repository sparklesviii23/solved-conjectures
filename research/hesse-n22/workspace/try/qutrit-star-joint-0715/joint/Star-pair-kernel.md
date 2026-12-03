# Joint signed STAR and pair kernel at \(v=143/200\)

Let \(P_i\) be the contact projectors and \(A_i\succeq0\) the costs with
\(A_iP_i=0\), \(s_i=\operatorname{tr}(A_i)>0\), \(w_i=c_i/3\), and
\(\mu_i=w_i s_i\). The normalizations give \(\sum_iw_iP_i=I/3\) and
\(\sum_i\mu_i=1\). Use \(x=x_{ij}\), \(a=a_{ij}=s_ip_{ij}\), and
\(b=a_{ji}=s_jp_{ji}\) on each unordered edge. The row identities are
\[
\sum_{j\ne i}w_j=1-w_i,\qquad
\sum_{j\ne i}w_jx_{ij}=\tfrac13-w_i,\qquad
\sum_{j\ne i}w_jp_{ij}=\tfrac13,\qquad
0\le p_{ij}\le1-x_{ij}.
\]
The last inequality follows from \(0\preceq A_i/s_i\preceq I-P_i\).
Write \(\alpha=(1-v)/3\), \(\beta=(1-81649/100000)/2\), and \(m=\min_i s_i\).

## The mixed inequality

For each edge define
\[
\begin{aligned}
H_{ij}&=w_jU(x)+w_iV(x)+(w_jb_Y(x)-w_i b_X(x))p_{ij},\\
Q_{ij}&=\tfrac12\left[a+b-\sqrt{(1-x)(a+b)^2+x(a-b)^2}\right],\\
g_{ij}&=\max\{0,(\alpha-\beta)(1-x)(s_i-s_j)
                 -(1-2\beta)a+[(1-\beta)x-\beta]b\}.
\end{aligned}
\]
Use the exchanged costs and traces for \(H_{ji}\) and \(g_{ji}\).
The signed STAR polynomials and constants \(w_*,h_*\) come from
*pairs.polynomials(v)* in the inherited baseline archive.

The four branch terms on each edge, each multiplied by \(3w_iw_j\), are
\[
\begin{aligned}
B_S &=s_iH_{ij}+s_jH_{ji},\\
B_C &=\tfrac{\alpha}{2}(s_i+s_j)(1-x)-Q_{ij},\\
B_P &=(\alpha-\beta)(s_i+s_j)(1-x)+[\beta-(1-\beta)x](a+b)
       +g_{ij}+g_{ji},\\
B_U &=-Q_{ij}.
\end{aligned}
\]
Here \(Q_{ij}\) is the minimum two-column cost in the ray plane, scaled
by \(1-x\). When \(x=1\), both directed costs vanish and the edge has zero
pair sampling mass. STAR retains its polynomial value there.

Choose a least-trace default \(d\), and for each pivot \(i\) let
\[
L_i=(\alpha-\tfrac12)m+a_{di}/2,\qquad
\kappa_i=\max_r\big[(\alpha-\tfrac12)s_r+a_{ri}/2-L_i\big].
\]
Conditional on \(i\), the mean normal projector of the pair sampler
is \((I-P_i)/2\). Choosing \(d\) contributes \(L_i\), and optimizing
over defaults contributes \(\kappa_i\). The \(d\)-row Parseval identity
gives \(\sum_iw_i L_i=-vm/3\). For unconditional pair sampling, the
pivot-averaged normal projector is \(I/3\), so fixing the output to
\(d\) contributes \(-vm/3\). The total unconditional noise contribution
from the two in-plane outcomes is \(2\alpha\). Planted switching
compares two assignments on each ordered pair and adds \(g_{ij}\).

With branches ordered as STAR, conditional, planted, and unconditional,
the residual terms are
\[
D=\bigl(
 w_*-v+3vh_*\textstyle\sum_i w_i^3s_i,\;
 \alpha-vm/3+\textstyle\sum_iw_i\kappa_i,\;
 \alpha,\;
 2\alpha-vm/3
\bigr).
\]
For a nonnegative normalized mixture \(\theta\), the joint surplus is
\[
\theta\cdot D+3\sum_{i<j}w_iw_j\;\theta\cdot(B_S,B_C,B_P,B_U).
\]
All four contributions use the same contact data, and each directed
STAR cost retains its original coefficient and sign. The unconditional
contribution maintains its collision dependence through the exact
\(i<j\) cost sum. Under binary failure, an archived certified polar
pair majorant \((B,C)\) also gives
\(\sum_{i<j}3w_iw_j Q_{ij}\le B+C-3B\sum_iw_i^2s_i\).

Writing \(T_i=\sum_jc_jx_{ij}p_{ij}\), the planted branch is equivalently
\[
1-v-\beta-(1-\beta)\sum_i\mu_iT_i+
3\sum_{i\ne j}w_i w_j g_{ij}.
\]
The \(\alpha-\beta\) part of the ordered sum uses the overlap row
identity, and the \(a_{ji}\) part uses the cost row identity after
exchanging indices. The verifier compares this expression and the
directed STAR and conditional-pair formulas with the mixed edge sum.
A rational lower endpoint for the square root gives an upper endpoint
for \(Q_{ij}\), hence a lower endpoint for the joint surplus. The
default and planted maxima require no rounding.

## Binary failure and directed moments

Put \(s=s_i\), \(t=s_j\), \(K=(1-2\alpha)s-\alpha t\),
\(d_i=\det(A_i/s_i|_{P_i^\perp})\), \(D_i=s^2d_i\), and \(D_j=t^2d_j\).
The oriented binary surplus optimized over the rank-one outcome is
\(-\lambda_{\min}(K I+A_j-A_i)\). A nonpositive least eigenvalue
certifies a passing assignment. Strict failure implies \(K>a\)
by the expectation on \(P_j\), so mutual failure over all pairs gives
\(\max s_i \le (1/\alpha-2)m\).

On the ray plane for \(x<1\), the trace and determinant of the
compression, multiplied by \(1-x\), are respectively
\[
2K(1-x)+b-a,\qquad K^2(1-x)+K(b-a)-ab .
\]
The common normal has expectation \(K+t-s+(a-b)/(1-x)\). All
three quantities must be positive under strict binary failure.
The determinant follows because the two compressed cost ranges have
squared overlap \(x\), and their traces are \(a/(1-x)\) and \(b/(1-x)\).

With \(u=\operatorname{tr}(A_iA_j)\) and \(M=D_i+D_j-st+u\), strict
failure is equivalent to positivity of
\[
3K+t-s,\qquad 3K^2+2K(t-s)+M,\qquad
K^3+K^2(t-s)+KM+D_i b-D_j a.
\]
These are the elementary symmetric polynomials of a Hermitian
matrix. If all three coefficients are positive, its polynomial
\(\det(zI+K I+A_j-A_i)\) has no nonnegative zero.
A pair-level relaxation may use the outward upper endpoint for
\[
u/(st)\le xYZ+(1-Y)(1-Z)+2\sqrt{x[Y(1-Y)-d_i][Z(1-Z)-d_j]},
\quad Y=\frac{p_{ij}}{1-x},\quad Z=\frac{p_{ji}}{1-x}.
\]
The last two coefficients increase with \(u\) when \(K>0\), so positivity
at its upper endpoint is necessary for strict binary failure. At
\(x=1\) the bound \(u\le st\) is available and the 3D test still applies.
Gate 0 uses the same exact \(u\) in each direction via Gram reconstruction,
checked against direct matrix products on the off-Hesse fixtures.
For each failed binary assignment, it checks the pinched and local
phase bounds. It applies the global trace ceiling whenever all binary
assignments fail.

The optional moment constraints are checked on every fixture using
\(Q_i=\sum_j c_jp_{ij}^2\) and
\(E=\sum_{i,j}c_ic_jx_{ij}^2-3/2\). The replay squares both inequalities
from the inherited *Pair-moments* proof and checks
\((d_i-1+2Q_i)^2\le(6E/5)(1-3d_i)^2\) and
\((T_i-1/4)^2\le E(7/40-2d_i/5)\) exactly.

## Gate 0

One fixed mixture \((24/25,\ 3/100,\ 1/200,\ 1/200)\) passes all seven
fixtures. The following integer columns denote rational lower bounds
in units of \(10^{-5}\). Binary passing counts are computed by strict
matrix positivity and compared to the inherited tomography replay.

| Fixture | STAR | Conditional | Planted | Unconditional | Joint | Ordered binaries passing |
|---|---:|---:|---:|---:|---:|---:|
| Central obstruction at \(m=63/100\) | 2010 | -2277 | -2771 | -2474 | 1835 | 0 |
| Belt | 2189 | 3512 | -5172 | 2950 | 2196 | 51 |
| Heterogeneous | 2140 | 3492 | -5361 | 2854 | 2147 | 50 |
| Polar failure | 1205 | 15015 | 7128 | 12806 | 1707 | 48 |
| Portfolio | 2082 | 3687 | -5274 | 3084 | 2098 | 51 |
| Isotropic Hesse | 1694 | -9449 | -3382 | -11533 | 1268 | 0 |
| Mixed Hesse | 1694 | -8137 | -3382 | -11533 | 1307 | 0 |

The central and Hesse data use the rational contact families from
*shared_tuple.py*. The Hesse rows have equal traces and smaller
complementary-plane cost eigenvalues of \(1/2\) and \(79/200\),
respectively. Run *python3 -B joint/joint_kernel.py* from the new
milestone folder for the exact replay. The table establishes the
finite fixture test at the stated mixture.
