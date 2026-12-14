# Dense binary caterpillars: separating missing leaves by their positions

Partial theorem for Bingham et al., arXiv:2610.31785v1, Conjecture 6.1. It is complementary to dec14-caterpillar-jensen.md, which separates the **present** leaves. This argument uses the same two-mode norm principle and first-conflict idea but a different matrix, tie arc, endpoint factor, spectral jets and final obstruction.

For a binary caterpillar, each site of the nonleaf spine \(0,\ldots,M\) has at most one pendant leaf. Its ends have one; the exceptional small stars may simply be excluded. Call the r internal sites with no leaf defects. Let \(d_1,\ldots,d_{r+1}\) be the successive differences between the list of positions consisting of the left end, defects, and right end. There is an absolute constant \(C_*\) such that if **both** binary trees have
\[
                  \min_j d_j \ \ge\ C_*(r+1),
\]
equality of the full proper-color polynomial \(P(q,t)\) in Conjecture 6.1 implies isomorphism. No common spacing, fixed number of defects or upper bound on their spacings is assumed. The threshold here is existential; no optimization is intended. The common number of vertices and the common number of leaves follow already at \(t=1\) by dec14-caterpillar-five.md §1. Thus M and r agree. If \(r\le1\) the proof below also applies (the defect-free case is immediate).

## 1. Transfer on filled sites and exact two-mode separation

Write \(J=0123\) or a three-element subset of those color labels. Put \(x_i=q^i,\ S=\sum x_i,\ B=SI-\operatorname{diag}x,\ C=B^{-1},\ g_i=x_i(S-x_i),\ G=\operatorname{diag}g,\ T=(\mathbf1\mathbf1^\top-I)G\). The palette scalar is
\[
        F_J=g^\top T^{d_1}C T^{d_2}C\cdots C T^{d_{r+1}}\mathbf1.
\]
Indeed a filled site of color i weighs \(g_i\), and at a defect C removes the pendant leaf. The data give \(F_{0123}\) and \(\sum_{|J|=3}F_J=[t^3]P+2[t^2]P\).

Replace each power \(T^d\) by its spectral expansion \(\sum_i\lambda_i^d\Pi_i\) over a splitting field of rational functions in q. For \(J=0123,013\) and any two eigenvalues \(i,j\), we claim that the sums of the terms using **just these two modes** (one or both may be used) are identical for the two words. This includes the assertion for the single palette 013 although the given data for triples are summed.

Here are details of the spectral facts. For \(p=|J|-1\) the characteristic polynomial is
\[
        y^{p+1}-\sum_{k=2}^{p+1}(k-1)e_k(g)y^{p+1-k},
\]
by the matrix determinant lemma. At \(q=2\) the polynomials for \(T/q\) in 0123 and 013 respectively are
\(y^4-1707y^2-33740y-168168,\ y^3-213y-1080\).
The former reduces modulo 19 to \(y^4+3y^2+4y+1\), irreducible. The resolvent for the pair-product sums of the quartic is \((y+1707)(y^2+4\cdot168168)-33740^2\), irreducible modulo 11 as \(y^3+2y^2+2\). The 013 cubic reduces modulo 11 to the irreducible \(y^3-4y-2\). One may test all monic factors of degree at most two for these assertions (companion script). All are monic polynomials over \(\mathbb Z[q]\) before specialization, so these tests give irreducibility over \(\mathbb Q(q)\) by Gauss's lemma. In particular the generic spectra are simple. For 0123 the Galois group order is divisible by 4 and 3, hence the group is \(A_4\) or \(S_4\), transitive on unordered pairs. Transitivity on unordered pairs follows in the cubic case as well. It suffices to prove the claim for one pair in each palette.

Near \(q=0\) the top roots of \(T/q\) for 0123 and 012 are
\[
         1+\tfrac52 q+O(q^2),\qquad -1-\tfrac12 q+O(q^2).
\]
For 013 the corresponding expansions replace q in the displayed linear terms by \(q^2\) and have error \(O(q^3)\). For example \(g/q\) starts as \((1+q,1,q,0)\) through order one for 0123, and \((1+q^2,1,q^2)\) through order two for 013; substitution in the characteristic polynomial gives the expansions by simple-root lifting. Other roots of \(T/q\) tend to zero. For 023 and 123 the entire transfer is \(O(q^2)\).

