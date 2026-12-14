# Two large classes of subcubic caterpillars, without an order bound

For Bingham et al., arXiv:2610.31785v1, Conjecture 6.1. Use the canonical nonleaf spine, with locations numbered \(0,\ldots,M\). We consider the remaining subcubic case from dec14-caterpillar-binary.md: each site carries either zero or one pendant leaf, and both ends carry one. Let \(L\ge2\) be the number of pendant-bearing sites, and let \(d_1,\ldots,d_{L-1}\ge1\) be their consecutive distances, summing to \(M\).

**Theorem A.** For any specified pair of integers \(2\le a<b\), all such trees with every \(d_i\in\{a,b\}\) are distinguished within that class by the four-color polynomial at **\(t=1\)** alone, up to reversal. There is no bound on \(a,b,L\).

**Theorem B.** For any specified interval of integers \([a,b]\) satisfying \(a\ge 2(b-a)+2\), all such trees with every \(d_i\in[a,b]\) are distinguished within that class by the four-color polynomial with the color-usage variable \(t\) retained. This allows arbitrarily many distinct gap sizes and arbitrarily long spines.

In both cases \(M,L\) are known by the content rule (dec14-caterpillar-five.md §1). The case \(L=2\) is immediate. The results do not assume that a rival outside the specified class has been excluded.

## 1. Recovering the paired gap sums in Theorem A

In fact for gaps in \(\{a,b\}\) with \(1\le a<b\), the four-color polynomial \(F\) at \(t=1\) gives every indexed sum \(d_i+d_{L-i}\), including when \(a=1\). We prove this directly, including the case where two different 3-adic contributions arrive at the same precision.

Work at \(q=1+3z\) over \(\mathbf Z_{(3)}[[z]]\), and set
\[
 u_i=q^{i/2}\quad (0\le i\le3),\quad
 D=\operatorname{diag}(q^i),\quad S=\sum q^i,\quad
 R=D-uu^{\mathsf T},\qquad V=(S I-D)/3 .
\]
Square roots with constant term 1 exist by coefficient recursion dividing by 2. Conjugating the transfer by \(\operatorname{diag}(u)\), the normalized polynomial becomes
\[
 f_d=(-1)^M 3^{-L} F(1+3z)
 =u^{\mathsf T}V R^{d_1}V R^{d_2}\cdots R^{d_{L-1}}V u .
\]
Let \(P\) project to the simple eigenvalue of \(R\) which at \(z=0\) equals \(-3\), and \(N=I-P\). These matrices are defined over the ring: the eigenvalue lifts by the unit derivative of the characteristic polynomial there, and its projector is the adjugate divided by that derivative. Modulo 3, \(R=N=I-\mathbf1\mathbf1^{\mathsf T}\) and \(P=\mathbf1\mathbf1^{\mathsf T}\). In fact \(R P\equiv -3P\bmod9\): writing \(Z=z\operatorname{diag}(0,1,2,3)\), \(D\equiv I+3Z,\ u\equiv\mathbf1+\tfrac32 Z\mathbf1\bmod9\); the first-order change of the eigenvalue is zero modulo 9 since \(\mathbf1^{\mathsf T}Z\mathbf1=6z\). Equivalently project the first-order eigenvalue equation on \(\mathbf1\).

On the N space define
\[
 C=(R-I)/3,\quad W=(SI-R)/3,\qquad v=Nu/3 .
\]
All are integral, with \(C\equiv NZN,\ W\equiv I-C,\ v\equiv NZ\mathbf1\bmod3\) there: use \(R=D-uu^{\mathsf T}\), \(S\equiv4\bmod9\), and \(Vu=-Ru/3\). Crucially \(W,R\) commute, while
\[
 N V N=W-3vv^{\mathsf T},\qquad N V u=-R v .
\]

Define polynomials over \(\mathbf F_3\)
\[
 H_j=v^{\mathsf T}W^jv\bmod3=2z^2 B_j,\qquad
 B_j=\tfrac12((1+t)^j+(1-t)^j),\quad t^2=-z^2 .
\]
Here the auxiliary \(t\) is unrelated to color usage. For the identity compute \(v^{\mathsf T}v=2z^2,\ v^{\mathsf T}Cv=0,\ C^2v=-z^2v\bmod3\).
Put \(h_1=1,\ h_i=H_{i-2}\ (i\ge2)\). These are the reductions of the normalized scalar on any chain of \(i\) marks separated by positive gaps, since positive powers of R reduce to N.

