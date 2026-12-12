# Weighted triples give unrestricted qutrit projective simulation at 2929/4000

**Exact computer-assisted theorem.** Every finite measurement on complex three-space admits a simulation of
\[
 D_V(E_i)=V E_i+(1-V)\operatorname{tr}(E_i)I/3,\qquad V=2929/4000=0.73225,
\]
by randomly choosing orthonormal bases and assigning their columns to outcomes. There is no restriction on the weights, ranks, phases or number of outcomes. This improves the [29/40 bound](../qutrit-joint-envelope/Result.md).

**Additional restricted theorem at 3/4.** In the contact reduction below, every system with minimum trace at least \(4/5\) of the weighted mean has a nonnegative basis score at \(V=3/4\). Together with the [opposite range](../qutrit-anchor-cover/Result.md), this forces the ratio for any strict separator at 3/4 into the open interval \((4/13,4/5)\). These traces belong to the dual costs.

## Exact replay

Keep the sibling experiments in place. From this directory use Python 3.13 or a compatible interpreter with only the standard library.

~~~sh
D="$PWD"
cd "$(mktemp -d)"
python3 -IS "$D/verify3.py" "$D/long.73225.gz"
python3 -IS "$D/audit3.py" "$D/long.73225.gz"
python3 -IS "$D/verify3.py" "$D/p73.gz"
python3 -IS "$D/audit3.py" "$D/p73.gz"
python3 -IS "$D/verify3.py" "$D/w80.gz"
python3 -IS "$D/audit3.py" "$D/w80.gz"
~~~

The unrestricted [integer certificate](long.73225.gz) has [net](replay73225.log) \(73892361439870519029/2832588243755597824000>0.026\) in certificate units. An earlier [73/100 certificate](p73.gz) has [net](replay73.log) \(137587979970289491/72127962782105600>1.90\) in certificate units. The additional [integer certificate](w80.gz) has [net](replay80.log) \(3568946438936619/4925812092436480>0.72\). The [main audit](audit73225.log), [earlier audit](audit73.log) and [restricted audit](audit80.log) check exact cancellation on a complex frame with nine different rational weights and a real frame with six nonzero weights. They reject three deliberate mutations per certificate. These are auxiliary tests. See [search notes and negative results](Search.md). The proof of the cancellation for all inputs is in Section 2. This proof uses finite rational checks, without a proof-assistant formalization.

## 1. Contact reduction

For completeness the [separation argument](../qutrit-tilted-bands/Result.md) is summarized here. The convex hull of labelled bases for a fixed finite set of outcomes is compact. A strict separation from a depolarized input would give Hermitian scores \(H_i\). Maximize \(\sum_i\operatorname{tr}(D_V(H_i)E_i)\) over input POVMs. The dual minimizes \(\operatorname{tr}T\) subject to \(A_i=T-D_V(H_i)\succeq0\). Slater's condition and complementary slackness give an optimal input supported on the cost kernels. Spectrally split the input and take a vertex of the nonnegative coefficients resolving the identity on those rays. A dependence among more than nine Hermitian projectors would give a two-sided perturbation, so there are at most nine positive weights. Each such coefficient is at most one by the identity resolution.

Dividing the coefficients by three gives rank-one projectors \(P_i\) and probabilities \(p_i\le1/3\) with \(\sum_i p_iP_i=I/3,\ A_iP_i=0\). Repeated parent labels can always be merged. Inverting depolarization, strict separation says every labelled basis has
\[
 \sum_a[\alpha s_{j_a}-\operatorname{tr}(A_{j_a}R_a)]<0,\qquad
 s_i=\operatorname{tr}A_i,\quad\alpha=(1-V)/3 ,
\]
where the \(R_a\) are the three basis projections and labels can repeat. A zero trace wins immediately with a constant assignment. Assigning \(P_j\) to j and its complementary plane to i implies \(s_j\le R s_i,\ R=1/\alpha-2\). Normalize \(M=\sum p_i s_i=1\) and pad the list to exactly nine slots by duplicating an existing contact with weight zero. Thus \(s_i\le R M\).

## 2. An identity on the 84 distinct triples

