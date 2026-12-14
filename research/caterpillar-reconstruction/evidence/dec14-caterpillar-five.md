# Bingham et al. Conjecture 6.1: all caterpillars with ≤5 nonleaves

Candidate proof with an exact, small finite certificate. Source: Bingham et al., arXiv:2610.31785v1, p.25. The result here is uniform in the **number of leaves** but the spine bound is essential to this proof. No assertion about novelty or Conjecture 6.2.

Write \(P_T(q,t)\) for the sum over proper colorings by \(0,1,2,3\) of \(q^{\sum c_v}t^{|\{c_v\}|}\), and \(F(q)=P_T(q,1)\). The following finite data suffice: \(n\), \(m\), absolute bipartition difference, and 10 moments specified in §2. In particular **if either of two caterpillars with equal \(P_T\) has at most five nonleaf vertices, they are isomorphic**, irrespective of total order.

### 1. Determination of the spine length for *all* caterpillars

\(F(1)=4\cdot3^{n-1}\) gives \(n\); \(n\le2\) is trivial. For \(n\ge3\) the \(m\) nonleaves form a path; let \(\ell_i\) be the numbers of pendant neighbors of its vertices in path order, \(L=\sum\ell_i=n-m\). For \(m\ge2\), the endpoint counts are positive.

**Content rule.** The minimum 3-adic valuation of the nonzero coefficients of \(F(1+3z)\) is exactly \(L\).

Indeed a site with spine color \(c\) contributes \(q^c (\sum_{d\ne c}q^d)^{\ell_i}\). At \(q=1+3z\), each leaf factor divided by 3 is integral and reduces to \(1-cz\bmod3\). Put \(A_i=(1-z)^{\ell_i}-1,\ B_i=(1+z)^{\ell_i}-1\). In \(\mathbf F_3[z]\), the four site weights after division are \(1,1+A_i,1+B_i,1\). For \(m=1\) the partition function is \(1+A_1+B_1\) with constant 1. Otherwise after any prefix let \(g_c\) be its total weight with final color different from \(c\). Then \(g_0=g_3\) and \(\sum g_c=0\), so \(g_0=g_1+g_2\). Consequently the reduced polynomial \(3^{-L}F(1+3z)\bmod3\) is
\[
 (A_m,B_m)\left(\prod_{i=m-1,\ldots,2}
 \begin{pmatrix}-1&B_i\\A_i&-1\end{pmatrix}\right)(B_1,A_1)^{\mathsf T}.
\]
For \(i=1,m\) let \(r_i=3^{v_3(\ell_i)}\). The lowest terms of \(A_i,B_i\) are \(\mp(\ell_i/r_i)z^{r_i}\). The lowest coefficient of the displayed polynomial is at degree \(r_1+r_m\); it is \((-1)^{m-2}(-2)(\ell_1/r_1)(\ell_m/r_m)\ne0\bmod3\), since off-diagonals have no constant term. This proves the rule and also recovers the unordered endpoint valuations by expanding that degree in base three.

### 2. Twelve low-order observables

Assign to a spine position \(b_i=\deg(v_i)-1\), so all \(b_i\ge1\), \(\sum b_i=n-2\), and \(\ell_i=b_i-1+[i=1]+[i=m]\) (including a one-vertex spine). The alternating sum of the \(b_i\) has absolute value equal to the bipartition difference: sum \(1-\ell_i\) with alternating signs. The smaller class size is the least exponent in \([t^2]P_T\), since a proper two-coloring of a tree uses exactly the bipartition.

Use the ring \(R=\mathbf Z_{(11)}\) of rationals with denominator prime to 11. For any formal word \(b\) of length \(r\ge1\), and palette \(J\subset\{-3,-1,1,3\}\) of size \(s=3\) or 4, define up to degree ten in \(z\)
\[
 W_c(z)=\frac{1}{s-1}\sum_{d\in J\setminus\{c\}}e^{dz},\qquad
 M_J(b;z)=(s-1)^{5-r}\sum_{\substack{c\in J^r\\c_i\ne c_{i+1}}}
 \prod_{i=1}^r e^{c_i z} W_{c_i}(z)^{b_i-1+[i=1]+[i=r]} .
\]
Since \(W_c(0)=1\), the binomial expansion gives \([z^j]M_J\in R[b]\) of total degree at most \(j\). For an actual caterpillar, take the proper coloring polynomial restricted to the corresponding original palette (color \(d\) stands for \(2d-3\) in the formula), substitute \(q=e^{2z}\), multiply by \(e^{-3nz}(s-1)^{5-n}\).

