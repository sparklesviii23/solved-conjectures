# Long common terminal stretches: uniform separation by four colors alone

This note studies Bingham et al., arXiv:2610.31785v1, Conjecture 6.1, using the binary encoding and projective lemma of dec14-caterpillar-root.md. It treats a **common** long stretch, not arbitrary pairs.

**Theorem.** Fix \(a\ge0,\ a\ne3\), \(T=B^a A\). Let \(w,v\) be arbitrary oriented fragments, each ending in B or empty, with at most \(h\) letters. If
\[
 x^{\mathsf T}T^s w\mathbf1=x^{\mathsf T}T^s v\mathbf1,\qquad
 s>432h+9504(a+1)+434,
\]
then \(w=v\). For \(a=0\) it suffices that \(s>216h+4970\). Here \(x=(1,q,q^2,q^3)^{\mathsf T},\ A=\mathbf1 x^{\mathsf T}-\mathrm{diag}(x),\ B=(\sum x_i)I-\mathrm{diag}(x)\). Thus the data at \(t=1\) alone suffice. For \(a=0\) change the first A to B to obtain the physical canonical word, using \(x^{\mathsf T}A=x^{\mathsf T}B\). In the empty-fragment case a last A can likewise be read as B. The constants are coarse and explicit.

## Spectral facts

Write \(D=3(a+1)\), and \(Y_i=x_i B_{ii}^a\). Then \(T\) is similar to \(A B^a=\mathbf1Y^{\mathsf T}-\mathrm{diag}(Y)\) by conjugation with \(B^a\), and \(x^{\mathsf T}B^a=Y^{\mathsf T}\). Direct expansion gives the monic characteristic polynomial
\[
 P(t)=t^4-e_2(Y)t^2-2e_3(Y)t-3e_4(Y).
\]
The \(Y_i\) are distinct rational functions: for \(i=0,3\), \(Y_0/Y_3=q^{a-3}\), so the restriction \(a\ne3\) is essential here. Other pairs have distinct factors by the coprime \(q,1+q+q^2,1+q^2+q^3,1+q+q^3\) decomposition.

For real positive generic \(q\), the similar symmetric rank-one perturbation \(\sqrt Y\sqrt Y^{\mathsf T}-\mathrm{diag}(Y)\) has one positive eigenvalue and three negative ones by congruence with \(J-I\). They are distinct when the \(Y_i\)'s are distinct by the simple secular equation \(\sum_iY_i/(t+Y_i)=1\). No two eigenvalues have constant ratio: any two negative ones tend to \(-3^a\) as \(q\to1\), so proportionality would imply equality. A putative positive-negative ratio must be \(-3\) or \(-1/3\) by the same limit, excluded by the expansions below.

At \(q=0\) sort the orders of \(Y_i\) as \(b\le c\le e\le f\), the multiset \(\{a,1,2,3\}\). The first pair of eigenvalues has order \((b+c)/2<e\) with opposite nonzero leading coefficients. The other orders are \(e,f\). To see this, substitute \(t=q^\nu z\) at each stated order and keep the lowest terms. At the first order the two nonzero roots come from \(z^4-\mathrm{lc}(e_2)z^2\); if \(e<f\) the next two nonzero roots come separately from balancing the quadratic and linear terms, then the linear and constant terms. Each nonzero leading root is simple, so ordinary formal coefficient recursion gives all roots in \(\mathbf C((q^{1/2}))\). At infinity, \(Y_i(q)=q^D Y_{3-i}(q^{-1})\), giving the same four orders shifted by \(-D\). Any two unequal orders differ by at least \(1/2\), and by at least 1 if \(a=0\).

At other finite points \(q=c\ne0\) all eigenvalues are bounded by monicity; they are bounded away from zero unless some \(B_{ii}(c)=0,\ a>0\). The three factors \(1+q+q^2,1+q^2+q^3,1+q+q^3\) are pairwise coprime, with only simple roots (the latter two are distinct irreducible cubics by the rational-root test). At roots of either cubic, precisely one \(Y_i\) vanishes to order \(a\) and \(e_3(Y)\) is a unit. Exactly one eigenvalue therefore tends to zero, at order \(a\) by the product. At the quadratic, precisely \(Y_0,Y_3\) vanish to order \(a\), \(e_2(Y)\) is a unit and \(e_3\) vanishes to order at least \(a\). Two eigenvalues are units, and each of the two tending to zero is \(O(|q-c|^a)\), by absorbing the quartic term into the quadratic and bounding the linear and constant terms. Their product has order \(2a\), so both are comparable to \(|q-c|^a\).