Use \(u_i=9p_i\in[0,3]\), so \(\sum u_i=9,\ \sum u_iP_i=3I,\ \sum u_i s_i=9M\). For any ordering i,j,k of a triple write
\[
 (X,Y,Z)=(P_i,P_j,P_k),\quad (u,v,w)=(u_i,u_j,u_k),\quad
 x=\operatorname{tr}(XY),\quad r=2x-1 .
\]
The following moment arrays come from [moment3.py](moment3.py). They are designed to retain all three probabilities within each local inequality. Define
\[
 L=w(Z-I/3)+[u(X-I/3)+v(Y-I/3)]/7,\quad
 d=w-(9-u-v)/7,\quad
 f=w s_k-(9M-u s_i-v s_j)/7 .
\]
Each sums to zero over the seven remaining k at fixed i,j. With \(\mathrm{Herm}(B)=(B+B^*)/2\), put \(l=(\operatorname{tr}XL,\operatorname{tr}YL,\operatorname{Re}\operatorname{tr}XYL)\). Form the following list.

* Contract \(r^h(I l,Y l,L,\mathrm{Herm}(YL),\mathrm{Herm}(YXL))\) with \(A_i\) for \(h=0,1,2\), in this order.
* Contract \(r^h d(I,Y)\) with \(A_i\) for \(h=0,1,2,3\).
* Only for the version with a trace interval, append \(r^h f\) for \(h=0,1,2,3\).

Take four copies of the list multiplied by \(1,u,v,uv\) respectively. The implementation uses [directs](../qutrit-anchor-weights/forms.py) to expand the terms in u and v. For example, with \(a=\operatorname{tr}(A_iY)\), contraction of the nine entries at \(L_0=(p+q)I/3-pX-qY\) gives
\[
 (s_i l_0,a l_0,c s_i-qa,(c-q)a,-qxa),
 \quad c=(p+q)/3,\quad l_0=(c-p-qx,c-px-q,-2cx).
\]
Here p and q are auxiliary scalars. Use \(L=w(Z-I/3)-(9/7)L_0\) at \(p=u/9,\ q=v/9\), and discard terms killed by \(A_iX=0\).

Append the following row list multiplied first by u and then by 1. At each multiplier use the first two terms with \(b=s_i\), then also with \(b=M\) in the trace-interval version, then the third term, and finally the fourth only in that version.
\[
 b[v-(9-u)/8],\quad b[vx-(3-u)/8],\quad
 v\operatorname{tr}(A_iY)-3s_i/8,\quad v s_j-(9M-u s_i)/8 .
\]
Each term sums to zero over the eight choices of j, and k has seven choices. In the trace-interval version also append \(M(u-1),u s_i-M\), which sum to zero over i. Finally append \(u s_i/6\) in both versions.

Take the dot product with the signed coefficients z divided by the common scale. Write \(\delta>0\) for the final coefficient. Sum all six orders to obtain \(F_{ijk}\) on each unordered triple. All terms except the last cancel globally, so
\[
 \sum_{i<j<k} F_{ijk}=84\delta M . \tag{1}
\]
Indeed each first index occurs in \(8\cdot7\) ordered triples and \(\sum u_i s_i=9M\). This exact identity permits arbitrary probabilities, including zero.

## 3. Nonnegative local tests

We use the [projected Gram algebra](../qutrit-projected-sos/Result.md) and its [extension to weight monomials](../qutrit-anchor-lift/Result.md). Here is the full prescription for these files. All integer coefficients use the common positive scale. The [checker](verify3.py) verifies the lower triangles by fraction-free elimination with positive pivots. Rows in each block are the geometry monomials from [blocks](../qutrit-trace-sos/algebra.py) multiplied by the listed weight monomials. They multiply unit columns, conjugate cross products of two columns, or scalars times I. The scalar factors from the geometry are nonnegative by the Gram minor inequalities. The weight factors and choices of row multipliers are as follows.

| Nonnegative factor | Row multipliers | Geometry degree |
|---|---|---|
| \(uvw\) | \(1\) | 12 at 2929/4000, 10 otherwise |
| \(uv\) | \(1\) | 8 |
| \(u\) | \(1,v,w\) | 8 |
| \(uv(3-u)\) | \(1\) | 6 |
| \(u(3-u)\) | \(1\) | 6 |
| \(u^2\) | \(1\) | 6 |
| \(3-u\) | \(1,v,w\) | 6 |
| \(1\) | \(1,u,v,w\) | 6 |
| \(uv(3-w)\) | \(1\) | 6 |

Each use of a block is summed over all six permutations of the labels and weights. The code only needs the contributions to canonical exponent triples and uses permutation to obtain the rest. The chosen orbit representatives determine which blocks to try and impose no extra assumptions on the geometry.

