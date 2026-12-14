# An unbounded-spine result against every rival: one large endpoint

For Bingham et al., arXiv:2610.31785v1, Conjecture 6.1. The argument uses the 3-adic message lemma from dec14-caterpillar-root.md and two variance measurements from dec14-caterpillar-binary.md. No finite computation is needed.

**Theorem.** Let \(T\) be a caterpillar on \(n\ge3\) vertices. Suppose an endpoint of its canonical nonleaf spine has \(M\) pendant neighbors and
\[
 M\ \ge\ 5h+12,\qquad h=n-2-M .
\]
If *any* other caterpillar has equal \(\operatorname{ps}_4(Z_T)\), it is isomorphic to \(T\). In particular the other caterpillar is not assumed to have a large endpoint, and neither the spine length nor the degree is bounded.

Write \(b_i=\deg(v_i)-1\) at canonical spine sites, so \(N=\sum b_i=n-2\). The order and spine length are known by the first section of dec14-caterpillar-five.md. For a one-site spine there is nothing to prove. Thus \(M\) is one of the \(b_i\), \(h=\sum_{\rm other} b_i\ge1\).

## A. Two variances locate a comparably heavy vertex

Let \(D(y)=\sum_{\{u,v\},u\ne v} y^{\mathrm{dist}(u,v)}\). The data give \(D(-1/3)\) and \(D(-1/2)\). For \(y\ne0\), the weighted path energy
\[
 E_y=\sum_{i,j} b_i b_j y^{|i-j|}
     =\frac{2}{y^2}(D(y)-(n-1)y)-N
\]
follows by counting the two internal ends of each distance \(\ge3\) path, and \(\sum\binom{b_i+1}{2}\) distance-two paths.

Use the known energy \(E=(27 E_{-1/3}-16 E_{-1/2})/11\). Its diagonal kernel is one and the off-diagonal kernel has absolute value at most \(1/11\): at distances 1,2,3 its numerator is respectively \(-1,-1,1\), and for \(r\ge4\) both \(27/3^r\) and \(16/2^r\) are in \([0,1]\). Hence
\[
 (12M^2-N^2)/11 \le E \le (10\sum b_i^2+N^2)/11 ,
\]
where the left bound uses the original word and the right can use the rival.

Set \(t=3N/4+3\), so \(N/2<t<N\) because \(N\ge6h+12\). If no rival weight exceeds \(t\), convexity gives \(\sum b_i^2\le t^2+(N-t)^2\) (transfer mass to a largest coordinate until it reaches \(t\)). This contradicts
\[
 5t(N-t)-3h(2M+h)>0.
\]
Indeed at \(M=5h+12\) the difference is \(3h^2/4+18h\) and is increasing thereafter. Thus a rival vertex has weight greater than \(t\); its number of pendant leaves is at least its weight minus one. Our own endpoint satisfies \(M>t\) too.

Let \(s\) be the smaller of the two pendant counts at the selected vertices. Then \(s>3N/4+2=3n/4+1/2\), i.e.
\[
 s>3r+2,\qquad r=n-s .
\]

## B. A Wronskian separates the four root colors

Delete \(s\) leaves at each selected vertex, retaining it as a root. The two remaining rooted trees each have \(r\ge2\) vertices. Let \(P_i(q)\) be the difference of their ordinary four-color proper polynomials with root color **fixed** to \(i\in\{0,1,2,3\}\), including the root's weight. Restoring the leaves in the equality at color-use marker 1 gives
\[
 \sum_{i=0}^3 f_i(q)=0,\qquad f_i=P_i W_i^s ,
\]
where
\[
 (W_0,W_1,W_2,W_3)=(qA,B,C,A),\quad
 A=1+q+q^2,\quad B=1+q^2+q^3,\quad C=1+q+q^3.
\]
The four factors \(q,A,B,C\) are pairwise coprime: \(B,C\) are distinct irreducible cubics by the rational-root test. For any nonzero \(P_i\),
\[
 \operatorname{ord}_0P_i\ge i,\qquad \deg P_i\le3r-3+i .
\]
Furthermore \(\operatorname{ord}_0P_0\ge1\) and \(\deg P_3\le3r-1\), since the root has a neighbor.

If any \(f_i\) is nonzero, take an inclusion-minimal complex-linearly dependent subset of the nonzero terms, of size \(k\in\{2,3,4\}\). The Wronskians of any \(k-1\) terms in that subset (rows the derivatives \(0,\ldots,k-2\)) are nonzero and all constant multiples of one another. The latter is column multilinearity with the minimal relation, and nonvanishing follows by taking a basis of polynomials with distinct degrees, giving a nonzero Vandermonde leading coefficient. Thus any lower divisibility bound from any choice of omitted column applies to the same Wronskian.

* For \(k=2\), if the two terms involve both \(qA,A\), the order at zero forces \(s\le3r\). Otherwise the two \(W_i\) are coprime, so a whole \(s\)th power divides the opposite \(P_i\), again impossible.
* For \(k=3\), let \(G\le9\) be the sum of the degrees of the selected \(W_i\)'s. In the Wronskian all their \((s-1)\)st powers divide simultaneously: at a shared factor \(A\), choose the two columns both involving it. Thus its degree is at least \(G(s-1)\), but omitting a degree-three \(W_i\) bounds it by \((G-3)s+6r-1\). This forces \(3s\le6r+G-1\le6r+8\), impossible.
* For \(k=4\), the factors \(A^{2(s-2)} B^{s-2} C^{s-2}\) divide the Wronskian, as before using both \(A\)-columns when needed. The order at zero from columns \(0,2,3\) is at least \((s+1)+2+3-(0+1+2)=s+3\). Hence the degree is at least \(10(s-2)+s+3=11s-17\). On the other hand columns \(0,1,3\) give upper bound \(8s+(3r-3)+(3r-2)+(3r-1)-3=8s+9r-9\). Thus \(3s\le9r+8\), also impossible.

Consequently all four residual root polynomials coincide individually.

## C. The residual vector identifies the number of nontrivial branches

Each chosen vertex has either one nontrivial spine branch (endpoint), or two (interior), in addition to its remaining single leaves. Distinguish these cases from the vector just obtained. At \(q=1+3z\), omit the root's own weight, and factor out one 3 per ordinary pendant leaf in the residual spine description (including any remaining single leaves of the chosen vertex). The branch factors are the exclusion vectors \(G\) of §2 of dec14-caterpillar-root.md. Reduced modulo three, each branch satisfies
\[
 \left.\frac{G_1}{G_2}\right|_{z=0}=-1
\]
after cancellation of the common vanishing power of \(z\). Indeed the terminal pair \(((1+z)^a-1,(1-z)^a-1)\) for \(a>0\) has lowest terms of opposite sign, and each preceding site has transfer matrix congruent to \(-I\bmod z\). The single-leaf factors contribute ratio one at zero. These normalized vector products are nonzero modulo three, so projective reduction is legitimate even without knowing their normalization powers. Thus the reduced first-to-second color ratio at zero is \(-1\) for one branch and \(+1\) for two. The rival is therefore an endpoint too.

Both residual rooted descriptions now have one oriented spine starting at the chosen vertex, possibly with zero leaves there, and a positive final leaf count. By unrestricted projective rooted injectivity, §2 of dec14-caterpillar-root.md, their ordered fragment words are identical. Restoring the \(s\) deleted leaves at the common root proves the theorem.
