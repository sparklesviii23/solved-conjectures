# Two dominant modes and a linear minimum-spacing reconstruction theorem

Partial result on Bingham et al., arXiv:2610.31785v1, Conjecture 6.1. This is not a proof of unrestricted reconstruction.

A caterpillar with at most one pendant leaf at each site of the nonleaf spine has canonical word
\[
       B A^{d_1} B A^{d_2} \cdots B A^{d_r} B,
       \qquad d_j\ge1 .
\]
B attaches a pendant leaf, A advances one edge of the spine. Put \(L=r+1,\ M=\sum d_j\). The order, L, and hence M are determined even at \(t=1\) by dec14-caterpillar-five.md §1. We consider \(r\ge1\).

**Theorem.** The full principal specialization with t retained distinguishes every two such caterpillars when the spacings on **both** sides are at least
\[
                      10^{12}L .
\]
There is no common-scale, alphabet or upper-bound restriction. If on just the first side all spacings are at least \(10^{12}L\cdot401^L\), the tree is distinguished against **all** caterpillars, including those with multiple leaves at sites. The constants here are deliberately coarse.

For the last statement, use the fold in dec14-caterpillar-scalar.md §1 (equivalently perron.md §1 started with budget \(10^{12}L\)). After at most L−1 steps the budget is \(\le10^{12}L\cdot401^{L-1}\), so at least one spacing remains. The same positive-mode norm and 3-adic argument exclude any folding. Thus every positive spacing is at least \(10^{12} L\), and perron.md gives equality of the unordered endpoint and interior multiplicity multisets, here all ones.

The proof first isolates exactly, as identities of algebraic functions, the projections to any pair of modes in two different palettes. This part works even for arbitrary block sizes. For singleton B blocks the resulting inverse uses two first-order signatures and an order-two correction. Signs in the latter matter: the final local discrepancy has zero value and zero first derivative, but its second coefficient is \(1/108\).

## 1. Isolating mode pairs via unit-circle norms

