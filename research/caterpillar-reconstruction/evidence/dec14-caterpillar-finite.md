# Exact finite reduction for bounded numbers of pendant-bearing sites

For Bingham et al., arXiv:2610.31785v1, Conjecture 6.1. This gives **no order-free yes/no answer**. It does give a uniform decidability statement and explicit (very large) order bound for every fixed number of nonzero leaf sites. It uses all four color-usage coefficients, not just the specialization at \(t=1\).

## 1. Statement

Use the nonleaf-spine convention for \(n\ge3\). In the notation of dec14-caterpillar-root.md every caterpillar has a unique canonical word modulo reversal,
\[
 B^{l_1}A^{d_1}\cdots A^{d_{r-1}}B^{l_r}
\]
with positive exponents. Here \(r\) is the number of nonleaf vertices with at least one pendant leaf. Both the number \(M=\sum d_i\) of spine edges and the number \(L=\sum l_i\) of leaves are determined by the four-color scalar by dec14-caterpillar-five.md §1. The order is \(n=1+M+L\).

**Theorem.** Fix any \(k\ge1\). For each \(r,r'\le k\), the pairs of exponent tuples producing nonisomorphic caterpillars with equal \(\operatorname{ps}_4(Z_T)\) form an effectively semilinear set (a finite union of translates of finitely generated additive monoids). Put
\[
 \begin{split}
 N&=8\cdot4^{2k-1},\quad D_0=9+54k,\quad K=N(D_0+86N),\\
 C&=216K,\quad E=4C,\quad H=E+100(k+1),\quad d=4k+1 .
 \end{split}
\]
If any such pair exists there is one with
\[
 n\le1+4k((d+1)d!H^d+1)=\exp(O(k^2)).
\]
In particular, for each specified \(k\), testing Conjecture 6.1 **within this class** is an entirely finite problem, without a prior bound on leaf counts or lengths of bare runs. The bound is not intended for exhaustive use.

## 2. Spectral expressions and unit factors

For each palette \(J\subseteq\{0,1,2,3\}\), take \(x_i=q^i\) for \(i\in J\), \(D=\operatorname{diag}(x)\), \(A=\mathbf1x^{\mathsf T}-D,\ B=(\sum x_i)I-D\), and evaluate the word between \(x^{\mathsf T}\) and \(\mathbf1\). Call the result \(F_J\). The full invariant is equivalent to the data
\[
 n,\quad \left|\#\mathcal B_1-\#\mathcal B_2\right|,\quad
 F_{\{0,1,2,3\}},\quad \sum_{|J|=3} F_J
\]
where \(\mathcal B_1,\mathcal B_2\) form the bipartition. Indeed the two-color contribution gives the smaller bipartition class by its minimum exponent, and is conversely determined by those sizes. The last sum counts a coloring with two colors twice and one with three colors once. The order is known, for instance from the value at \(q=t=1\). On fixing the parities of the \(d_i\), the signed bipartition difference is affine linear: the spine contributes 0 or 1 according to \(M\), the \(l_i\) enter with the signs opposite their site.

Fix \(r,r'\), both parity patterns, and \(M=3u+\mu\), \(0\le\mu\le2\). Require \(M,L\) equal across the two words. Treat each of the two scalar differences (four-color and summed three-color) **separately**. Expand every A-power spectrally as \(\sum_i\lambda_i^{d_j}P_i\), and every B-power diagonally, where \(\lambda_i\) are the roots of the characteristic polynomial of A and \(P_i\) their projectors. This gives at most \(N\) terms per difference. For palette 123 use \(F_{123}=q^n F_{012}\).

Each term is a fixed coefficient times a monomial in a fixed list of algebraic functions, with integer exponents affine linear in the lengths and \(u\). More precisely:
* In the four-color comparison remove the common factor \(\lambda_4^M\). Use the three ratios \(\lambda_i/\lambda_4,\ i=1,2,3\), and the static factors
\[
 q,\qquad 1+q+q^2,\qquad 1+q^2+q^3,\qquad 1+q+q^3.
\]
The four B entries are \(q(1+q+q^2),\,1+q^2+q^3,\,1+q+q^3,\,1+q+q^2\).
* In the triple comparison, write \(J=abc\) with \(a<b<c\) among \(012,013,023\). Its characteristic polynomial is
\[
 P_J(t)=t^3-(q^{a+b}+q^{a+c}+q^{b+c})t-2q^{a+b+c}.
\]
Use two ratios \(\lambda_{J,1}/\lambda_{J,3},\lambda_{J,2}/\lambda_{J,3}\) for each of these three palettes, and the static factors \(q,1+q,1+q^2,1-q+q^2\), which suffice for the B entries. Remove the common factor \(2^u\) via
\[
 \lambda_{J,3}^{M}=2^u q^{(a+b+c)u}\lambda_{J,3}^\mu
 \prod_{i=1}^2(\lambda_{J,i}/\lambda_{J,3})^{-u}.
\]
Absorb the bounded power \(\lambda_{J,3}^{\mu}\) in the fixed coefficient.

In either comparison, put \(b_i=P'_J(\lambda_i)\) with the prime referring to the spectral variable. Clear all denominators by the common factor \((\prod_i b_i)^k\) over all roots used in that comparison (4 or 9). With weight 1 for \(q\), 3 for each root, this makes every fixed coefficient a polynomial expression of weighted degree at most \(D_0\). Indeed the projector is \(\operatorname{adj}(\lambda_i I-A)/b_i\), with numerator entries costing no more than the weight bound for \(b_i\), namely 9 for the quartic and 6 for the cubics. The initial vector costs at most 3; the extra \(\lambda^\mu\) costs at most 6. Vanishing fixed coefficients can be ignored.

## 3. Conjugates and valuation separation

Use the splitting fields over \(\mathbf C(q)\), of degree at most 24 and 216 respectively. For the quartic, dec14-caterpillar-tail.md §1 proves transitivity, the order vector \(v=(1/2,1/2,2,3)\) at zero and the estimate
\[
 |v'\cdot x|\le R\ \text{for every conjugate }v'
 \quad\Longrightarrow\quad \max_i |x_i|\le2R .
\]
For each cubic the leading behavior of roots at 0 is \(\pm q^{(a+b)/2},-2q^c\), and at infinity \(\pm q^{(b+c)/2},-2q^a\), by substitution into \(P_J\). The two lists of exponents are disjoint for each of the three palettes. Thus no cubic has a rational root: a rational root of a monic polynomial with polynomial coefficients and monomial constant term would have to be a constant times a power of \(q\).

Moreover the three cubics have independent symmetric groups. Their discriminants are \(4q^{3(a+b)}(q-1)^2 f_J\) with
\[
 \begin{split}
 f_{012}&=1+5q+15q^2+5q^3+q^4,\\
 f_{013}&=1+2q+6q^2+13q^3+23q^4+12q^5+5q^6+q^7,\\
 f_{023}&=q^7 f_{013}(1/q).
 \end{split}
\]
Their product is squarefree and nonzero at 0 and 1: dec14-caterpillar-finite.py verifies the discriminants and the unit gcd with the derivative modulo 5 (degree is preserved). At a root of \(f_J\) the other two cubics have simple roots; the given cubic has one double and one simple root, since its quadratic coefficient is zero and its constant term nonzero. The simple root lifts analytically, and the complementary quadratic has discriminant with a simple zero, so local continuation gives a transposition fixing every root in the other two palettes. Its conjugates under transitivity generate \(S_3\) on this palette alone. This holds for each J.

## 4. A bounded-difference property of minimal relations

Write a term as \(\eta U\), where \(\eta\) is the monomial from §2 and \(U\) is its fixed coefficient. In either scalar system, any two terms in a minimally linearly dependent set over \(\mathbf C\) have monomial exponent vectors differing by at most \(E\) in every coordinate.

Here are the details. As in dec14-caterpillar-tail.md §1 apply the derivation
\[
 \mathcal D=\left(\prod_i\lambda_i b_i\right)
 \left(\prod_{\rm static}g\right)\frac{d}{dq}.
\]
Its multiplier costs at most \(9\cdot9+6=87\) in the cubic system and \(4\cdot12+9=57\) in the quartic. Implicit differentiation shows \(\mathcal DU\) increases weighted degree by at most 86, and \(\mathcal D\eta/\eta\) is a polynomial expression of weight at most 86, even with negative exponents. For a minimal dependence of size \(s\le N\), the minors omitting one column in the Wronskian matrix with rows \(1,\mathcal D,\ldots,\mathcal D^{s-2}\) are nonzero, proportional by constants. This is the ordinary Wronskian test over the constants: at a regular analytic point, linear combinations with distinct vanishing orders give a nonzero leading Vandermonde, and the derivation change is triangular. Dividing each column by its own monomial thus expresses the ratio of any two monomials as a ratio of polynomial expressions of weighted degree at most \(K\).

These expressions are integral over \(\mathbf C[q]\) and grow at infinity at most as \(O(q^K)\) under all conjugates. Each nonzero field norm is a polynomial of degree at most \(C\). Thus every finite-point order of the ratio, normalized by local base variable \(q-q_0\), has absolute value at most \(C\) under every conjugate. At a nonzero root of each non-q static factor, all other static factors are nonzero (pairwise coprimality is immediate) and every eigenvalue is a unit. This bounds each corresponding exponent difference by \(C\). At 0 average the orders over all conjugates. The ratio factors carry total eigenvalue exponent zero in each palette, so transitivity bounds the difference of q exponents by \(C\) as well. After removing this last contribution the quartic estimate of §3 gives the remaining bound \(4C\). In the cubic system vary the conjugation of just one palette, swapping the eigenvalue of order \(c\) and either of order \((a+b)/2\), a separation at least 1. Hence any two eigenvalue exponent differences in that palette differ by at most \(2C\); their sum is zero, so each has magnitude at most \(2C\). This proves the claimed bound.

## 5. Cells and a bounded witness

For each pair of terms in each comparison, record either their exact exponent difference vector in \([-E,E]^{\dim\eta}\), or a signed coordinate whose difference is at least \(E+1\). This defines a finite cover by cells cut out by integer affine conditions. Within each cell a scalar identity at one point implies the same identity everywhere. Indeed a linear relation over the constants is a sum of relations of minimal support (subtract a multiple of a smaller one to eliminate one coordinate, and iterate). On each minimal support the monomial ratios are fixed throughout the cell by §4. Each such relation therefore persists. This argument handles even a relation not itself minimal and applies to each scalar separately. It does not require computing the algebraic coefficients.

Include positivity, length and bipartition equality up to a chosen sign, the parity and mod-3 choices, and, when \(r=r'\), a chosen witness coordinate of strict inequality in each orientation to exclude equal and reversed words. Use nonnegative integer variables \(l_i\), \(z_i\) with \(d_i=2z_i+\delta_i\), \(\delta_i\in\{0,1\}\), on both sides and \(u\). There are at most \(d\) variables. All constraints can be given as weak affine inequalities with integer coefficients and constants bounded by \(H\) in magnitude. Indeed the palette exponent coefficients before substituting for the \(d_i\) are bounded by 6 (the term \(q^n\) can add 1); the substitutions double at most the coefficients of \(z_i\) and add only \(O(k)\) constant contributions, bounded by the displayed allowance \(100(k+1)\).

Homogenize with a nonnegative coordinate \(w\), taking integer points of interest at \(w=1\). The cone lies in a nonnegative orthant. Its rays may be generated by nonnegative integral vectors of height at most \(d!H^d\) (intersect with the standard simplex and use cofactors of linearly independent tight rows). Every point is a nonnegative combination of at most \(d+1\) such vectors, by removing linear dependencies. For an integral point with \(w=1\), coefficients of rays with positive final coordinate are at most 1. Subtract the integer parts of the coefficients of all remaining rays. The new point is still integral, still in the cone at \(w=1\), with every coordinate bounded by \((d+1)d!H^d\). This proves the order bound. Conversely adding nonnegative integer combinations of arbitrary zero-final-coordinate rays preserves the cell. Enumerating the bounded points in each cell, testing exact polynomial equality by the original transfer, and retaining all translates of each successful point gives the asserted effective semilinearity.

No assertion is made that the resulting finite tests are practical or that the infinitely many possible values of \(k\) can be bypassed.