For every pair of distinct eigenvalues \(\lambda_i,\lambda_j\), some conjugate of their ratio is unbounded at one of these finitely many points or infinity. Otherwise the elementary symmetric functions of those conjugates are rational functions bounded everywhere and thus constant, contradicting nonconstant ratio. The growth rate is at least order \(1/2\), and at least order 1 if \(a=0\); here only an unbounded sequence approaching a point is needed, passing to a fixed pattern of the finitely many growth rates.

## A valuation and Wronskian estimate

Work in the splitting field over \(\mathbf C(q)\), of degree at most 24. Assign weight 1 to \(q\), weight \(D\) to each eigenvalue variable. A nonzero polynomial expression \(G(q,\lambda_1,\ldots,\lambda_4)\) of weighted degree at most \(K\) has size between constant multiples of \(|q-c|^{24K}\) and 1 at each finite point, and between constant multiples of \(|1/q|^{23K}\) and \(|q|^K\) at infinity. Indeed the product of all its conjugates (with multiplicity over the splitting field) is a nonzero polynomial by integrality, of degree at most \(24K\) by the expansion at infinity. Each conjugate is regular at finite points and has growth at most \(O(|q|^K)\) at infinity; bounding the remaining at most 23 factors gives the lower bounds. Ratios of two such expressions therefore have growth of order at most \(24K\).

Put \(g=(w-v)\mathbf1\), whose coordinates have polynomial degree at most \(3h\). The assumed equality gives
\[
 0=\sum_{i=1}^4 f_i,\qquad
 f_i=\lambda_i^s \frac{U(\lambda_i)}{P_t(\lambda_i)},\qquad
 U(t)=x^{\mathsf T}\operatorname{adj}(tI-T)g .
\]
The weights of \(P,U\) are at most \(4D,L=3+3D+3h\). With \(b=P_t\), use the operator \(\partial U=b U_q-P_q U_t\); its evaluation divided by \(b\) is total differentiation with respect to \(q\). Define \(U_0=U\) and
\[
 U_{j+1}=t b\,\partial U_j-(s-j)P_q b U_j-(2j+1)t U_j\,\partial b .
\]
Then
\[
 f_i^{(j)}=\lambda_i^{s-j} U_j(\lambda_i)/b(\lambda_i)^{2j+1},
 \qquad \mathrm{wt}(U_j)\le L+(7D-1)j .
\]

If any \(f_i\) is nonzero, choose a minimal dependent subset of size \(k\) over \(\mathbf C\) among the nonzero terms. All Wronskians of \(k-1\) of these are nonzero constant multiples of each other by column multilinearity and the Wronskian test. For the latter, take any ordinary nonsingular complex point, use column operations to produce distinct lowest Taylor orders, and take the nonzero leading Vandermonde determinant. In the Wronskian matrix (rows \(j=0,\dots,k-2\)), extract from column \(i\) the factor
\(\lambda_i^{s-k+2}/b(\lambda_i)^{2k-3}\).
Remaining entries have weight at most \(L+7D(k-2)\); each maximal minor has weight at most \(3(L+14D)\). Comparing minors omitting \(i,j\) respectively expresses
\((\lambda_i/\lambda_j)^{s-k+2}\)
as a ratio of two polynomial expressions of weighted degree at most
\[
 K=3(L+14D)+15D=9+9h+66D .
\]
Taking a branch where their eigenvalue orders differ by at least \(1/2\) now forces \(s\le2+48K\), contradictory. For \(a=0\) the corresponding bound is \(s\le2+24K\).

Thus every \(f_i\) vanishes, so \(x^{\mathsf T} T^j g=0\) for every \(j\ge0\). When \(a\ne3\), the rows \(Y^{\mathsf T}(AB^a)^j\) for \(j=0,\ldots,3\) are triangular combinations of \(Y^{\mathsf T}\mathrm{diag}(Y)^j\) with leading coefficient \((-1)^j\); these are independent by Vandermonde. Hence \(g=0\), and projective rooted injectivity proves the theorem.

The excluded value \(a=3\) has one unobserved mode from \(Y_0=Y_3\); the proof there only yields \(g_1=g_2=g_0+q^3g_3=0\). No reconstruction claim is made for that case.
