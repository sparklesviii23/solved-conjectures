# An inverse for dilated spine gaps via two Taylor coefficients

Partial theorem for Bingham et al., arXiv:2610.31785v1, Conjecture 6.1. The color-usage variable t is retained. Unlike dec14-caterpillar-blocks.md, this argument needs only **linear** separation in the pendant mass for arbitrary positive integral directions. It applies when **both** caterpillars have the stated gap form. No condition on the alignment, size, equality or relative order of the individual directions is needed.

## 1. Result

Use the canonical nonleaf-spine representation
\[
 B^{e_0} A^{d_1} B^{e_1}\cdots A^{d_r}B^{e_r}
 \qquad(e_i,d_j\ge1),
\]
where B attaches a pendant leaf and A advances an edge on the spine. Write \(L=\sum e_i\), \(M=\sum d_i\). As in dec14-caterpillar-five.md §1, the four-color polynomial determines both L and M. The case \(M=0\) is a star, so suppose \(M>0\).

**Theorem.** Fix a prime \(\ell>\max(31,L)\) and a power \(K=\ell^\nu\), \(\nu\ge1\). Let \(m_\ell\) be the least common multiple of the orders of \(-2,-3\) in \(\mathbf F_\ell^\times\) (one may simply use \(\ell-1\)). Suppose that on each of the two words
\[
 d_j=K a_j+\delta_j,\qquad a_j\ge1,\qquad
 \delta_j=m_\ell z_j,\quad |z_j|\le(\ell-1)/2
\]
with integer parameters. Let D be the larger of the two sums of \(|\delta_j|\). If \(K>20000(L+D+1)\), equality of the full invariant implies equality of the two words up to reversal.

In particular, two caterpillars in which all positive bare-spine gaps between pendant-bearing sites are multiples of the same prime power \(K>20000(L+1)\), with underlying prime \(\ell>\max(31,L)\), are distinguished unless isomorphic. For example no upper bound on the spacing ratios, leaf counts per site (apart from L), or number of gaps is used. In this special case only the order-two identity below is needed.

Write \(\partial H=H-H'\) for differences between the two words. Since \(M\) agrees and \(2D<K\), both \(T=\sum a_j\) and \(\Delta=\sum\delta_j\) agree. Use \(T_k=\sum_{j\le k}a_j\) and \(D_k=\sum_{j\le k}\delta_j\), including \(T_0=D_0=0\). Work over the algebraic closure k of \(\mathbf F_\ell\); no sums over positions are assumed to be short compared with the characteristic.

## 2. Separation into independent variables

Use the four-color scalar and the sum of the four three-color scalars, respectively. Both are known since the latter is the coefficient of \(t^3\) plus twice that of \(t^2\). For a palette J with \(p+1\) colors from 0 through 3 put \(x_c=q^c,\ X=\operatorname{diag}(x),\ S=\sum x_c\),
\[
 A=\mathbf1 x^{\mathsf T}-X,\qquad B=SI-X .
\]
Evaluate the word between \(x^{\mathsf T}\) and \(\mathbf1\). Expand each A-power by its eigenvalues \(\lambda_i\) and projectors \(P_i\). For a list of modes \(\xi=(\xi_1,\ldots,\xi_r)\) set
\[
 C_\xi=x^{\mathsf T}B^{e_0} P_{\xi_1} B^{e_1}\cdots
              P_{\xi_r}B^{e_r}\mathbf1,\qquad
 U_\xi=C_\xi\prod_j\lambda_{\xi_j}^{\delta_j},\qquad
 V_\xi=\prod_j\lambda_{\xi_j}^{a_j}.
\]
In either scalar identity the signed sum \(\sum_\xi\pm U_\xi(q)V_\xi(q)^K\) is zero, summing over both words and all palettes included.

At \(q=1+z\) each eigenvalue has a power series over k: one root has constant term p, and the other p roots separate by their linear coefficients, as detailed in §4. We choose these series for all eigenvalues. For palette 123 use 012 with all eigenvalues multiplied by q; this adds \(q^{L+1+\Delta}\) to U as a factor and \(q^T\) to V.

The U factors admit a common nonzero polynomial multiplier such that all their k-linear combinations, after multiplication, are integral over \(k[q]\), of order at \(q=1\) at most \(216(60L+24D+10)\) if not identically zero. Here are details. For a characteristic polynomial \(P(t)\) use the projectors \(\operatorname{adj}(\lambda_i I-A)/P'(\lambda_i)\). Multiply by \((\prod P'(\lambda_i))^L\), over all roots for 0123 or over all nine roots for 012,013,023. Give q weight 1 and each eigenvalue weight 3. Both numerator entries and denominator cost at most \(3p\), so the projector part after clearing costs at most \(54L\). The B powers and initial vector cost \(3L+3\). To clear negative powers of eigenvalues, use the product of the remaining eigenvalues divided by \(\pm p q^{\sum_{c\in J}c}\), costing at most 9 per occurrence outside the monomial denominator. Multiplication by \(q^{7D}\) clears every such monomial including 123's possible negative extra shift. Thus \(60L+24D+10\) bounds the total weighted degree. The field degree is at most \(4!=24\) or \((3!)^3=216\). The norm of a nonzero cleared combination is a nonzero polynomial of degree at most 216 times this bound: at infinity every conjugate of each eigenvalue has growth at most 3 by its monic equation. All conjugates are integral at \(q=1\), proving the order bound.