Let \(U=\lambda_-/\lambda_+\) for these top modes. For 0123 this is \(-1+2q+O(q^2)\), so one can choose a compact arc of \(|U|=1\) of positive angular measure near \(-1\), with an analytic inverse q, on which these modes strictly dominate the rest. For 013 the ratio is \(-1+2q^2+O(q^3)\); for \(U=-\exp(i\theta)\) with \(\theta>0\) small choose the inverse branch with \(q\sim e^{3\pi i/4}\sqrt{\theta/2}\) by taking a local square root of \((1+U)/2\). The two 012 roots divided by q then have moduli below 1 by order \(|q|\), while those for 013 have moduli \(1+O(|q|^2)\). Thus the 013 pair strictly dominates **all** other triple modes. Restrict to compact subarcs avoiding singularities, zeroes of denominators and eigenvalue collisions; the generic simplicity for 012, 023, 123 follows also from the three-root expansion for 012 and scaling or color reflection. In each case the ratio of any excluded modulus to the common dominant one is bounded by a fixed \(\delta<1\).

Normalize the restricted difference by \(\lambda_+^M\). On the chosen arc it is bounded by \(\exp(O(r+1))\delta^{\min d}\), where the minimum runs over both trees: the total difference is zero, and every excluded term uses at least one excluded mode, while the coefficients are products of \(O(r+1)\) bounded entries and the number of terms exponential in \(r+1\). The restricted expression consists of sums of products of \(O(r+1)\) fixed algebraic functions of U (entries of \(g,C,\Pi_i\)) times \(U^j,\ 0\le j\le M\). Indeed U is nonconstant, so q and these functions lie in a fixed finite extension of \(\mathbb Q(U)\).

Clear the algebraic denominators by multiplying by \(A(U)^{c(r+1)}\), for a fixed nonzero integer polynomial A and fixed c: each of the finitely many functions times A is integral over \(\mathbb Z[U]\), by clearing its monic equation. Take the field norm of this product. It is in \(\mathbb Z[U]\) by integral closure. On the entire unit circle each conjugate is bounded by \(\exp(O(r+1))\), using the uniform root bounds on the monic equations for the individual integral entries and \(|U^j|=1\). These bounds suffice away from finitely many points. One conjugate on the chosen arc additionally has the factor \(\delta^{\min d}\). A nonzero integer polynomial has nonnegative mean log modulus on the circle (factor it and integrate). This is impossible for \(\min d\ge C_*(r+1)\) if \(C_*\) is sufficiently large. Thus the restricted difference vanishes, proving the claim by Galois transport after undoing the common normalization.

## 2. The complementary transfer jets

Take \(q=e^z\) and center the palette by subtracting its mean, writing the resulting labels as \(\gamma_j\) and \(x_j=\exp(\gamma_j z)\). In this section normalize \(g_j=x_j(S-x_j)/p,\ C=p B^{-1}\) and define \(G,T\) with these normalized g. These operations scale all terms by common factors. At \(z=0\) let \(+\) denote the continuation of the simple root p and i any branch at \(-1\). Write
\[
 v_a=((\lambda_a+g_j)^{-1})_j,\quad
 \mu_a=(v_a^\top G v_a)^{-1},\quad
 H_a=\mu_a v_a^\top G C v_a,\quad I=v_+^\top G C v_i.
\]
Then \(g^\top v_a=1\) by the secular equation, and \(\Pi_a=\mu_a v_a v_a^\top G\). Define
\[
 X=\lambda_+/\lambda_i,\quad H=H_+/H_i,\quad
 V=H_+/(\mu_+ I),\quad U_0=\mu_i\mu_+ I^2/(H_i H_+).
\]
The pair identity gives equality on both trees of
\[
 \sum_{\varnothing\ne W\subseteq [r+1]}
    X^{d(W^c)} H^{|W^c|} V^{b(W)} U_0^{m(W)-1},                      \tag{1}
\]
where W is the set of gaps using i, \(d(R)=\sum_{j\in R}d_j\), \(m(W)\) the number of runs, and \(b(W)=[1\in W]+[r+1\in W]\). In fact the all-positive term cancels. Relative to this term each negative run contributes \(U_0 X^{-d({\rm run})}H^{-|{\rm run}|}\) times V at each outer boundary it touches, by the projector factors. Multiply by \(X^M H^{r+1}/U_0\) to get (1).