Set \(c=b-a,\ r=\nu_3(c),\ e=\min(a,r+2)\), and \(s_i=[d_i=a]\). In comparing two words write \(\Delta\) for the difference of a statistic. We have \(\sum\Delta s_i=0\). Then \(f_d\) agrees modulo \(3^e\), and over \(\mathbf F_3\)
\[
 \frac{\Delta f_d}{3^e}=
 [e=a](-1)^a\sum_{i=1}^{L-1}\Delta s_i\, h_i h_{L-i}
 +[e=r+2]\frac{c}{3^r}\sum_{i=1}^{L-1}\Delta s_i\,H_{i-1}H_{L-1-i}.
 \tag{1}
\]
Indeed expand every \(R^{d_i}\) using P or N. A P visit costs at least \(3^a\); only a single visit at a short gap contributes at the required order, giving the first sum. For the all-N term, expand each internal V into W or the rank-one correction \(-3vv^{\mathsf T}\). The zero-correction term depends only on \(L,M\). In every run a change of the exponent by \(m\) divisible by \(3^r\) changes \(R^x\) by \(3m C\bmod3^{r+2}\) on N, since \(R=I+3C\) (repeated cubing proves the congruence). Thus at least two corrections contribute no difference at the required order.

For one correction, write \(l=L-2\) and \(x_j=1+\sum_{i=1}^j d_i\). The term for the \(j\)th internal mark is
\[
 -3(v^{\mathsf T}W^{j-1}R^{x_j}v)
    (v^{\mathsf T}W^{l-j}R^{M+2-x_j}v).
\]
On subtracting and dividing by \(3^{r+2}\), this gives
\[
 -\frac{\Delta x_j}{3^r}
 (H_{j-1}H_{l-j+1}-H_jH_{l-j}).
\]
Since \(\Delta x_j=-c\sum_{i\le j}\Delta s_i\), the sum over \(j=1,\ldots,l\) telescopes to the second expression in (1).

For each \(n\), the \(H_i H_{n-i}\), \(0\le i\le n/2\), are linearly independent. Divide by a common nonzero factor and put \(y=(1-t)/(1+t)\); these become \((1+y^i)(1+y^{n-i})\). Each \(i>0\) has a unique inner monomial \(y^i\) with coefficient 1 or 2, and \(i=0\) gives a nonzero polynomial. The products \(h_i h_{L-i},\,1\le i\le L/2\) are likewise independent: the first has order two at zero when \(L\ge3\), all others at least four, then use the previous argument.

In the tied case \(e=a=r+2\), the order-two coefficient first determines \(\Delta s_1+\Delta s_{L-1}=0\) modulo 3. For \(2\le i\le L-2\),
\[
 H_{i-1}H_{L-1-i}-(1-t^2)H_{i-2}H_{L-2-i}
\]
is independent of \(i\), by expanding the two binomial powers. Thus (1) reduces to the inner part of its first sum multiplied, in place of \((-1)^a\), by \((-1)^a+(c/3^r)(1-t^2)\ne0\). Independence again applies. In all cases equality determines the sums \(s_i+s_{L-i}\) modulo 3 and therefore exactly. The paired gap sums follow.

## 2. High distance digits

Let \(X=\sum_{i=1}^{L-2} t^{x_i}\), \(Y=\sum_{i=1}^{L-2}t^{y_i}\), with \(x_i\) the successive distances of interior marks from the left end and \(y_i\) from the right end. (Here and below \(x_i=\sum_{j\le i}d_j\), without the 1 used for the internal exponent in §1.) Thus \(y_i=M-x_{L-1-i}\). Define \(S=X+Y,\ Z=X-Y,\ U=1+t+\cdots+t^M\) anew. Compare two words using primes and put
\[
 C=(U+X)(U+Y)-(U+X')(U+Y')
   =(S-S')\big(U+(S+S')/4\big)-(Z-Z')(Z+Z')/4 .
 \tag{2}
\]
If the two trees have equal \(F\), then \(C(-3)\equiv0\bmod 3^M\); with the full invariant, also \(C(-2)\equiv0\bmod 2^M\). This follows from the two pair-distance evaluations in dec14-caterpillar-binary.md §1. Indeed for \(0\le j<M\) the coefficient of \(t^j\) is the difference of the counts of vertex pairs at distance \(M+2-j\), since the degree-minus-one word is \(U+X\), with reversal \(U+Y\). Multiply the evaluated difference of distance polynomials by \((-r)^{M+2}\), \(r=3,2\) respectively. Thus the first nonzero coefficient, if at degree below \(M\), must be divisible by 3 (or by 6 with the full data). The same holds on multiplying C by \(1-t\).

## 3. Binary gaps: orientation from the paired sums

Assume the hypotheses of Theorem A. By §1, at every index \(i\) both candidate words have the same unordered pair of increments of \((x_i,y_i)\) since \(x_i+y_i\) is known and the increments are in \(\{a,b\}\). Start at \((x_0,y_0)=(0,0)\). If an asymmetric index exists, orient both candidates the same way at the first such index \(j\). Its two positions have difference \(c=b-a\); let \(h\) denote their minimum. Otherwise the words are identical.

