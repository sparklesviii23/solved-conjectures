# Sparse concentrated hairs: a ternary marked-path inverse and a linear-scale theorem

These are partial results for Bingham et al., arXiv:2610.31785v1, Conjecture 6.1. Only \(F=P_T(q,1)\) is used. Let \(m\ge2\) be the number of nonleaves. Index them from 1 to \(m\) along the path, with \(b_i=\deg(v_i)-1\). The **excess profile** \(w_i=b_i-1\) is nonnegative and may have arbitrarily many zeros.

**A. Unrestricted rival.** If \(w_i=K u_i\) with integral \(u_i\ge0\), set
\[
 U=m+\sum u_i,\qquad B=5000mU,\qquad N=\binom{U+3}{3},\qquad R=8\cdot 3^{m-1}.
\]
Either \(K\ge32N(B+N)\) or \(K\ge10000mR^2\) suffices to distinguish the tree by \(F\) from every other caterpillar. This includes arbitrary placements of bare sites among the sites of large excess.

**B. Two candidates on a linear-scale lattice.** Suppose that both excess profiles are multiples of \(26\cdot3^r\) with \(3^r>3(m+2)\). Then equality of \(F\) implies isomorphism. One may choose such a scale \(\le234(m+2)\). In B the lattice hypothesis **does apply to the rival**; A is the unrestricted-rival result. Part B needs only \(F\) modulo 3 once the number of vertices and the number of nonleaves are given.

This version corrects the earlier draft dec14-caterpillar-mark.md; it **does not assert** that part B holds for all large primes. The proof is independent of the flawed leading-term argument of that draft. The key distinction from dec14-caterpillar-uniform.md §5 is that the ordinary path color fugacities are now tied to \(1,q,q^2,q^3\). No independence of those variables is needed. The argument uses two ingredients from the independent companion lane: the cubic Artin–Schreier field check, and the suggestion to look for a Frobenius lift of a local inverse.

## 1. Marked inverse lemma

Work over the rational numbers or over the algebraic closure of \(\mathbf F_3\). Let \(n=m+1\) be the number of edges of a padded path \(0,\ldots,n\). For a mark \(f=(f_0,f_1,f_2,f_3)\), set
\[
 \langle Z\rangle=\sum_{X\ {\rm proper}}q^{\sum X_i}Z(X).
\]
A profile \(d\) is symmetric if \(d_i=d_{n-i}\), antisymmetric if \(d_i=-d_{n-i}\).

* If a symmetric \(d\) with \(d_0=d_n=0\) and \(\sum d_i=0\) has
\(\langle\sum_i d_i f_{X_i}\rangle=0\) as a polynomial for all \(f\), then \(d=0\).
* Let \(D_{ij}=v_i u_j+u_i v_j\), with \(u,v\) antisymmetric and zero at the two endpoints. If
\(\langle\sum_{i,j} D_{ij} f_{X_i}f_{X_j}\rangle=0\) identically for all \(f\), then \(D=0\).

Consequently the first and second moments for a padded word recover it up to reversal. Indeed the constant mark gives its sum, the first moments recover the symmetric part, and after subtracting that part the second moments compare two antisymmetric vectors. Their outer-product difference is of the form in the lemma (with the sum and half-difference as factors).

### Spectral identities

Put \(x_c=q^c\), \(l_c=\sqrt{x_c}\), \(L=ll^\top-\operatorname{diag}(x)\),
\[
 D_0(z)=\prod_{j=0}^3(z+x_j),\qquad
 Q(z)=zD_0'(z)-3D_0(z)=z^4-e_2(x)z^2-2e_3(x)z-3e_4(x).
\]
It suffices to prove the assertions over \(k=\overline{\mathbf F}_3\). Indeed, a nonzero rational first-moment witness could be cleared and divided to a primitive integer vector, hence would remain nonzero upon reduction; in the second case clear the two putative nonzero rational factors separately. The symmetric product of two nonzero vectors is nonzero in odd characteristic (look at their first nonzero indices). All moment identities are polynomial with integral coefficients.