Consequently
\[
       \sum_\xi\pm U_\xi(Q)\,\widehat V_\xi(q)=0,                 \tag{1}
\]
with Q and q **independent**, where the hat raises the expansion coefficients at \(q=1\) to their K-th powers, leaving the variable unchanged. Indeed, multiply the original sum by the clearing factor and write \(V_\xi(1+z)=\sum_j c_{\xi,j}z^j\). The coefficient multiplying \(z^{Kj}\) in the grouped expression is the cleared linear combination with constants \(\pm c_{\xi,j}^K\). For \(j=0\) it vanishes to order at least K and hence identically. Inductively the same is true at every j; this proves (1) after removing the multiplier. On q-side roots the hat merely permutes the root labels, preserving the root with value p. Denote these q-side eigenvalues henceforth by \(y_i\); labels on the Q-side still refer to the original Taylor branches.

## 3. Permutation facts over k(q)

For 0123 the group of the eigenvalues is \(S_4\). Write \(E_i\) for the elementary symmetric functions of \(1,q,q^2,q^3\). The quartic is \(x^4-E_2 x^2-2E_3 x-3q^6\). Its roots at zero start as \(q^{1/2},-q^{1/2},-2q^2,-(3/2)q^3\), by the simple-root equations after scaling. Thus there is a transposition, and the degrees at infinity are \(3\) minus the zero orders by color reversal. A monic factor has polynomial coefficients and monomial constant term. A linear factor would have integer zero order 2 or 3 but degree 0 or 1. In a quadratic splitting the two half-order roots stay together; their product has order and degree 1, so their degrees at infinity are 0 and 1. Their sum has order 2 by the other roots and degree at most 1, impossible. This proves transitivity.

If the graph of conjugates of the transposition is connected, those transpositions generate \(S_4\). Otherwise its two edges form an invariant partition into two pairs. The sum z of the two pair products would then be a polynomial root of
\[
 z^3+E_2 z^2+12q^6 z+12E_2q^6-4E_3^2=0.
\]
The two cross-pair choices have order \(5/2\) at zero; hence the rational root is unique and by reciprocity \(z(q)=q^6 z(1/q)\). But the integer-order root begins \(-E_2+4q^4+O(q^5)\), since \((z+E_2)(z^2+12q^6)=4E_3^2\). Its coefficients at \(q^2,q^4\) are \(-1,3\), contradiction.

For the triples 012,013,023 we have **independent** \(S_3\) actions. For \(J=abc,\ a<b<c\), the cubic is
\[
 x^3-(q^{a+b}+q^{a+c}+q^{b+c})x-2q^{a+b+c}.
\]
Its roots at zero start as \(\pm q^{(a+b)/2},-2q^c\), at infinity as \(\pm q^{(b+c)/2},-2q^a\). The two exponent lists are disjoint in each case, ruling out a monomial root. The discriminants take the form \(4q^{3(a+b)}(q-1)^2 f_J\), where
\[
 f_{012}=1+5q+15q^2+5q^3+q^4,\qquad
 f_{013}=1+2q+6q^2+13q^3+23q^4+12q^5+5q^6+q^7,\qquad
 f_{023}=q^7 f_{013}(1/q).
\]
The absolute discriminant of their product is \(2^{24}3^{61}7^9 13^{14}19^4 31^6\) by direct integer calculation. These factors are nonzero at 0 and 1 in our characteristic. A root of one f therefore supplies a transposition in just that cubic: the other roots lift simply, and the remaining quadratic has discriminant of order one. Transitivity in each factor and conjugation give the stated independent actions.