For clarity, the jet computations are given explicitly. Set
\[
 a=(p-1)/p,\quad \sigma=\tfrac12\sum\gamma_j^2,\quad
 g_j=1+a\gamma_j z+
   \left(\frac{p-3}{2p}\gamma_j^2+\frac{\sigma}p\right)z^2+O(z^3).
\]
The negative branches have \(\lambda_i=-1-a\alpha z-\ell_i z^2+O(z^3)\), where
\[
 \sum_j(\gamma_j-\alpha)^{-1}=0,\quad
 c_\alpha=1/\sum_j(\gamma_j-\alpha)^{-2},\qquad
 \mu_i=a^2 c_\alpha z^2+O(z^3).
\]
These follow by substituting in the secular equation after clearing one order of pole, with the p distinct roots \(\alpha\) (interlacing the \(\gamma_j\)) giving analytic lifts. The positive eigenvalue and \(\mu_+\) have zero linear coefficient by centering, with \(\mu_+(0)=p+1\).

The entries C are \(f(g)\) on the analytic branch \(S f-g f^2=p,\ f=1\) at \(z=0,g=1\). In powers of \(w=g-1\) its first three coefficients at \(z=0\) are \(1,1/(p-1),(2p-1)/(p-1)^3\) and their linear z coefficients vanish. Let \(s_g=\sum g_j,\ a_j=\lambda_j+1\). The cross moments \(v_+^\top G(G-I_{\rm id})^k v_i\) for \(k=0,1,2\) are
\(0,1,s_g-a_+-a_i\); the normalized diagonal moments \(\mu_i v_i^\top G(G-I_{\rm id})^k v_i\) are
\(1,\mu_i-a_i,\mu_i(s_g-2a_i)+a_i^2\). These identities use \(w_j=(g_j+\lambda_a)-a_a\) in each factor, orthogonality and the secular equation. In particular
\[
 I=\frac1{p-1}+\frac{(2p-1)a\alpha}{(p-1)^3}z+O(z^2),\qquad
 H_i=1+\frac{\alpha}p z+O(z^2),\quad H_+=1+O(z^2).
\]
Hence \(V(0)=V_0=(p-1)/(p+1)\), and the linear coefficients of
\(\log(X/(-p)),\log H,\log(V/V_0)\) are
\[
    \alpha\left(-a,-1/p,-(2p-1)/(p(p-1))\right).
\]

For \(p=3\), the two possibilities for \((\alpha^2,c_\alpha)\) are
\((5/4,1/10)\) and \((0,9/80)\). The quadratic coefficients of all g are \(5/6\), so the secular equation gives \(\ell_i=5/6-4c_\alpha/3\). Using trace and \(\sum\mu_j=s_g\) gives
\[
 \lambda_+=3+25z^2/12+O(z^3),\qquad
 \mu_+=4+115z^2/36+O(z^3).
\]
In the expansion of f in w the required coefficients (degrees 0 through 3) are
\(1-5z^2/4,\ 1/2-5z^2/2,\ 5/8,\ 17/16\), respectively, up to terms not affecting the second jet. The k=3 cross moment is
\[
 \sum_j g_j(g_j-1)-(a_++a_i)s_g+a_+^2+a_+a_i+a_i^2
     =(5/9+a^2\alpha^2)z^2+O(z^3).
\]
Thus
\[
\begin{split}
 [z^2]H_+&=-25/72,\\
 [z^2]H_i&=-5/4+(a^2 c_\alpha+\ell_i)/2
               +5a^2(4c_\alpha+\alpha^2)/8,\\
 [z^2]I&=-5/2+5(5/4+\ell_i)/8+17(5/9+a^2\alpha^2)/16 .
\end{split}
\]
The three **logarithmic** quadratic coefficients in the two cases above (nonzero \(\alpha\) first) are respectively
\[
        (49/180,17/120,-49/96),\qquad (1/90,37/90,37/144).
\]