Let \(k>j\) be the first index where the ordered pairs differ, if any. By complementation \(k\le(L-1)/2\). Let \(p\) be the least of their four positions there. Also let \(i\ge k\) be the first index where the **unordered** position pairs differ, if any. At such an index the previous position pair can be aligned, and the increments must be exchanged, from previous distinct positions separated by \(D'\), a positive multiple of \(c\). Thus, if \(e\) is the minimum new position there,
\[
 S-S'=\pm t^e(1-t^c)(1-t^{D'})+O(t^{e+a}).
\]
All later positions are at least \(e+a\). If \(i=k\), then \(e=p\), and the second term in (2) starts strictly later than \(p\). This would give a first coefficient \(\pm1\) below \(M\), impossible.

Thus at \(k\) a genuine swap preserves the unordered pair; this requires equal previous positions. Hence the two positions at \(k\) differ by \(c\), and
\[
 Z-Z'=\pm2t^p(1-t^c)+O(t^{p+a}),\qquad
 Z+Z'=\pm2t^h(1-t^c)+O(t^{h+a}).
\]
Here \(h\le p-a,\ 2p+c\le M\), the latter by \(k\le(L-1)/2\). Thus \(p+h+1<M\). In (2), unless \(i\) exists, \(e=p+h\), and the leading terms cancel, the first nonzero digit is \(\pm1\) or \(\pm2\), impossible. In that remaining case compare \((1-t)C\) at degree \(e+1\). Up to common sign the two competing terms, after dividing by \(t^e\), are
\[
 (1-t^c)(1-t^{D'}),\qquad (1-t)(1-t^c)^2
 \quad\bmod t^2,
\]
because all interior marks are at least \(a\ge2\) from the ends. The linear coefficients differ by \(1+[c=1]-[D'=1]\), either 1 or 2. This is again impossible modulo 3. Thus the orientation is fixed, proving Theorem A.

## 4. Arbitrary narrow intervals: no paired sums needed

Now \(a\ge 2r+2,\ r=b-a\), and use the stronger modulus 6. If either \(Z-Z'\) or \(Z+Z'\) vanishes identically, (2) forces \(S=S'\) since any first discrepancy has size 1 or 2 below \(M\); the words then agree up to reversal.

Otherwise let \(h\le p\) be the orders of \(Z+Z'\) and \(Z-Z'\), orienting the second word if needed. Both are strictly below \(M/2\) by anti-reciprocity. Again (2) forces \(S=S'\) through degree \(h+p-1\). At a coordinate with the same S value in both words, \(Z,Z'\) are either both zero or both in \(\{-1,1\}\). Thus \(h<p\); up to signs the first terms of the two sums are \(2t^h,2t^p\).

Through degree \(p-1\) the two candidates have identical ordered positions. At \(h\), the first asymmetric mark in either word, the other side's next mark must occur at \(h+d\) with \(1\le d\le r\), since the preceding positions were equal and each gap lies in \([a,a+r]\). No orientation discrepancy is possible before \(h+a\), since the side marked at \(h\) cannot have another mark earlier and the two S values agree in this range (recall \(p>h\ge a\)). Thus \(p\ge h+a\), and
\[
 Z+Z'=\pm2t^h(1-t^d)+O(t^{h+a}).
\]
At \(p\) the candidates mark opposite sides. The unmarked side in each candidate must mark by \(p+r\), comparing that same side with its other candidate, since its preceding positions agree. Both new positions must coincide, by equality of S in this range, and the already marked sides cannot have further marks before \(p+a\). Consequently
\[
 Z-Z'=\pm2t^p(1-t^g)+O(t^{p+a}),\qquad 1\le g\le r.
\]
All marks used here are interior since \(p\ge2a,\ 2p<M\).

Put \(e=h+p\); we have \(e+a-1<M\). Comparing \((1-t)C\) at degrees \(e,\ldots,e+a-1\) gives
\[
 t^{-e}(S-S')\equiv\pm(1-t)(1-t^d)(1-t^g)\pmod{t^a}.
\]
Indeed the discrepancy at any of these coefficients has magnitude at most \(2+3=5\), and a first nonzero discrepancy below M would have to be divisible by 6. All terms of the right-hand polynomial lie in this window since \(1+d+g\le2r+1<a\). Its positive coefficients have total mass at least three, and likewise the negative ones: there are four of each before cancellations, and the only possible cancellation is one largest singleton exponent equal to the sum of the other two. But in any window of \(a\) consecutive exponents each of \(X,Y,X',Y'\) contains at most one mark. The left-hand positive and negative masses are therefore at most two each. This contradiction proves Theorem B.

### Replay

dec14-caterpillar-spaced.py is a direct integer sanity check, not a component of the proofs. With assertions enabled it prints **2704 393192 306373**: exact normalized spectral differences including tied valuations, binary orientation instances with the paired sums, and narrow-interval comparisons including different numbers of marks. The binary replay uses both distance residues as a diagnostic, though the proof of Theorem A uses only the three-adic one.
