# Arbitrarily long near-uniform spines, and a four-color inverse problem on weighted paths

Partial result for Bingham et al., arXiv:2610.31785v1, Conjecture 6.1. Only the ordinary four-color polynomial \(F(q)=P_T(q,1)\) is needed for this result. A general scalar-to-vector bridge for arbitrary caterpillars is **not** proved.

## Statement

Index the nonleaf path by \(0,\ldots,M=m-1\), \(m\ge2\), and put \(b_i=\deg(v_i)-1\). Thus \(\ell_i=b_i-1+[i=0]+[i=M]\) pendant leaves meet site \(i\) and \(\sum_i b_i=n-2\). Write \(b_i=K+\delta_i\), where \(K\) is a positive integer. Set
\[
 H=m+\sum_i|\delta_i|,\qquad B=4000mH,\qquad N=\binom{m+3}{3}.
\]
**Theorem.** If \(K\ge32N(B+N)\), a caterpillar with the same \(F\) must be isomorphic. There is no assumption of a common baseline, degree range, or bounded size on the rival. In particular every fixed positive-length profile of arbitrary integer deviations is rigid upon adding a sufficiently large constant to every site, with an explicit polynomial threshold. An independent exact inverse lemma below applies to *arbitrary* profiles once a joint color-count refinement is available.

The content rule in §1 of dec14-caterpillar-five.md gives common \(n,m\) for any two caterpillars with equal \(F\), and will be used here. For completeness, \(F(1)=4\cdot3^{n-1}\); at \(q=1+3z\), divide each pendant factor by 3 and reduce modulo 3. The site weights become \(1,1+A_i,1+D_i,1\), \(A_i=(1-z)^{\ell_i}-1,\ D_i=(1+z)^{\ell_i}-1\). The prefix vector of contributions avoiding a specified final color has first and last coordinates equal and sum zero; in its middle two coordinates the updates are \(\left(\begin{smallmatrix}-1&D_i\\A_i&-1\end{smallmatrix}\right)\) after the initial \((D_0,A_0)^\top\). The final row is \((A_M,D_M)\). Their lowest contraction, at order \(3^{v_3(\ell_0)}+3^{v_3(\ell_M)}\), is nonzero since the endpoint lowest coefficients are opposite units and the intervening matrices are \(-I\) at zero. A one-site rival has nonzero constant after its division. Thus the coefficient content exponent is the leaf count.

## 1. Recovering a coarse lattice skeleton from an almost-trivial phase