Since \(U_0\) has order two, the constant and linear equations of (1) see only single runs. Divide the linear equation by a nonzero \(\alpha\) (available in either palette). For \(p=3\), subtract \(8/9\) times the \(\alpha=0\) second-order equation from one with \(\alpha^2=5/4\) and divide by \(5/4\). This cancels the two-run terms since their leading coefficients are proportional to \(c_\alpha\). The effective squared first coefficients are those with \(\alpha=1\), and the resulting log curvatures are the indicated combination of the two triples. We have proved equality in (1) for **single runs only**, with the following formal jets:
\[
\begin{array}{c|ccc}
 p &X&H&V\\ \hline
 2& -2\exp(-s/2)&\exp(-s/2)&\tfrac13\exp(-3s/2)\\
 3& -3\exp(-2s/3+17s^2/81)&\exp(-s/3-29s^2/162)&
            \tfrac12\exp(-5s/6-383s^2/648)
\end{array}                                                        \tag{2}
\]
Work through order one for 2 and two for 3.

## 3. Isolating a first conflict

For \(1\le j\le r\) let \(D_j=d_1+\cdots+d_j,\ E_j=M-D_{r+1-j}\), the defect positions from the two ends. Set
\[
       P=V+\sum_{j=1}^r H^j X^{D_j},\quad
       Q=V+\sum_{j=1}^r H^j X^{E_j},
\]
and denote the other word by primes. The single runs in (1) correspond exactly to the product PQ with terms of ordinal sum \(j+l\ge r+1\) omitted (ordinal 0 denotes V). Every omitted term has X exponent at least M. Thus, for both jets (2),
\[
              P Q-P'Q'\equiv0\pmod {p^{M-10}},                       \tag{3}
\]
coefficientwise in the rational p-adic valuation, and the constant equation holds modulo \(p^M\). Indeed after extracting \((-p)^u\) from \(X^u H^j V^b\) with integer u,j and \(0\le b\le2\), a common denominator \(2^8 3^8\) suffices through the required orders. Increase \(C_*\), if necessary, so that the common lower spacing bound K exceeds \(10\cdot 5^6 J_0,\ J_0=100(r+1)\).

Suppose the lists are not equal up to reversal. Define a,b to be the first **occupancy** disagreements in \(Q-P'\) and \(P-P'\) respectively, reversing the first word so \(a\le b\). Put \(e=a+b\). Use
\[
          PQ-P'Q'=(P-P')(Q-P')+P'(P+Q-P'-Q').                      \tag{4}
\]
At \(X=-3\) the product on the right has valuation e. In the sum difference the first nonzero occupancy coefficient, if any, has magnitude at most two so gives the exact valuation. Since \(P'\) is a unit, for \(e<M\) the first discrepancy of summed occupancies is e, necessarily at most \(M/2\) by reflection. If \(e\ge M\) there is no such discrepancy; each of the two separate comparisons then has antisymmetric occupancy differences, so both a,b are strictly below \(M/2\), impossible. Thus \(e\le M/2\), and \(a<b\) since both occupancies at a cannot disagree in the same direction with \(P'\). Before a the two ends agree. At a there is a singleton defect in the two-end list, with the same orientation for both words; at b their singleton orientations differ. One word has a,b on the same side, so \(b-a\ge K\); also \(a\ge K\).

Choose a radius \(R\in\{5^j J_0:0\le j\le6\}\) such that no defect is at a distance in \([R,4R]\) after a, after b, or on either side of e. Indeed at most one additional distinct position can be near a on the right: it must be on the opposite side in each word and the summed occupancies agree. The same holds at b. At most four occurrences can be near e, one from each list. These at most six distances cannot meet all seven disjoint annuli.

The **multisets of ordinals** at every occupied position before \(e-R\) also agree. A first discrepancy t must be a singleton: before it the unordered pair of current counts on the sides agrees, since each earlier singleton incremented the side with its specified ordinal, and each double incremented both. The two ordinals at t differ by a nonzero integer w with \(|w|\le r\). In the next \(J_0-1\) steps there is at most one further occupied position, which must be on the opposite side in each word and hence has ordinal difference \(-w\). Here \(t<e-4R\) by the vacant annulus. At \(p=3\), the linear coefficient of \(P+Q-P'-Q'\) up to \(t+J_0-1\) is
\[
             -(w/3)(-3)^t
\]
times either 1 or \(1-(-3)^j\) for some \(0<j<J_0\): derivatives of X cancel. The multiplier and the leading constant \(V_0=1/2\) of \(P'\) are units. The remaining contributions in (4) all have valuations at least \(t+J_0-10\), as the product starts at e and the nonconstant-in-X part of \(P'\) at K. This contradicts (3), proving ordinal agreement and cancellation at every required jet order before \(e-R\).