Use the two palettes \(J=0123,013\), meaning the indicated color labels. The data give \(F_{0123}\) and \(F_{012}+F_{013}+F_{023}+F_{123}\), since summing over triples counts each two-color assignment twice and each three-color assignment once. For a palette write
\[
 x_c=q^c,\ D=\operatorname{diag}(x),\quad S=\sum x_c,\quad
 A=\mathbf1 x^{\mathsf T}-D,\quad B=S I-D.
\]
The scalar \(F_J\) evaluates the word between \(x^{\mathsf T}\) and \(\mathbf1\). Let \(\lambda_i\) be the distinct generic eigenvalues of A, \(p\) its monic characteristic polynomial, \(\Pi_i=\operatorname{adj}(\lambda_i I-A)/p'(\lambda_i)\) its spectral projectors. Expand each positive spacing as a sum of eigenvalue powers times projectors. For the conclusion of this section one can more generally use blocks \(B^{e_j}\), \(e_j\ge1\) with sum L, not necessarily the same list on the two sides.

**Claim.** When both words have every spacing at least \(K=10^{12}L\), equality of the data gives separate identities
\[
 \sum_{\xi\ {\rm using\ only}\ i,j}
         C_\xi\left(\frac{\lambda_j}{\lambda_i}\right)^{\sum_{k:\xi_k=j}d_k}
 =
 \sum_{\xi'\ {\rm using\ only}\ i,j}
         C'_{\xi'}\left(\frac{\lambda_j}{\lambda_i}\right)^{\sum_{k:\xi'_k=j}d'_k}       \tag{1}
\]
for each pair \(i\ne j\) in either named palette. Here \(C_\xi\) is the scalar word with the A powers replaced by their selected projectors. Only equality at \(t=1\) is required for the four-color conclusion.

First choose the two largest eigenvalues by modulus on the real segment \(q=-a,\ 1/5\le a\le1/4\). In both palettes they are nonreal conjugates, and every other eigenvalue has modulus \(<0.99\) times theirs. For 013 this bound holds even including the other triple palettes. The ratio \(U=\lambda_j/\lambda_i\) traces a subset of the unit circle of normalized length at least \(10^{-4}\). Here are elementary bounds to verify these facts.

* For 0123 the polynomial is
\[
 y^4+a(1-a+2a^2-a^3+a^4)y^2+
 2a^3(1-a+a^2-a^3)y-3a^6.
\]
It is strictly convex on the real line, negative at 0 and positive at \(\pm1/4\). Write the two real roots \(s<0<t\). The squared modulus of the pair is \(a(1-a+2a^2-a^3+a^4)+s^2+st+t^2\ge0.15\), and is less than 2. Thus \(-st\ge3(1/5)^6/2\); also the imaginary parts have absolute value \(>0.3\). At \(a=1/5,1/4\), bracket \((s,t)\) respectively in \((-0.086,-0.085)\times(0.012,0.013)\) and \((-0.131,-0.130)\times(0.024,0.025)\), by substitution.
* For 013 the polynomial is \(y^3+a(1+a^2-a^3)y-2a^4\), with one positive root \(t<2a^3\) and conjugate pair of squared modulus \(a(1+a^2-a^3)+t^2>a\). Bracket t at the same endpoints respectively in \((0.015,0.016)\) and \((0.029,0.030)\). In each palette the real part of U equals \(-1\) plus the squared sum of the real roots divided by twice the squared modulus of the conjugate pair. The two endpoint values differ by \(>0.0007\) from these brackets, sufficient for the normalized length.
* For 012, \(y^3+a(1-a+a^2)y+2a^3\) has a real root of magnitude \(<8a^2/3\); the conjugate squared modulus is at most \(a(0.84+1/9)<0.96a\). Palette 123 multiplies all these eigenvalues by q. For 023 substitute \(y=aw\) and divide by \(a^3\), obtaining \(w^3-(1-a-a^3)w+2a^2\); its roots lie in \((-1,-1/2),(0,1/3),(2/3,1)\), again by substitution.

All roots within each palette on the segment are separated by at least 0.01 by the same bounds, so the projectors have row-sum norm at most \(2^{40}\) using the adjugate formula. Divide the actual scalar identity by \(\lambda_i^M\) on the segment. Its terms outside (1) each either contain a complementary mode on a spacing of at least K or are from a uniformly smaller palette. Thus their total, in absolute value, is at most
\[
                    2^{60L}\,(0.99)^K .                                 \tag{2}
\]
Indeed each B has norm at most 3, there are at most L projectors, the starting row has norm at most 4, and at most \(8\cdot4^L\) terms occur.

Turn the approximate bound for the difference G of (1) into exact equality. Work over \(\mathbf Q(U)\) in the field generated by \(q,\lambda_i,\lambda_j\). The ratio is nonconstant by the arc calculation. Set
\[
 \mathcal D(U,q)=\prod_{\ell\ne k}(U\lambda_\ell-\lambda_k)
                   \in\mathbf Z[U,q]
\]
over the selected palette, W its leading coefficient in q. The degree in q is at most 36 by symmetry and growth of each root at infinity; it is nonzero as a polynomial and vanishes at the chosen pair. The field degree over \(\mathbf Q(U)\) is therefore at most \(36\cdot12=432\). The element \(Wq\) is integral over \(\mathbf Z[U]\) by scaling its polynomial to monic; also \(W^3\lambda_\ell\) is integral by the characteristic equation of \(W^3 A\). It follows that
\[
         Y=W^{24L} p'(\lambda_i)^L p'(\lambda_j)^L G
\]
is integral. Indeed each projector denominator can be cleared from this product and replaced by an adjugate; both derivative and adjugate have weighted degree at most 9 assigning q weight 1 and a root weight 3. All L copies of B cost at most \(3L\) and the initial row costs at most 3. The remaining powers of U have no effect on integrality. Thus the norm of Y is in \(\mathbf Z[U]\).

For clarity, every conjugate of Y is bounded on the unit circle by \(2^{1200L}\) away from the finitely many exceptional points of specialization. For \(|q|=|U|=1\) all roots have absolute value at most 3, so each coefficient of \(\mathcal D\) in q has absolute value \(<2^{32}\) there by the unit-circle coefficient bound. In particular \(|W|<2^{32}\), and at any root q for that U we have \(|Wq|\le2^{38}\), by separating the leading term when \(|q|\ge1\). Hence \(|W^3\lambda_\ell|\le2^{121}\) by the row-sum bound. The norm of \(W^9\operatorname{adj}(\lambda_\ell I-A)\) and \(|W^9p'(\lambda_\ell)|\) are each \(\le2^{391}\) by minors or the derivative product. Each B and the initial row with \(W^3\) attached cost at most \(2^{122}\). These bounds, the remaining powers of W and the at most \(2^{L+1}\) terms imply the stated estimate. On the chosen arc at least one conjugate has additionally the factor \((0.99)^K\) within this same \(2^{1200L}\) bound, using (2), \(|p'(\lambda_\ell)|\le6^3,\ |W|\le2^{32}\) there.

If the norm is a nonzero integer polynomial, its unit-circle mean log absolute value is nonnegative (factor linearly and use the mean \(\log \max(1,|\rho|)\) for a linear factor with root \(\rho\)). But using logarithms to base two, we have just bounded the mean from above by
\[
           432\cdot1200 L-10^{-4}K/100<0.
\]
This proves (1) on the chosen pair, and hence on every pair by the symmetric Galois group of the roots. To recall the latter briefly, for 013 the roots at zero start with \(\pm q^{1/2},-2q^3\); at infinity their growth exponents are \(2,2,0\). No monomial root is possible, and any rational root would be monomial by integrality and the constant coefficient. Transitivity gives the claim for unordered pairs (the other order follows from common M). For 0123 use the characteristic-zero argument from frobenius.md: the zero orders are \(1/2,1/2,2,3\), the infinity degrees 3 minus these. There is no monomial root and in a quadratic factorization the half-order pair stays together, so its product has order and degree one. Then at infinity those two degrees are 0 and 1, contradicting the order 2 of their sum at zero. There is a transposition by the half-orders. Its conjugates generate \(S_4\) unless a partition into two pairs is invariant. The sum z of the pair products would be a polynomial root of \((z+E_2)(z^2+12q^6)=4E_3^2\) with \(E_i\) the elementary symmetric polynomials in x. The cross-pair options have order \(5/2\), so this polynomial root would be unique and obey \(z(q)=q^6 z(1/q)\). But \(z=-E_2+4q^4+O(q^5)\) gives different coefficients in degrees 2 and 4.

## 2. Endpoint products through order two

For the rest of the proof every B block is a singleton. Let \(p=|J|-1\) (now a number, not the characteristic polynomial). Near \(q=e^z\) center the colors by subtracting their mean from each color label, scaling all homogeneous terms equally. Select in (1) the branch \(+\) with \(\lambda_+(0)=p\) and one branch i with \(\lambda_i(0)=-1\). Put
\[
 r_a=(1/(\lambda_a+x_c))_c,\quad \mu_a=(r_a^{\mathsf T}D r_a)^{-1},
 \qquad H_a=S+\lambda_a-\mu_a .
\]
The projector is \(\mu_a r_a r_a^{\mathsf T}D\). At a B endpoint the factor is \(x^{\mathsf T}B r_a=\lambda_a\); internally \(r_a^{\mathsf T}D B r_b=-1\) for \(a\ne b\) and \(\mu_a r_a^{\mathsf T}D B r_a=H_a\). These follow from
\(B=S I+A-\mathbf1 x^{\mathsf T}\), orthogonality and \(x^{\mathsf T}r_a=1\).

Define
\[
 X=\lambda_+/\lambda_i,\quad H=H_+/H_i,\quad
 V=-\frac{H_+}{X\mu_+},\quad U_0=\frac{\mu_i\mu_+}{H_i H_+}.
\]
For a nonempty set I of gaps given mode i, use \(d(I^c)=\sum_{j\notin I}d_j\), \(m(I)\) the number of runs of I and \(b(I)=[1\in I]+[r\in I]\). Then (1) gives equality of the sums
\[
         \sum_{\varnothing\ne I\subseteq [r]}
            X^{d(I^c)}H^{|I^c|} V^{b(I)} U_0^{m(I)-1}.                  \tag{3}
\]
Indeed the all-positive term cancels since r,M agree. Divide the others by the all-positive term. Each i run contributes \(U_0\) times \(X^{-d({\rm run})}H^{-|{\rm run}|}\), with an extra V for each endpoint it includes, directly by the factors above. Multiply by \(X^M H^r/U_0\).

The jet calculation follows. Let the centered colors be \(\gamma_c\). With \(\alpha\) a root of \(\sum 1/(\gamma_c-\alpha)=0\), write \(c_\alpha=1/\sum(\gamma_c-\alpha)^{-2}\). The distinct such roots index the negative modes, by implicit lifting. Expand
\[
 \lambda_i=-1-\alpha z-(\alpha^2/2-(p-1)c_\alpha/2)z^2+O(z^3),\quad
 \mu_i=c_\alpha z^2+O(z^3).
\]
Indeed the equation \(\sum x_c/(\lambda_i+x_c)=1\), with the pole cleared, has this expansion by equating the constant before clearing. The positive branch, S, and \(\mu_+\) have zero linear terms, by symmetry in the centered colors. For either palette the linear coefficients of
\(\log(X/(-p)),\log H,\log((p+1)V)\)
are \(\alpha(-1,1/p,1)\). In 013 either \(\alpha\) is nonzero, and in 0123 two are. Through order one in (3) only \(m(I)=1\) contributes.

In 0123 the pairs \((\alpha,c_\alpha)\) are
\((0,9/80),(\pm\sqrt5/2,1/10)\). Also the quadratic coefficients of \(S,\lambda_+,\mu_+\) are respectively \(5/2,15/16,35/16\) by the trace and \(\sum\mu_a=S\). Thus the **second** coefficients of the three logs above are respectively
\[
       5/16+c_\alpha,\quad -5/12+2\alpha^2/9,\quad -85/192-c_\alpha .
\]
Subtract \(8/9\) times the \(\alpha=0\) order-two equation from one with \(\alpha^2=5/4\), then divide by \(5/4\). This kills every two-run term of (3), since its leading coefficient is proportional to \(c_\alpha\); more runs cannot contribute. For a single run the resulting quadratic coefficients are precisely those obtained from the **effective** series below. The logarithmic second coefficients follow by the displayed linear combination, and the squares of first coefficients by dividing by \(\alpha^2\).

Explicitly, write s for a formal jet variable, taking order \(k=1\) when \(p=2\), \(k=2\) when \(p=3\), and work modulo \(s^{k+1}\). Use the effective series
\[
\begin{array}{c|ccc}
p & X&H&V\\ \hline
2&-2\exp(-s)&\exp(s/2)&\tfrac13\exp(s)\\
3&-3\exp(-s+s^2/36)&\exp(s/3+5s^2/27)&\tfrac14\exp(s-17s^2/432).
\end{array}                                                              \tag{4}
\]
Then equality holds in (3) with **only** the single runs and these replacements, including the stated constant, linear and quadratic orders.

For \(1\le j<r\), write \(D_j=d_1+\cdots+d_j,\ E_j=M-D_{r-j}\), the cumulative coordinates from the two ends, and
\[
             P=V+\sum_{1\le j<r}H^j X^{D_j},\qquad
             Q=V+\sum_{1\le j<r}H^j X^{E_j}.
\]
A single i run leaves a prefix of j positive-mode gaps and a suffix of l such gaps, \(j+l<r\). Hence the single-run sum is PQ omitting terms \(j+l\ge r\). Those have exponent at least M. Thus for each p, with primes denoting the rival and p-adic valuation normalized by \(\nu_p(p)=1\),
\[
              P Q-P'Q'\equiv0\pmod{p^{M-10}}.                           \tag{5}
\]
This notation concerns each coefficient in s. Indeed any summand with exponent u in X has valuation at least \(u-10\), since integer powers of the exponentials in (4) have uniformly bounded denominators through order two, independent even of unbounded u. More specifically, after extracting \((-p)^u\), the coefficients of \(V^b X^u H^j\) for \(b=0,1,2\) and arbitrary integer exponents u,j have a common denominator \(2^{10}3^6\) sufficing for both palettes.

## 3. The first conflict between two ends

Suppose the two lists are neither equal nor reversals. For the four polynomials in (5), call a cumulative coordinate an occupied position and its index j its ordinal; do not count the V term. The difference \(P-P'\) first differs in its occupancies at a finite coordinate b. Likewise \(Q-P'\) first differs at a. These are **unweighted** first differences. Any earlier occupied positions in each comparison have the same ordinals as well. Reverse the first word if needed so \(a\le b\). Set \(e=a+b\). Use
\[
            PQ-P'Q'=(P-P')(Q-P')+P'(P+Q-P'-Q').                         \tag{6}
\]

To see which occupancies disagree, take just constant terms, at \(X=-3\). The sum of the occupancies from the two ends is symmetric about \(M/2\). If it differs between the words, its first discrepancy has magnitude at most two, so the valuation of the sum difference is exactly that coordinate. The product on the right has valuation e, and \(P'\) is a unit. In fact the constant congruence (5) is valid modulo \(3^M\) exactly. Thus the first discrepancy of summed occupancies is e if \(e<M\) and there is none if \(e\ge M\). In the latter case both a and b are at most \(M/2\), since any occupancy difference in either comparison must also occur at the complementary coordinate by reflection and the equality of sums. If \(a=b=M/2\) then a discrepancy of this kind is impossible: both sides of each word have equal midpoint occupancies. Consequently
\[
                     e\le M/2 .
\]
We must have \(a<b\), since \(a=b\) would force both original occupancies there to be equal and opposite the rival's left occupancy, contrary to equality of summed occupancies there.

At a the original and rival left occupancies agree and are opposite the right occupancies, which agree. This is the first asymmetric occupied position. At b, the two words have opposite orientations of a singleton. Hence \(b-a\ge K\): one word uses the same side at both a and b. Also \(a\ge K\). All four occupancy lists have successive spacings at least K.

Here is a short isolation argument with explicit scales. Put \(J_0=100L\). There exists a radius
\[
        R\in\{5^j J_0:0\le j\le6\}
\]
such that there are no occupied positions at distances in \([R,4R]\) **after** a or b or **on either side** of e. Indeed \(10\cdot5^6J_0<K\). Near a in the forward direction there is at most one other coordinate: any such point must be on the opposite side in each word, and summed occupancies agree. The same holds near b. Near e there are at most four occupied occurrences, one per list. Thus at most six distances rule out radii, and the seven annuli are disjoint.

We first verify that **ordinals agree as multisets** at every position strictly before \(e-R\). Proceed in increasing order. Agreement at earlier positions gives equality of the unordered pair of cumulative counts there: at a singleton increment the known ordinal on its side; at a double increment both. Thus a first ordinal discrepancy t must be a singleton in each word with nonzero ordinal difference w, \(|w|\le L\). In the next \(J_0-1\) steps there can only be one further occupied coordinate, a singleton on the other side in both words; its ordinal difference is \(-w\). All these comparisons are before e because \(t<e-4R\).

Apply the first-order part of (5),(6) at \(p=3\). In \(P+Q-P'-Q'\) all earlier terms cancel. Its linear coefficient up to coordinate \(t+J_0-1\) is
\[
                (w/3)(-3)^t
\]
times either 1 or \(1-(-3)^j\) for some \(0<j<J_0\). This follows by differentiating the H power; all derivatives of X there cancel. The multiplier is a unit. Multiplication by \(P'\) contributes the unit \(1/4\) at the leading order, since every positive coordinate of \(P'\) is at least K and the constant-jet occupancy discrepancy starts only at e. All other terms have valuation at least \(t+J_0-10\), including the first product in (6) which starts at e. This contradicts \(0<|w|\le L\). This proves the ordinal agreement, and in particular cancellation at all jet orders at those earlier coordinates in the sum difference.

At a the counts on the two sides prior to its singleton agree because it is the first asymmetry. At b they agree because the same counts have been used in both words before b on each side separately, but at b the same ordinal is required on opposite sides. Let m,n be the singleton ordinals at a,b respectively, \(J=m+n\). If there is a second point in the radius-R forward window at a, at offset \(\alpha\), its ordinal is again m and its orientation is reversed from the singleton at a. Similarly use offset \(\beta\) and ordinal n at b. Write
\[
       D(X)=(1-X^\alpha)(1-X^\beta)
\]
with a missing point giving factor 1. Up to signs the two factors come from \(Q-P'\) and \(P-P'\), respectively, in (6).

In the radius-R window about e record every occupancy at \(e+t\) with its ordinal j and its sign \(\sigma=\pm1\) according to the word, choosing the global sign to put the product in (6) on the other side. Thus there are at most two plus and two minus occurrences. Then in **each of the two jet rings** we have the exact equality
\[
                V\sum \sigma H^j X^t=H^J D(X).                         \tag{7}
\]
To justify exactness, multiply (6) by \(X^{-e+R}\). By the vacant annuli and cancellation proved above, all discarded terms have effective exponent at least \(5R\), including those of \(P'-V\) times the sum discrepancy. Omitted terms of (5) have exponent at least \(M-e+R\ge5R\) as well. This gives (7) multiplied by \(X^R\) modulo \(p^{5R-10}\). Its explicit difference has at most eight signed terms with exponents \(0\ldots3R\) and H exponents at most \(2L\). After multiplying by \(2^{10}3^6\) all coefficients are integers of magnitude below \(10^{10}(R+1)^2 p^{3R}<p^{5R-10}\), directly by (4) and \(R\ge100L\ge200\). They must vanish. Dividing back by the unit series over the rationals proves (7).

## 4. No local trade survives the jets

The constant terms in (7) at \(x=-2,-3\) give a Laurent polynomial identity, not just two evaluations:
\[
                  \sum\sigma x^t=(1-x)D(x).                           \tag{8}
\]
Indeed the difference has integer coefficients of magnitude at most five: on the left at most two, on the right at most three. The lowest nonzero coefficient would be divisible by both two and three, impossible.

Both extra points cannot occur. In that case the absolute coefficient sum on the right is at least six (in expanding the three binomials the only possible cancellation is one exponent equal to the sum of the other two), whereas on the left it is at most four. Meanwhile at each \(x=-p\) the first-order equation reduces to
\[
                    \sum \sigma j x^t=[(1-x)J+x]D(x).                 \tag{9}
\]
For example differentiate (7), using \(X'(0)=-x,\ H'(0)=1/p,\ V'(0)=1/(1-x)\), and differentiate (8) as a polynomial to eliminate the resulting coordinate sums.

**Neither extra point occurs.** The plus word has an occurrence at 0 and the minus word at 1, of ordinals \(\mu,\sigma_1\) respectively. There can also be a common occurrence at an integer t, possibly 0 or 1. If it is present the difference of its ordinals is \(\sigma_1-\mu\), since both candidates then spend both lists once in this window and entered with the same unordered pair of cumulative counts. Put \(d=\mu-\sigma_1\), \(y=J-\sigma_1\). Then (9) gives
\[
      (1-x)y+x=d(1-x^t)
\]
where the \(x^t\) term is omitted if there is no common occurrence. If present, elimination of y gives
\[
                d(1-4(-2)^t+3(-3)^t)=1 .
\]
This cannot hold for integers: at \(t=0,1\) the bracket is zero; at \(t\ge2\) its magnitude exceeds one. At negative odd t it exceeds one; at even \(t\le-4\) it lies strictly between \(1/2\) and 1. At \(t=-2\) one gets \(d=3\) and then \(3y-2=9/4\), impossible. With no common occurrence we get \(y=d=1\), so \(\mu=J,\ \sigma_1=J-1\).

**One extra point occurs**, say at offset \(\alpha\ge1\). Then the plus occurrences are at \(0,\alpha+1\), with ordinals \(\mu,\nu\); the minus occurrences are at \(1,\alpha\), with ordinals \(\sigma_1,\tau\). The two unordered ordinal pairs agree as before. If \(\mu=\tau,\nu=\sigma_1\), (9) gives \(\mu-x\nu=(1-x)J+x\), forcing \(\mu=J,\ \nu=J-1\). Otherwise (9) takes the form
\[
 J-\mu=(J-\nu)x^\alpha-x(1+x+\dots+x^{\alpha-1}).
\]
At \(\alpha=1\) the two assignments of the minus ordinals are equivalent. For \(\alpha\ge2\), subtraction at the two bases gives
\[
 J-\nu=\frac{9\cdot3^\alpha-8\cdot2^\alpha-(-1)^\alpha}
                  {12(3^\alpha-2^\alpha)},
\]
strictly between zero and one, a contradiction.

Thus (7) must be
\[
       H^{J-1}D(X)\{ V(H-X)-H\}=0 .
\]
The first two factors are invertible. But in the \(p=3\) ring, (4) gives \(V(H-X)-H=s^2/108\ne0\). This contradiction proves the theorem.

## Checks

The companion jensen.py uses Python 3 and no external dependencies. It checks the endpoint arc bounds and numerical inequalities, then reconstructs all spectral factors in truncated series modulo 1009. Direct multiplication of the projected factors gives 224 one-run, 224 two-run and 32 three-run checks in **each** palette. It also stress-tests local trades at small ordinals (1,638 surviving through the linear conditions, all of the single prescribed form), and verifies the effective curvature over the rationals. These are checks; the argument above is not a search through caterpillars.