The following estimates are deliberately loose. Take \(\theta=6\pi/K<19/K\), \(C_c=c-3/2\), \(0\le c\le3\). Normalize \(F(e^{i\theta})\) by \(e^{3in\theta/2}4\cdot 3^{n-1}\). Uniformly properly color the path by random colors \(X_i\). The normalized value is
\[
 Z=\mathbb E\,U\,\prod_i t_{X_i}^{\ell_i},\qquad
 U=\exp\!\left(-\frac{2\pi i}{K}\sum_i(b_i-4+[i=0]+[i=M])C_{X_i}\right),\quad
 t_c=\tfrac13\sum_{d\ne c}e^{i\theta(C_d+C_c/3)} .
\]
This follows by summing the leaf colors independently given the path. Put \(\sigma_c^2=\frac13\sum_{d\ne c}(C_d+C_c/3)^2\). The summands in parentheses have mean zero and absolute value at most 2. Consequently \(|t_c|\le1,\ |t_c-1|\le2\theta^2,\ |t_c-1+\sigma_c^2\theta^2/2|\le2\theta^3\). Writing \(L=n-m\le2mK\), telescoping the product (bounding every partial product's distance from 1 by its length times \(2\theta^2\)) gives
\[
 \left|\prod_i t_{X_i}^{\ell_i}-(1-V)\right|
 \le 2L\theta^3+2L^2\theta^4 <1.1\cdot10^6 m^2/K^2,\qquad
 V=\tfrac12\theta^2\sum_i\ell_i\sigma_{X_i}^2 .
\]
Here \(0\le V\le 2L\theta^2<1/2\). Crucially \(\mathbb EV\) depends only on \(L\), since each \(X_i\) is uniform.

Put \(s=(-1)^m\). For the given word the \(K\) at each site contributes exactly \(-1\) in \(U\), and the remaining phase has absolute angle at most \(12\pi H/K\). Therefore \(1-\Re(sU)\le722 H^2/K^2\). For a rival use primes. Comparing the common \(1-\Re(sZ)\), subtracting the common \(\mathbb E V\), and using \(1-V'\ge1/2\), gives
\[
                 \mathbb E(1-\Re(sU'))\le4.5\cdot10^6 H^2/K^2.
\]
At any site \(i\), the event of color 0 with adjacent path colors in \(\{2,3\}\) has probability \(\frac14(2/3)^{\deg_{\rm path}(i)}\ge1/9\). Pair it bijectively with changing only this color to 1. For two phases \(v,w\) the sum of their real-part deficits is at least \(|v-w|^2/4\). With \(d=\operatorname{dist}(b'_i-4+[i=0]+[i=M],K\mathbb Z)\), the chord length is \(2\sin(\pi d/K)\ge4d/K\). Thus the last expectation is at least \(4d^2/(9K^2)\). In particular
\[
 b'_i=Kk_i+\delta'_i,\qquad k_i\in\mathbb Z_{\ge0},\quad |\delta'_i|\le4000H,\quad\sum_i|\delta'_i|\le B.
\]
Since \(2B<K\) and the sums of the two words agree, \(\sum k_i=m\).

## 2. The skeleton consists of ones

Let \(t=-1/3,\ E(v)=\sum_{i,j}v_i v_j t^{|i-j|}\). The variance of the sum of colors over the whole tree under uniform proper four-colorings gives \(E(b)\). Indeed the transition along each edge multiplies a centered color function by \(t\), so the variance fixes the distance generating function at \(t\). There are \(n-1\) pairs at distance one, \(\sum (b_i^2+b_i)/2\) at distance two, and \(\sum_i b_i b_{i+d}\) at distance \(d+2\) for \(d\ge1\), counting by the first and last interior vertices.

For integer \(k\) of sum \(m\), if \(k\ne\mathbf1\) then \(E(k)-E(\mathbf1)\ge1/4\). To see this write \(d=k-\mathbf1\), \(u_i=t^i+t^{M-i}\). The row sums of the kernel are \(1/2+u_i/4\); the energy difference is \(E(d)+u^\top d/2\). By the Fourier series of \((1-t^2)/(1-2t\cos x+t^2)\), whose minimum is \(1/2\), \(E(d)\ge\|d\|^2/2\). Also
\(\|u\|^2=2\sum_{i=0}^{M}9^{-i}+2(M+1)t^M<49/16\).
This gives the claim for \(\|d\|\ge2\). Otherwise \(\|d\|^2=2\) since the squared norm is even; the two nonzero entries are \(1,-1\). Then \(E(d)\ge16/9\) and \(|u^\top d|/2\le4/3\).

But for either skeleton \(v=k\) or \(\mathbf1\), with the corresponding errors \(\varepsilon\), we have
\(\left|E(Kv+\varepsilon)-K^2 E(v)\right|\le 2KmB+B^2\).
Since \(K\ge 100mB\) (use \(N\ge5m\)), equality of the original energies forces \(k=\mathbf1\).

## 3. Separating ordinary path color counts

Set \(x_c=q^c,\ W_c=\sum_{d\ne c}x_d\). For each vector \(r\) of four path color counts of sum \(m\) group \(F\) by \(r\), factoring out the same monomial \(M_r^K=(\prod W_c^{r_c})^K\). The remaining coefficient sums are
\[
      \sum_{\substack{X\ \mathrm{proper}\\\#X=r}}\prod_i x_{X_i}W_{X_i}^{\,a_i-1},\qquad a_i=\delta_i+[i=0]+[i=M].
\]
Use \(a'\) for the rival. Multiply the difference by \((\prod_c W_c)^{B+m}\) to clear denominators. Each remaining coefficient \(p_r(q)\) has degree at most \(3m+12(B+m)+3(B+m)\le16B\); here \(\sum|a_i-1|\le B+m\). The \(M_r\) are multiplicatively distinct even up to constants: \((W_0,W_1,W_2,W_3)=(qA,U,V,A)\) with \(A=1+q+q^2,\ U=1+q^2+q^3,\ V=1+q+q^3\); the factors \(q,A,U,V\) are pairwise coprime.

Suppose some \(p_r\ne0\). Choose a minimal complex-linear dependence among the nonzero \(p_r M_r^K\), of size \(s\) between 2 and \(N\). Form the Wronskian matrix with rows of orders \(0,\ldots,s-2\) for the derivation \(qAUV\cdot d/dq\). Any \(s-1\) columns give a nonzero determinant: triangular row changes reduce this to the ordinary Wronskian, nonzero for independent polynomials by changing basis to distinct degrees and taking leading terms. Factor \(M_r^K\) from each column. The remaining entries have degrees at most \(16B+8(s-2)\) since the derivation clears all logarithmic denominators. Thus each remaining maximal minor has degree at most \(N(16B+8N)<K\). But the dependence gives a null vector with entries nonzero constants times \(M_r^K\) in this factored matrix. A ratio of two such entries is a ratio of minors; at a root distinguishing the two underlying monomials its order or pole order is at least \(K\), a contradiction.

We have therefore recovered each grouped coefficient. Multiply those coefficients by \(\prod_c(h_c W_c/x_c)^{r_c}\) and sum over \(r\). The known expression is
\[
                \mathcal H_a(h;q)=\sum_{X\ \mathrm{proper}}\prod_i h_{X_i}W_{X_i}^{\,a_i}
\]
for four independent variables \(h_c\), with the sum running over proper path colorings.

## 4. A four-pole uniqueness identity

Let \(h_c>0\) be distinct, \(u_c=\sqrt{h_c}\), \(L=uu^\top-\mathrm{diag}(h_c)\). The four eigenvalues are distinct and nonzero, and none equals \(-h_c\): the characteristic polynomial is
\[
 D(z)=\prod_c(z+h_c),\qquad Q(z)=\det(zI-L)=zD'(z)-3D(z)
 =z^4-e_2 z^2-2e_3 z-3e_4,
\]
where \(e_i=e_i(h)\). Indeed \(Q/D=1-\sum h_c/(z+h_c)\), strictly increasing away from the four poles. The spectral weight of \(u\) at a root \(z\) of \(Q\) is
\[
            \nu_z=D(z)/Q'(z)>0,
\]
by the partial fractions of \(u^\top(z'I-L)^{-1}u=D(z')/Q(z')-1\). In the formulas below write \(\sum_z\) for a sum over all four roots.

**Lemma.** Let \(f(a,b;z)\) be a polynomial in \(z\) with coefficients rational in \(a,b\). If at two different eigenvalues \(a,b\)
\[
                  \sum_z\nu_z f(a,b;z)=R(a,b)
\]
for a rational function \(R\), identically as \(h\) varies in an open set, then \(f=0\) and \(R=0\).

*Proof.* We can regard the four roots as \(a,b,c,d=-a-b-c\) with \(a,b,c\) independent, and \(e_1\) as a fourth independent parameter. Indeed the changes to elementary symmetric coordinates are locally invertible at distinct roots, for \(h\) and for the trace-zero eigenvalue list. After clearing denominators an identity on this open set is an algebraic identity. In particular we can later send \(c\) to infinity even though \(h\) started positive.

The coefficient of \(e_1\) in the identity is
\(\sum_z z^3 f(a,b;z)/Q'(z)=0\).
Write \(z^3 f(a,b;z)=J(z)+(z-a)(z-b)U(z)\) with \(\deg J\le1\). The linear interpolation sum \(\sum_z J(z)/Q'(z)\) is zero by comparing the cubic coefficient in Lagrange interpolation. Thus \(U(c)=U(d)\). In the original identity the contribution of \(J\), namely \(\sum_z D(z)J(z)/(z^3 Q'(z))\), stays bounded as \(c\to\infty\) with generic fixed \(a,b,e_1\). In fact \(e_2=c^2+O(c),\ e_3,e_4=O(c^2)\), so the two fixed-root terms are bounded and the two moving-root terms are \(O(1/c)\). The remainder is
\[
            U(c)\frac{D(c)/c^3-D(d)/d^3}{c-d}.
\]
The quotient tends to 2 since \(D(c)/c^3=2c+O(1)\), similarly at \(d\). Hence \(U\), a polynomial bounded at infinity, is constant in \(z\). This makes \(z^3 f\) of degree at most two, so it is zero. This proves the lemma.

## 5. Marked moments on paths

For any real weights \(a_i\) on a path of length \(M\), set
\[
 \mathcal E_h[Z]=\sum_{X\ \mathrm{proper}}\Big(\prod_i h_{X_i}\Big) Z(X).
\]
This is an unnormalized weighted sum. The first and second moments of \(\sum_i a_i f(X_i)\) under \(\mathcal E_h\), for arbitrary \(h,f\), determine \(a\) up to reversal. We prove this together with the fact that equality of \(\mathcal H_a\) and \(\mathcal H_{a'}\) supplies these moments.

At \(q=e^{2z}\) normalize each \(W_c\) by \(3e^{3z}\) (the total exponent \(\sum a_i\) is common). Its logarithmic derivative at zero is \(-C_c/3,\ C=(-3,-1,1,3)\). Thus the first moment agrees for \(f=C\) and by permutation of the variables \(h_c\) for every permutation of \(C\). Those vectors span the centered color functions; constant functions are handled by the common sum.

Let \(d_i\) be the difference of the symmetric parts of \(a,a'\) under reversal. The antisymmetric part contributes nothing to the first moment. Set
\[
          J(a,b)=\sum_{i=0}^M d_i a^i b^{M-i},
\]
using \(a,b\) locally as spectral arguments. This is symmetric, with zero restriction to the diagonal, hence divisible by \((a-b)^2\). For a color mark \(f\), put
\[
 R_a=\sum_c \frac{h_c f_c}{a+h_c},\qquad
 M_{ab}=\sum_c\frac{h_c f_c}{(a+h_c)(b+h_c)}.
\]
Here \(a,b\) range over the four eigenvalues. The quantities \(R_a\) are independent coordinates for \(f\), by the Cauchy matrix, or by rational interpolation of a numerator of degree at most three. For \(a\ne b\), \(M_{ab}=(R_a-R_b)/(b-a)\), and \(\sum_b \nu_b M_{ab}=R_a\). Indeed the unit eigenvector at \(a\) has entries \(\sqrt{\nu_a}\,u_c/(a+h_c)\); expanding \(u\) gives \(\sum_b\nu_b/(b+h_c)=1\).

The first moment difference is \(\sum_i d_i u^\top L^i\operatorname{diag}(f)L^{M-i}u\). In spectral coordinates it is \(\sum_{a,b}\nu_a\nu_b J(a,b) M_{ab}=0\). The coefficient of \(R_a\) therefore gives
\(\sum_b\nu_b J(a,b)/(b-a)=0\),
where the polynomial quotient vanishes at \(b=a\). The lemma (with the second fixed eigenvalue unused) implies \(J=0\). Thus \(a,a'\) have identical symmetric parts.

In the second derivative of the normalized \(\mathcal H\), terms involving the second logarithmic derivative of an individual site now agree: they are linear in the profile. The remaining terms give equality of second moments for the permutations of \(C\). Their squares span all symmetric quadratic forms on the three-dimensional centered space. Indeed on the first three coordinates \(x,y,z\) the rows \((x^2,y^2,z^2,xy,xz,yz)\) for
\[
 (-3,-1,1),\,(-3,-1,3),\,(-3,1,-1),\,(-3,1,3),\,(-3,3,-1),\,(-1,-3,1)
\]
have determinant \(-184320\). Constants again follow from equal sums and first moments. Thus second moments agree for every \(f\).

Let \(p,p'\) be the antisymmetric parts of the two profiles. Cross terms between symmetric and antisymmetric parts vanish by path reversal. Write \(D_{ij}=p_i p_j-p'_i p'_j\), a symmetric, centrosymmetric matrix with zero row sums. Form the polynomial
\[
 K(a,b,c)=\sum_{i<j}D_{ij}a^i b^{j-i}c^{M-j}
                       +\tfrac12\sum_i D_{ii}a^i c^{M-i}.
\]
It is symmetric in \(a,c\), with \(K(a,a,b)+K(a,b,b)=0\) by the row sums. Thus \(d(a,b)=K(a,a,b)\) is skew, and
\[
 g(a,b,c)=\frac{K(a,b,c)-d(b,c)-d(b,a)}{(a-b)(c-b)}
\]
is polynomial, symmetric in \(a,c\). Half the second moment difference is
\[
 0=\sum_{a,b,c}\nu_a\nu_b\nu_c K(a,b,c) M_{ab} M_{bc},
\]
by inserting two marks in the path matrix product, with the diagonal half-weight for coincident positions. The two \(d\)-terms combine, using \(\sum_c\nu_c M_{bc}=R_b\), to
\[
      2\sum_{a<b}\nu_a\nu_b \frac{d(a,b)}{b-a}(R_a-R_b)^2 .
\]
The \(g\)-terms give
\(\sum_{a,b,c}\nu_a\nu_b\nu_c g(a,b,c)(R_b-R_a)(R_b-R_c)\).
Equating the coefficient of \(R_aR_b\) for distinct \(a,b\) therefore yields
\[
 \sum_c\nu_c\big(g(a,c,b)-g(b,a,c)-g(a,b,c)\big)=2d(a,b)/(b-a).
\]
By §4, both \(d\) and the polynomial in parentheses vanish identically. Permuting \(a,b,c\) and using the symmetry of \(g\) gives \(g=0\); for example adding the equations for \((a,b,c)\) and \((a,c,b)\) gives \(-2g(b,a,c)=0\). Hence \(K=0\). Its distinct monomials show \(D=0\), so the antisymmetric parts coincide up to common sign. This proves the inverse statement and the theorem.

## Scope and replay

The argument is algebraic except for elementary quantitative estimates. dec14-caterpillar-uniform.py checks constants, the determinant, exact generic inversion ranks for small paths and transfer identities; those checks are supplemental. The obstruction to using §5 directly for the full conjecture is that the unrefined \(F\) does not in general supply the independent fugacities \(h_c\); §3 supplies them only after count separation.