Prior counts from the two ends agree at a by symmetry and at b because the same counts have been used in both words up to b, but b uses opposite sides with the same ordinal. Denote the ordinals at a,b by m,n and put \(J_*=m+n\). The possible second point in the forward R-window at a (resp. b) has the same ordinal m (resp. n) and opposite orientation. Its positive offset is denoted \(\beta_1\) (resp. \(\beta_2\)). Put
\[
        D(X)=(1-X^{\beta_1})(1-X^{\beta_2}),
\]
replacing a missing factor by 1. These come, up to signs and monomials, from the two differences in the product in (4).

In the R-window centered at e, record every occurrence at \(e+t\) with ordinal j and sign \(\epsilon\) according to the word, choosing the overall sign to put the product on the other side of (4). There are at most two occurrences of either sign. In each of the two jet rings we have the **exact** identity
\[
             V\sum\epsilon H^j X^t=H^{J_*}D(X).                       \tag{5}
\]
Indeed multiply (4) by \(X^{R-e}\). All discarded terms have new exponent at least \(5R\) by the annuli and prior cancellation, including those of \(P'-V\) times the sum difference. Omitted terms of (3) start at exponent \(M-e+R\ge5R\). Hence the difference in (5) times \(X^R\) has coefficients of valuation at least \(5R-10\). Its at most eight terms have X exponents in \(0,\ldots,3R\) and H exponents at most \(2r\); after multiplying by \(2^8 3^8\), their sum at any jet order is an integer bounded in absolute value by \(10^{10}(R+1)^2 p^{3R}<p^{5R-10}\), by (2) and \(R\ge200\). This gives (5) over the rationals.

## 4. Unique candidate trade and its obstruction

Write \(L(x)=\sum\epsilon x^t\). At both \(x=-2,-3\), (5) gives
\[
              (1+x)L(x)+(1-x)D(x)=0
\]
because \(V_0=-(1+x)/(1-x)\). This is a Laurent polynomial identity: each coefficient has absolute value at most five (two for the first product and three for the second). The lowest nonzero coefficient would be divisible by both 2 and 3.

Since \(D(-1)=0\), at least one factor is present and has even exponent \(\beta\). With only this factor,
\(L=-(1-x)(1-x+\cdots-x^{\beta-1})\)
has absolute coefficient sum \(2\beta\). A second odd exponent makes this sum double by alternating signs. If both exponents are even take \(\beta\) the smaller; the two translates overlap at most at a single endpoint, so the sum would be at least \(4\beta-2\ge6\). But the sum is at most four. Thus the only case is
\[
                  D=1-x^2,\qquad L=-1+2x-x^2.
\]
All four lists contribute one occurrence. Their unordered entering counts agree by §3. Let A,B be the ordinals of the negative occurrences at offsets 0 and 2; the two positive ones at 1 have the same multiset of ordinals. Cancel \(1-X\) in (5), obtaining
\[
               V\big(XH^{B-J_*}-H^{A-J_*}\big)=1+X .                 \tag{6}
\]
Differentiating (6) at zero in (2) gives
\(p(B-J_*)+(A-J_*)=-3-2/(p-1)\)
for \(p=2,3\). Thus \(B-J_*=1,\ A-J_*=-7\). But at \(p=3\) the coefficient of \(s^2\) in left minus right of (6) is
\[
 -\frac32\left(\frac{(-3/2-1/3)^2}{2}
                 -\frac{383}{648}+\frac{17}{81}-\frac{29}{162}\right)
 -\frac12\left(\frac{(-5/6+7/3)^2}{2}
                 -\frac{383}{648}+\frac{203}{162}\right)
 +3\left(\frac{(-2/3)^2}{2}+\frac{17}{81}\right)
       =-\frac{23}{18}.
\]
This contradicts (6). Therefore the defects, and hence the tree, agree up to reversal.

The companion dec14-caterpillar-dual.py is a consistency check for the irreducibility tests, the jets by direct secular lifting, projected subset expansion, and final rational arithmetic. The proof's inverse argument does not infer unrestricted results from finite sampling.