Work over \(k(q)\) and its algebraic closure. Write \(E=e_2, Y=e_3\). The four eigenvalues are 0 and three nonzero roots of \(z^3-Ez+Y\); all are simple since \(E,Y\ne0\). None equals \(-x_i\) since the \(x_i\) are nonzero and distinct. Write \(\nu_z=D_0(z)/Q'(z)\). For \(z\ne0\) we have
\[
               \nu_z=z-e_1 z^2/E-e_4/(Ez).                           \tag{1}
\]
Indeed \(D_0(z)=e_1z^3-Ez^2+e_4,\ Q'(z)=-Ez\).

### Separation of the three nonzero spectral weights

Normalize by \(s=\sqrt E\). The three nonzero eigenvalues divided by s are \(t,t+1,t-1\), where \(u=t^3-t=-Y/s^3\). Put \(Z=q+q^{-1}\). Directly
\[
 E=q^3 Z(Z+1),\quad Y=q^3 e_1,\quad
 u^2=\frac{Z-1}{Z(Z+1)^3},\quad
 \frac{e_1}s=-u Z(Z+1),\qquad \frac{e_4}{E^2}=\frac1{Z^2(Z+1)^2}.
\]
In particular t is transcendental. We claim that \(1,Z,Z^2,Z^3\) are independent over \(k(t)\). The rational function in Z giving \(u^2\) has degree 4. Over \(k(Z)\) adjoining u has degree 2 by the simple zero at 1. At the unique place over \(Z=0\), the simple pole of \(u^2\) ramifies with index two and u has pole order one (equivalently, use the Laurent expansion in \(Z^{1/2}\)). Hence \(T^3-T=u\) has no solution in \(k(Z,u)\), since at a pole the left side has pole order a multiple of three. The cubic is irreducible there. Thus the extension from \(k(u^2)\) to \(k(Z,u,t)\) has degree \(4\cdot2\cdot3=24\), whereas \(k(t)/k(u^2)\) has degree 6. This proves the claim.

It follows that \(1,e_1/s,e_4/E^2\) are independent over \(k(t)\). To check the only nontrivial point, if
\(1/[Z^2(Z+1)^2]=a+b Z(Z+1)\),
multiply by \(Z(Z-1)\) to obtain
\(u^2(Z+1)=a(Z^2-Z)+b(Z^4-Z^2)\). Reduce \(Z^4=(Z-1)/u^2-Z\). Comparison forces \(a=b=-u^4\) and then \(-u^2-u^4=u^2\), impossible. Finally (1) gives independence of the three \(\nu_z/s\) over \(k(t)\), since the three rows \((t_i,1,1/t_i)\), \(t_i=t,t\pm1\), form an invertible matrix by Vandermonde.

For clarity the algebra from dec14-caterpillar-uniform.md §5 is repeated here. For eigenvalues \(z,w\) set
\[
 R_z=\sum_i x_i f_i/(z+x_i),\qquad
 M_{zw}=\sum_i x_i f_i/((z+x_i)(w+x_i)).
\]
The \(R_z\) are independent coordinates, by interpolation of a numerator of degree at most three. The eigenvectors with coordinates \(l_i/(z+x_i)\) have inner product 1 with \(l\), squared norm \(1/\nu_z\), and are mutually orthogonal, by \(Q/D_0=1-\sum x_i/(z+x_i)\). Hence \(M_{zw}=(R_z-R_w)/(w-z)\) for \(z\ne w\) and \(\sum_w\nu_w M_{zw}=R_z\).

For the first assertion write \(J(z,w)=\sum_i d_i z^i w^{n-i}\). This is symmetric with \(J(z,z)=0\). Expanding the marked path gives
\[
 0=\sum_i d_i l^\top L^i\operatorname{diag}(f)L^{n-i}l
  =\sum_{z,w}\nu_z\nu_w J(z,w)M_{zw}.
\]
Equating the coefficient of \(R_a\) yields \(\sum_{w\ne a}\nu_w J(a,w)/(w-a)=0\). Take \(a\ne0\). The zero-mode term drops out by endpoint padding. Divide by the common power \(s^n\); the remaining coefficients of \(\nu_w/s\) are in \(k(t)\). Separation gives \(J(a,w)=0\) for any two distinct nonzero roots. Their ratio is transcendental, so by homogeneity \(J=0\). This proves the first assertion.

For the second let
\[
 K(z,w,y)=\sum_{i<j} D_{ij}z^i w^{j-i}y^{n-j}
            +\tfrac12\sum_i D_{ii}z^i y^{n-i},\qquad d(z,w)=K(z,z,w).
\]
By symmetry and reversal \(K(z,w,y)=K(y,w,z)\), and \(d(z,w)\) is skew by the zero row sums of \(D\). The polynomial
\[
   g(z,w,y)=\frac{K(z,w,y)-d(w,y)-d(w,z)}{(z-w)(y-w)}
\]
is homogeneous of degree \(n-2\). Half of the given moment is
\(\sum_{z,w,y}\nu_z\nu_w\nu_y K(z,w,y) M_{zw}M_{wy}\).
The part with \(g\) equals
\(\sum_{z,w,y}\nu_z\nu_w\nu_y g(z,w,y)(R_w-R_z)(R_w-R_y)\).
The other two terms, by \(\sum_y\nu_y M_{wy}=R_w\), combine into
\(2\sum_{\{z,w\}}\nu_z\nu_w d(z,w)(R_z-R_w)^2/(w-z)\), summing over unordered distinct pairs. Comparing the coefficient of \(R_a R_b\) gives
\[
 \sum_c\nu_c [g(a,c,b)-g(b,a,c)-g(a,b,c)]=2d(a,b)/(b-a).                 \tag{2}
\]

Write \(f_{ab}(c)=g(a,c,b)-g(b,a,c)-g(a,b,c)\). Set \(b=0,\ a\ne0\) in (2). All terms \(d(a,0),d(0,a),K(0,a,0)\) vanish by endpoint padding and thus \(f_{a0}(0)=-g(0,a,0)=0\). As above divide by \(s^{n-1}\) and separate the nonzero weights, obtaining \(f_{a0}(c)=0\) for every nonzero root c. When \(a,c\) are distinct nonzero roots,
\[
     ac\, f_{a0}(c)=-d(a,c)-K(a,0,c).
\]
For clarity, putting \(A=d(a,c)/(c-a)\), the three terms before subtraction are \(A/c,\ A/a,\ K(a,0,c)/(ac)\), respectively. Swapping a and c, the first summand on the right is skew, the second symmetric. Thus both vanish, identically as homogeneous polynomials by transcendence of \(a/c\).

Now in (2) take \(a,b\) distinct nonzero roots. The zero-mode term vanishes again by the just-proved identities. Separation gives \(f_{ab}(a)=-g(a,b,a)=0\), so
\(K(a,b,a)=0\), identically. Put \(U(T)=\sum u_i T^i,\ V(T)=\sum v_i T^i\). Direct coefficient comparison gives
\[
 K(1,T,1)+K(1,T^{-1},1)
       = U(T)V(T^{-1})+V(T)U(T^{-1})
       =-2T^{-n}U(T)V(T)
\]
by antisymmetry. Hence at least one of \(U,V\) is zero, as needed.

## 2. Application A

Use dec14-caterpillar-scale.md §1a or §1b with a slight shift. In §1a the phase sign becomes \((-1)^{\sum u_i}\), the residual angles are at most \(12\pi m/K\) as before, and \(n_{\rm tree}-m\le2UK\). Recoloring gives \(b'=K u'+\delta'\) with \(u'\ge0\) integral and \(|\delta'_i|\le4000U\). Since \(\sum b_i=K\sum u_i+m\), the residual sum is \(m\). The Wronskian bounds still hold with the new \(B,N\). In §1b the unprimed monomials have count vectors differing from \(K\)-multiples by at most \(m\) per coordinate. In that proof \(D=R(15m+8R)\), so all primed vectors are within \(2D+m\) per coordinate of the corresponding multiple. Recoloring gives \(|\delta'_i|\le4D+2m\); uniqueness and matching follow from \(m(4D+2m)+2D+m<K\). Either way, the grouped identity in that note becomes
\[
             \mathcal G_{u,\mathbf1}(h;q)=\mathcal G_{u',\delta'}(h;q).
\]

Set all \(h_c=1\). The expressions are the ordinary path-profile formulas with formal degree-minus-one lists \(\mathbf1,\delta'\), even though the latter need not be positive. By §2 of dec14-caterpillar-uniform.md, the energy at \(-1/3\) is equal and the ones uniquely minimize it among integer words of sum \(m\). The energy identity extends from positive words to arbitrary integral words: normalize each leaf factor by 3 and put \(q=e^z\); each Taylor coefficient through order two is a polynomial in the formal exponents. The equality between the second (uncentered) moment and its pair-distance formula, using the mean \(3(2+\sum b_i)/2\), is thus a polynomial identity, valid at all integers. Hence \(\delta'=\mathbf1\).

Both grouped expressions are now ordinary weighted path polynomials on \(0,\ldots,m+1\) with the two extra endpoints unmarked, since the endpoint factors \(W_{X_1},W_{X_m}\) sum freely over these extra vertices. Put \(h_c=e^{z f_c}\); the first two derivatives give the marked moments for \(u,u'\) with variables \(q^{X_i}\). Section 1 identifies \(u\) up to reversal, proving A.

## 3. Application B

By the order and leaf-content tests in dec14-caterpillar-uniform.md the values \(m,\sum w_i\) are common; write \(n=m+1\) as above and \(R=3^r>3(m+2)\). Pad the excess vector by zero at both ends, and set \(v=w/R\), \(v'=w'/R\). Thus \(v,v'\) are integral multiples of 26 at every site.

Write \(W_c(y)=\sum_{i\ne c} y^i\), with colors \(0,1,2,3\). Over \(k\), define the bivariate polynomial
\[
  H_v(q,y)=\sum_{X\ {\rm proper\ on}\ 0,\dots,n}
                  q^{\sum X_i}\prod_i W_{X_i}(y)^{v_i}.
\]
Then \(F\bmod3=H_v(q,q^R)\) by Frobenius, including at the endpoints since the two extra vertices are the two distinguished pendant leaves. The degree in the first variable is at most \(3(m+2)<R\); base-R disjoint blocks of powers of q give \(H_v=H_{v'}\).

For each \(\alpha\in\mathbf F_{27}\) with all four \(W_c(\alpha)\ne0\), put
\[
 f_c(\alpha)=W'_c(\alpha)/W_c(\alpha),\qquad
 B_c(z)=W_c(\alpha+z)/W_c(\alpha).
\]
The following single finite-field rank computation is independent of m:
* \(g=(f_i-f_3)_{i=0}^2\) spans the three-coordinate space as \(\alpha\) varies.
* The vectors \(g\otimes g^{3^a}\) span a space of dimension 6 for \(a=0\) (all symmetric tensors), and 9 for \(a=1,2\) (all tensors). The power acts coordinatewise.

The companion dec14-caterpillar-mark3.py, function jet(), checks this by field elimination on the 25 admissible points in \(\mathbf F_3[T]/(T^3-T+1)\). It is enough to test these three exponents since Frobenius has order three on this field.

For any integral vector \(d\), use the path-dependent formal unit
\[
       U_d=\prod_i B_{X_i}(z)^{d_i}.
\]
For \(d\ne0\), let \(e(d)\) be the minimum 3-adic valuation of its entries, and \(\bar d\) their reduction modulo three after division by \(3^{e(d)}\). The first possible nonconstant coefficient in \(U_d\) occurs at \(z^{3^{e(d)}}\), and is
\[
               \sum_i \bar d_i f_{X_i}(\alpha)^{3^{e(d)}}.
\]
This holds for negative exponents too by formal inversion. Decompose v and \(v'\) into their symmetric and antisymmetric parts \(s,p\) and \(s',p'\) under reversal. They are integral since the entries are even. Each \(W_c(\alpha)^{v_i}=1\); thus by reversal the identity of H's yields
\[
 0=\Big\langle
 (U_s-U_{s'})(U_p+U_{-p})+
 U_{s'} (U_p-U_{p'})(1-U_{-p-p'})
 \Big\rangle .
\]
The first bracketed summand is zero if \(s=s'\) and otherwise starts no earlier than \(3^{e(s-s')}\). Its coefficient there is twice a first marked moment, which is nonzero for some admissible \(\alpha\) by §1 and the span of g. Indeed \(\bar d\) has sum zero so constants in the mark do not matter. The second summand is zero if \(p=\pm p'\), and otherwise its first possible order is
\[
                3^{e(p-p')}+3^{e(p+p')}.
\]
The coefficient is a product moment with vectors \(\overline{p-p'}\), \(\overline{p+p'}\), both nonzero and antisymmetric. The two marks are the corresponding two Frobenius powers of \(f(\alpha)\). If the coefficient vanished for every \(\alpha\), the tensor span (simultaneous Frobenius powers simply permute the admissible points) would force vanishing with every common mark. This contradicts §1 since in odd characteristic the mixed moment with a common mark is half the stated symmetric-product moment. The two possible initial orders cannot coincide by their ternary expansions, so neither summand can have a finite initial order. We conclude \(s=s'\) and \(p=\pm p'\), as required.

## Replay

Run the companion Python script without optimized mode. The field ranks in jet() are used in B. The 240 direct marked/spectral identity substitutions over \(\mathbf F_{243}\) are supplementary checks on the formulae, not the proof of A. The scale hypotheses in A and B are sufficient conditions only. The unqualified conjecture is not asserted here.