Let \(f_r\) be the following vector of twelve polynomials:
* sum and **squared** alternating sum of \(b_i\);
* degrees \(2,4,6,8,10\) of \(M_{\{-3,-1,1,3\}}\);
* the same degrees of \(M_{\{-3,-1,1\}}+M_{\{-3,-1,3\}}\).

The third item is half the even degrees of the sum over all four triples, by color negation. In original colors the sum over all triples is \([t^3]P_T+2[t^2]P_T\). Thus these data are known, without assuming that the individual three-color polynomials are known.

Crucially \(f_r\) is invariant under reversal and deleting a zero at **either end** of a word of length at least two. For a zero endpoint its exponent is zero; summing over its color multiplies its neighbor's weight by \((s-1)W_c\), exactly as required by the prefactor and the endpoint correction. The first two polynomials also respect these identities. The statements apply over \(R\) to arbitrary formal parameters, not just actual trees.

### 3. One residue and its tangent data

Pad words of length at most five with terminal zeros to length five. All finite calculations in §§3–4 are checked by the companion file dec14-caterpillar-five.py (run with Python 3.10+, NumPy, assertions enabled). No random or floating arithmetic is used.

**Base check.** Among \(11^5=161051\) words over \(\mathbf F_{11}\) the 12 observations lift to 73,931 distinct vectors. Equality forces the same residue word after trimming zeros from either end and allowing reversal. This is checked by associating each output with its first trimmed, canonically oriented input, then comparing every later input with that representative. In particular one word is all zero modulo 11 iff both are; this case is deferred to §4.

In all other cases reverse one of the two integral words if needed, and place the common trimmed residue \(c\) at indices \(0,\dots,k-1\). Put \(r=5-k\) and view both words in the extended interval \(-r,\dots,4\), padding with zeros. The two extended words have identical moment vectors \(f_{10-k}\), since endpoint zeros do not matter. Fix the integral lift \(\hat c\) with entries \(0,\dots,10\), including all extension zeros.

**Principle.** For a polynomial map over \(R\), if the Jacobian at a point modulo 11 has full column rank, any two inputs reducing to that point with equal outputs coincide. Otherwise take the least finite valuation \(e\ge1\) of a coordinate difference, divide differences by \(11^e\) and reduce modulo 11. Polynomial expansion gives a nonzero vector in the kernel.

When \(c\) is not a palindrome the Jacobian of \(f_{10-k}\) at \(\hat c\) has full column rank, as checked below. This settles these cases by the principle.

When \(c\) is palindromic write \(x\) for the deviation from \(\hat c\), \(\bar i=k-1-i\). Use coordinates \(a_i=(x_i+x_{\bar i})/2,\ v_i=(x_i-x_{\bar i})/2\) for \(i<\bar i\); at a central position include \(a_i=x_i\) alone. Because reversal negates \(v\), every monomial in the observations has even total \(v\)-degree. Replace those factors in pairs by new variables \(w_{ij}=v_i v_j\), \(i\le j\), except that whenever
\[
 \max(0,-i)+\max(0,-j)>r
\]
use \(a_i a_j\) instead. Indeed then both \(i,j<0\) and \(x_i x_{\bar j}=x_{\bar i}x_j=0\), since the two positions are too far apart to fit in a length-five window. The substitution is an identity on all words under consideration.

The new coordinates all reduce to zero. The linear columns of this polynomial map at zero are, up to nonzero factors of 2, the ordinary derivative \(J_i\) for each symmetric representative and
\[
 H_{ij}-H_{i\bar j}
\]
for each compatible pair \(i\le j\), with \(H\) the Hessian at \(\hat c\). This follows by substituting \(x_i=a_i+v_i,\ x_{\bar i}=a_i-v_i\) and using symmetry of the lift (the diagonal has the usual factor \(1/2\)). The rank check again gives full column rank. Hence all \(a\)'s and compatible products agree; the incompatible products agree too. The outer product \(vv^{\mathsf T}\) determines the rational vector \(v\) up to common sign, so the two aligned words agree up to reversal. Trimming the padding recovers the actual, strictly positive words.

**Certificate details.** For all first and second derivative columns just used, the residue core and all one or two differentiated positions fit in a length-five window; the other zeros delete. For \(i,j\) both on the left this is immediate, and for \(i,\bar j\) it is precisely compatibility. Thus the already computed table suffices: for degree \(\le10\) in the indicated variable,
\[
 f'(x)=-\sum_{a=1}^{10} f(x+a)/a\quad\bmod11 .
\]
This follows by summing powers; apply the formula twice for second derivatives. The table below gives core counts before identifying reversals, column numbers, and minimum ranks.
 
    k   palindrome     count     columns   min rank
    1   yes                10        9       9
    2   no                 90        8       8
    2   yes                10       10      10
    3   no                990        7       7
    3   yes               110        8       8
    4   no              11990        6       6
    4   yes               110        8       8
    5   no             131890        5       5
    5   yes              1210        6       6