## 4. Single runs at the series origin

Take the Taylor expansion on the Q side, \(Q=\exp z\) through order four. Only truncated exponentials of bounded degree are needed. Center the color labels at the palette mean so the weights become \(\exp(\gamma_c z)\), \(\gamma_c=c-\operatorname{mean}(J)\). The original contributions differ by the common-in-palette multiplier \(\exp((L+1+\Delta)\operatorname{mean}(J)z)\), which will not affect the first potentially distinct coefficient since all earlier coefficients agree **within each palette**.

Use index 0 for the positive branch \(\lambda_0=p+O(z^2)\) and \(i\ne0\) for the negative branches \(\lambda_i=-1-\alpha_i z+O(z^2)\). Put
\[
 r_i=(1/(\lambda_i+x_c))_c,\qquad
 \mu_i=(r_i^{\mathsf T} X r_i)^{-1}.
\]
These vectors have \(x^{\mathsf T}r_i=1\) by the secular equation \(\sum x_c/(\lambda_i+x_c)=1\). We have \(\mu_0=p+1+O(z)\) and
\[
 \sum_c(\gamma_c-\alpha_i)^{-1}=0,\qquad
 \mu_i=c_i z^2+O(z^3),\quad c_i=\left(\sum_c(\gamma_c-\alpha_i)^{-2}\right)^{-1}.
\]
Indeed substitute \(\lambda=-1-z\alpha\) in the secular equation, multiply by z, and use the simple roots in the following table (the same simple-root argument for \(Q=1+z\) before centering shifts all slopes by the mean):
\[
 \begin{array}{c|l}
 J&(\alpha_i,c_i)\\\hline
 0123&(0,9/80),\quad(\pm\sqrt5/2,1/10)\\
 012,\ 123&(\pm\sqrt3/3,1/9)\\
 013&(\pm\sqrt7/3,7/27\pm10\sqrt7/189)\\
 023&(-\alpha_i,c_i)\ \text{from 013}.
 \end{array}
\]
The projectors are \(\mu_i r_i r_i^{\mathsf T}X\). For local amplitudes put \(K_i(e)=r_i^{\mathsf T}XB^e\mathbf1,\ Z_{ij}(e)=r_i^{\mathsf T}XB^e r_j\). Then
\[
 C_\xi=K_{\xi_1}(e_0)K_{\xi_r}(e_r)
    \prod_{j=1}^r\mu_{\xi_j}\prod_{j=1}^{r-1} Z_{\xi_j,\xi_{j+1}}(e_j).
\]
At the origin \(\mu_i Z_{ii}(e)\to p^e,\ K_0(e)\to p^e\). If \(i\ne0\),
\[
 K_i(e)/p^e\ \longrightarrow\ 1-e(p+1)/p,\qquad
 Z_{0i}(e)/p^e\ \longrightarrow\ -e/p.
\]
For distinct modes \(Z_{ij}(e)\) is regular. To see all assertions directly, write \(B=(SI+A)-\mathbf1x^{\mathsf T}\). In a product, any term with a rank-one selection is regular when evaluated between the mode vectors, since \(x^{\mathsf T}r_i=1\). The no-selection term is diagonal for \(Z\) and gives \((S+\lambda_i)^e/\mu_i\). For \(K_i\), subtract from \((S+\lambda_i)^e\) the sum over first rank-one selections of \((S+\lambda_i)^a x^{\mathsf T} B^{e-1-a}\mathbf1\), \(0\le a<e\). For the mixed limit use \(Z_{0i}(0)=0\) and \(B^e/p^e=I-(e/p)\operatorname{diag}(\gamma_c)z+O(z^2)\), together with \(\sum\gamma_c/(\gamma_c-\alpha_i)=p+1\).