For a positive block H the four standard uses are as follows.

* T accumulates an effect H on its assigned label and loss operator \(H-\alpha\operatorname{tr}(H)I\) there.
* B assigns the singleton to j and its orthogonal plane to i, using the spectral decomposition of H. The loss operator at i is \((1-2\alpha)\operatorname{tr}(H)I-H\) and at j it is \(H-\alpha\operatorname{tr}(H)I\).
* S adds H to a cost slot as a nonnegative slack.
* R uses a nonnegative scalar times \(s_i-s_j/R\).

The trace-interval file adds scalar multiples of \(s_i-(4/5)M\) and \(RM-s_i\). Both files allow degree-six blocks H times u or uv to contribute
\[
 s_i\operatorname{tr}\big(H(3I-uX-vY-wZ)\big),
\]
and the trace-interval file also allows M in place of \(s_i\). This is nonnegative by completeness. These are all the assumptions on the costs.

## 4. Correcting the effects and bounding the error

All expressions are polynomials in the probabilities and pairwise inner products. Their weight exponents are permutations of
\[
 \mathcal E=\{000,100,200,110,210,111\}.
\]
Fix a weight coefficient and write \(T_i\) for its raw ternary matrices and \(Y_i\) for the coefficients of the target F plus the loss operators and slacks. Write \(z_*\) for the scalar coefficient of M. With \(U=\sum_i T_i\), let
\[
 K_i=(2\operatorname{tr}U-3\operatorname{tr}T_i)I-3U,\qquad h=\max_i\|K_i\|_{\rm bd}/9 .
\]
Add \(K_i/9+hI\) to the effect coefficient at each slot. All increments are positive semidefinite. The uncorrected polynomial is positive after evaluation by its Gram construction. Since the weight monomials are themselves nonnegative, the corrected polynomial is positive as well. The three corrected effects have equal traces and sum to this trace times I. Thus they form a nonnegative mixture of bases. To see this, normalize to trace one if the factor is positive. At an extreme point at least one effect is rank one, since otherwise the supported traceless perturbations have total real dimension at least nine and only eight sum constraints. A trace-one rank-one effect is a projection. The other two are complementary on its plane and jointly diagonalizable. Zero factor contributes zero.

The corrected tests have nonnegative total loss. With \(Q_i=I-P_i\) this gives, per weight coefficient, an upper error charge on F of
\[
 e_i=\|Q_i(Y_i+(K_i-\alpha\operatorname{tr}(K_i)I)/9)Q_i\|_{\rm bd}+Vh,
 \qquad e_*=\|z_*\|_{\rm bd}.
\]
Here slot charges multiply the corresponding \(s_i\) and the last charge multiplies M. This estimates the full polynomial by summing the errors times nonnegative monomials. No positivity is needed for an individual uncorrected monomial coefficient.

The norm bound uses a scalar times I plus a linear combination of unit-vector outer products, eliminating multiples of the Gram determinant with the adjugate identity before summing absolute coefficients. The identity also holds on singular triples. Compression discards outer products with the excluded ray at either end. The packed geometry exponents have base 16. Here the maximum geometry degree parameter is twelve. The operations including traces, the extra pair of inner products in the capacity term and adjugate reductions keep degrees at most fourteen.

For a canonical triple \(e=(e_1,e_2,e_3)\), let \(g_e\) be the number of permutations preserving e. Set \(N_j=9\cdot3^{\max(0,j-1)}\). Then
\[
 \sum u_i^j\le N_j,\qquad \sum u_i^j s_i\le N_j M\begin{cases}1&j>0,\\R&j=0.\end{cases}
\]
Each actual weight monomial is obtained by permuting the canonical coefficient. One can average its error bound over all permutations preserving that exponent. Thus after summing unordered triples the error divided by M is at most
\[
 D=\sum_{e\in\mathcal E}
 \frac{N_{e_1}N_{e_2}N_{e_3}}{g_e}
 \left(e_*+\sum_{j=1}^3 e_j^{\rm cost}\,R^{[e_j=0]}\right).
\]
Indeed the ordered sum over distinct indices is bounded by the unrestricted product of sums. Here \(e_j^{\rm cost}\) denotes the slot charge at that exponent, and the bracket is 1 if its condition holds, 0 otherwise. The verifier checks \(84\delta-D>0\). This contradicts (1) and proves both claims.