### 4. The all-zero residue

For \(m=1,\ldots,5\), let \(\mathcal A_m\subset R[x_1,\ldots,x_m]\) be the graded algebra invariant under reversal and satisfying
\(f(0,x_1,\ldots,x_{m-1})=f(x_1,\ldots,x_{m-1},0)\).
A basis in positive degree consists of sums of distinct monomials related by translation within the window and reversal. This follows by equating coefficients in the identities. Restriction \(x_m=0\) maps onto \(\mathcal A_{m-1}\) since every orbit sum on \(m-1\) letters lifts. Its kernel for \(m\ge2\) is exactly \(x_1x_m R[x_1,\ldots,x_m]^{\mathrm{rev}}\).

We need only check generation in degrees through 12. Indeed the full polynomial ring is spanned as a module over its symmetric subring by monomials \(\prod x_i^{d_i}\) with \(0\le d_i\le m-i\): eliminate \(x_m,x_{m-1},\dots,x_1\) using the monic polynomial \(\prod_{j=i}^m(T-x_j)\) at \(x_i\), whose coefficients belong to the symmetric subring adjoined \(x_1,\ldots,x_{i-1}\) by monic division. Symmetrize under reversal (2 is invertible) to span the invariant ring as a module. The symmetric subring lies in \(\mathcal A_m\) and is generated by elementary symmetric functions of degrees at most \(m\). Thus the kernel is generated as a module over that subring in degrees \(\le2+\binom m2\). Inducting from \(\mathcal A_1=R[x_1]\) by homogeneous lifts proves the generation bound.

For each degree \(d=1,\ldots,12\), express products of pairs of positive-degree orbit sums with total degree \(d\) as columns on the monomial-orbit basis. The program uses a sorted tuple of positions, repeated by exponent, translated to minimum zero and compared with its reversal; the smaller tuple indexes the orbit. For a product, run over distinct orientations of each tuple, translate the second relative to the first in every way with combined span at most four, normalize the minimum to zero, and count the resulting tuple exactly when it is the canonical one. This counts the coefficient of that particular monomial, as desired. Eliminate modulo 11.
 
    degree:          1  2  3   4   5   6    7    8    9   10   11   12
    basis size:      1  5  9  22  38  70  110  175  255  371  511  700
    nonpivot rows:   1  4  4   3   0   0    0    0    0    0    0    0

The twelve nonpivot orbit sums \(g_1,\ldots,g_{12}\) generate \(\mathcal A_5\) over \(R\): in each checked degree, the chosen pivot columns together with nonpivot coordinate vectors have determinant a unit in \(R\), so induction on degree expresses every orbit in terms of these generators. The preceding bound handles all subsequent degrees.

All observations \(f_5\) belong to \(\mathcal A_5\). Express each as a polynomial in the twelve generators, using this homogeneous procedure. Its linear part in the generator variables modulo 11 is exactly the nonpivot remainder after reducing each positive homogeneous part by the product columns. To obtain the monomial coefficients of each observation, tensor the one-variable interpolation formulas \(f_0=f(0),\ f_k=-\sum_{j=0}^{10}j^{10-k}f(j)\) for \(1\le k\le10\), with \(0^0=1\). The resulting **12 by 12 matrix has rank 12 modulo 11**. (No coefficients in degrees \(>4\) can enter the linear part.)

When both input words are zero modulo 11, all their generator values are also zero modulo 11. Apply the principle of §3 to the polynomial expressions in the generators: equal observations give equality of all generator values, hence of every orbit sum. This identifies the actual words. Indeed for the common actual length \(m\ge2\), orbit sums supported on both extreme positions at distance \(m-1\) evaluate to the product of the nonzero endpoints times arbitrary reversal-orbit monomial sums in the actual \(m\) positions; there is only one possible translation. The product itself is obtained by taking the two endpoints to power one and all others to zero. Hence all reversal-invariant polynomials agree. For example, for a fixed first word \(b\) the invariant
\(\bigl(\sum_i(x_i-b_i)^2\bigr)\bigl(\sum_i(x_i-b_{m+1-i})^2\bigr)\)
vanishes on the second precisely if it is the same or reversed. When \(m=1\) the sum alone suffices. This finishes the proof.