Each maximal constant run of negative labels costs order at least two, by using \(\mu_i Z_{ii}\) within runs. If the only such run occupies gaps \(l+1,\ldots,k\) with label i, put
\[
 \eta_p=p/(p+1),\qquad w_j=e_j-\eta_p[j=0\ \text{or}\ j=r].
\]
The normalized Q-side amplitude \(C_\xi/((p+1)p^L)\) then starts with
\[
 z^2\,\frac{p+1}{p^2}\, c_i w_l w_k .
\]
This includes the all-negative constant assignment (\(l=0,k=r\)). For each such run the choice of offsets multiplies \(C_\xi\) by
\[
 \lambda_0^\Delta\big(\lambda_i/\lambda_0\big)^{D_k-D_l}
   =\lambda_0^\Delta(1+\alpha_i z+O(z^2))^{D_k-D_l},            \tag{2}
\]
because \((-1/p)^{\delta_j}=1\). More generally every assignment gets the common multiplier \(p^\Delta\) at leading order.

## 5. Recovery at order two

For \(p=2,3\) define
\[
 f_p(t)=\partial\sum_{0\le l<k\le r}w_lw_k(t^{T_k-T_l}-1).
\]
The difference in the all-positive \(C_\xi\) starts at order at least two, and its order-two term is the negative sum of all one-negative-run differences. Indeed, artificially setting every eigenvalue power equal to one in the expansion with coefficients \(C_\xi\) leaves \(x^{\mathsf T}B^L\mathbf1\), independent of the word. The actual all-positive U factor additionally has only the common \(\lambda_0^\Delta\). Thus the order-two identities from (1), after removing \((p+1)^2p^{L+\Delta-2}\), are
\[
    \sum_J y_0^T\sum_{i\ne0} c_i f_p(y_i/y_0)=0                 \tag{3}
\]
for the full palette alone or for the four triples together. Here and below the y's belong to the palette specified by the summand.

We record two elementary separation rules also needed later.

* For the full palette replace \(c_i\) by \(c_i\alpha_i^s\) with \(s=0,1,2\) (zeroth powers one). These weights are not all equal. Permuting the negative labels in (3) while fixing \(y_0\) forces the three values of the same polynomial f at \(y_i/y_0\) to coincide. It follows f is constant: choose a place at zero after conjugation with denominator of order \(1/2\), and two numerators of orders 2,3. A first nonconstant monomial would have different positive valuations on those two ratios. Thus \(f_3=0\) since \(f_3(1)=0\).

* For triples with the same replacement of weights, an independent swap of the two nonzero labels in 013 forces \(f(t)=f(-1-t)\), using the zero sum of the three eigenvalues and the unequal weights from the table. Here \(t=y_1/y_0\) is nonconstant by the distinct valuations after conjugation. For \(s=1\), the sum of the two 013 weights is \(20/81\ne0\); applying another independent swap now forces \(f(t)=t^T f(1/t)\). In particular an anti-palindromic f of degree at most T must be zero. For \(s=0,2\) suppose f already satisfies \(f(t)=t^T f(1/t)\). Then the homogeneous polynomial \(x^T f(y/x)\) on \(x+y+z=0\) is invariant under all permutations. By averaging a lift over the six permutations and writing a symmetric polynomial in the elementary functions, it is
\[
       \sum_{2a+3b=T} h_{ab} E_2^a E_3^b ,
\]
where now \(E_2=-(q^{i+j}+q^{i+k}+q^{j+k}),\ E_3=2q^{i+j+k}\) on palette ijk. Equation (3) becomes the sum of these expressions weighted by \(\sum_{i\ne0} c_i\alpha_i^s\) over J. A nonzero least b has lowest order \(a+3b\) on 012; on 013,023,123 the orders are \(a+4b,2a+5b,T+a+3b\). The former is strictly least except for a tie with 013 if \(b=0\), and the lowest possible order increases with b. For \(s=0\) the weights on 012,013 are \(2/9,14/27\); for \(s=2\) they are \(2/27,98/243\). Neither the first weight nor their sum vanishes. Thus all \(h_{ab}\) vanish and hence \(f=0\).

To apply the second rule put \(P=\sum e_k t^{T_k}\), \(P^*=t^T P(1/t)\), \(P_p=P-\eta_p(1+t^T)\). Autocorrelation gives
\[
 \partial(P_p P_p^*)=t^T\big(f_p(t)+f_p(1/t)\big).
\]
The constant term inside the parentheses follows by evaluating at 1 since \(P_p(1)=L-2\eta_p\). Comparing the positive-distance coefficients for the two endpoint shifts and then evaluating at 1 gives
\[
 f_2-f_3=(\eta_3-\eta_2)\partial(P+P^*).
\]
Thus \(f_2\) is palindromic and zero by the rule. We have obtained both the sum and product of \(P,P^*\), which determine the unordered pair in the field \(k(t)\). As every \(e_i\) is in \([1,L]\) and \(\ell>L\), this fixes the integral e profile and its cut positions \(T_i\), hence every \(a_j\), after a possible reversal. This completes the zero-offset case.

## 6. Offset recovery through order four

Keep the orientations just aligned. At order three each palette has only the variation from the linear offset term in (2), since the positive assignment is identical and two negative runs cost order four. We obtain (3) with weights \(c_i\alpha_i\) and polynomials
\[
 R_p(t)=\sum_{l<k}w_l w_k\,\partial(D_k-D_l)t^{T_k-T_l}.
\]
By the first rule \(R_3=0\), as there is no constant. Put \(U(t)=\sum e_k\partial D_k\,t^{T_k}\); neither endpoint contributes. Then
\[
 P_3^* U-P_3 U^*=t^T(R_3(t)-R_3(1/t))=0,\qquad
 R_2-R_3=(\eta_3-\eta_2)(U-U^*).
\]
Thus \(R_2\) is anti-palindromic and zero by the second rule. Now \(U=U^*\); unless \(P=P^*\), this gives \(U=0\), so every offset agrees modulo \(\ell\).

Suppose \(P=P^*\). The equality \(U=U^*\) here means \(\partial D_k=\partial D_{r-k}\) at every k. Write
\[
  M_k=(D_k+\Delta-D_{r-k})/2,\qquad
  Z_k=(D_k+D_{r-k}-\Delta)/2 .
\]
The \(M_k\) agree across words, the \(Z_k\) are symmetric, and \(Z_0=Z_r=0\), all in k. Reversing a gap profile keeps M and negates Z in these coordinates.

At order four, assignments with at least two negative runs still contribute no difference because their leading factor is independent of the offsets. Single-run amplitudes via (2) have differences comprising a term linear in \(\partial(D_k-D_l)\) and one proportional to \(\tfrac12\alpha_i^2\partial((D_k-D_l)^2)\). The linear terms cancel in mirror pairs: reversing the run preserves the full \(C_\xi\) by self-adjointness and palindromic e, as well as the run mass, but negates \(\partial(D_k-D_l)\). Thus (3) holds with weights \(c_i\alpha_i^2\) and
\[
 V_p(t)=\sum_{l<k}w_l w_k\,\partial((D_k-D_l)^2)t^{T_k-T_l}.
\]
The previous vanishing at order three holds within each palette, so the centering in §4 still applies. We have \(V_3=0\) by the first rule, and
\[
 V_2-V_3=2(\eta_3-\eta_2)\sum_{k=1}^{r-1} e_k\,\partial(Z_k^2)t^{T_k}
\]
by comparing intervals abutting an endpoint. This is palindromic. The second rule gives \(V_2=0\), so the \(Z_k^2\) agree individually.

Finally in \(V_3\) the cross terms with \(M_k-M_l\) cancel under reflection, while the pure squares on either endpoint of every interval agree individually. Consequently all coefficients of
\[
      \left(\sum_{k=0}^r w_k Z_k t^{T_k}\right)^2
\]
agree between words, using symmetry to identify this square with its autocorrelation. The signs of the symmetric data Z therefore agree globally up to a single common sign. All interior weights are nonzero; reversing the rival if necessary recovers each \(D_k\) and hence each \(\delta_j\) modulo \(\ell\). The stated interval for \(z_j\) consists of exactly \(\ell\) consecutive possibilities and \(m_\ell\) is prime to \(\ell\), so the offsets agree as integers. This proves the theorem.

## 7. Checks and remaining limitation

The companion dec14-caterpillar-frobenius.py independently checks the discriminant integer, root-series data and the order-two through order-four single-run formulas on finite examples. These checks do not replace the argument and no bounded-order inference is used. The transfer to independent variables in (1) relies on a common large prime-power scale; without that, general reconstruction remains open.
