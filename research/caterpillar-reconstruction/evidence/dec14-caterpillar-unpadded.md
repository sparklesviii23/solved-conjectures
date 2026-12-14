# Removing the endpoint restriction from the ternary marked inverse

Companion to dec14-caterpillar-mark3.md. This note extends its inverse lemma to **all** symmetric or antisymmetric markings (also at the first and last vertices) on an ordinary path. It yields another sufficient condition for Bingham et al., arXiv:2610.31785v1, Conjecture 6.1. It does not assert the full conjecture.

## Consequence

Among caterpillars with the same number \(m\ge2\) of nonleaves, if **both** words of actual pendant counts \(\ell_i\) are multiples of \(26\cdot 3^r\), \(3^r>3m\), then \(F\) determines the tree up to isomorphism within this class. Given \(m\) and the total order, even \(F\bmod3\) suffices. There is no lower bound on the positive counts beyond divisibility and any internal counts can be zero.

## Inverse proof

Use all notation of mark3 §1, with n the number of path edges; \(n=1\) is immediate from the constant mark in the symmetric case and the nonzero second moment of \(f_{X_0}-f_{X_1}\) in the antisymmetric case (take \(f\) the indicator of 0). Work in characteristic three for \(n\ge2\); rational coefficients then follow by reduction as in that proof.

Here is a convenient consequence of spectral separation. If a homogeneous expression \(F(z)\) of degree k in z and the nonzero eigenvalues satisfies \(\sum_{z\ne0}\nu_z F(z)=H\), where \(H\) of degree \(k+1\) is also expressed solely in those eigenvalues, then
\[
 \sum_{z\ne0} z F(z)=H,\quad \sum_{z\ne0} z^2 F(z)=0,\quad
 \sum_{z\ne0} F(z)/z=0.
\]
Indeed normalize by \(s=\sqrt E\) as in mark3 and compare the independent coefficients of \(1,e_1/s,e_4/E^2\). Since \(Y/z=E-z^2\) on the nonzero roots, \(\sum F(z)=0\) also. For a fixed nonzero root c and the other two d,e, multiply by \((z-d)(z-e)\) and sum: \(-E F(c)=cH\) because \(c+d+e=0\) and the cubic derivative is \(-E\). All identities in this paragraph are for the three nonzero eigenvalues.

In the first-moment equation take \(a=0\); the distinct nonzero contributions are \(\nu_w d_0 w^{n-1}\). Their independence after normalization gives \(d_0=0\), so padded inversion applies.

In the second-moment equation (2) of mark3 let \(D_{ij}=p_i r_j+r_i p_j\) for antisymmetric p and r, \(B=p_0 r_0\). The zero row sums give \(d(a,0)=-Ba^n\), and \(K(0,a,0)=-2Ba^n\). Thus \(f_{a0}(0)=-g(0,a,0)=0\) **even without padding**. For any nonzero a, (2) and the consequence above give
\[
                  f_{a0}(c)=-\frac{2 B a^{n-1} c}{E}.
\]
For \(a,c\) distinct nonzero eigenvalues \(E=(a-c)^2\), and their ratio is transcendental. As the left side is polynomial, evaluating the cleared homogeneous identity at \(a=c=1\) forces \(B=0\).

Interchange the two factors so \(r_0=0\). Write \(R(a,c)=\sum r_i a^i c^{n-i}\), which is skew. The identity \(K(a,c,0)=-p_0 R(a,c)\) and the now vanishing \(f_{a0}(c)\) give
\[
       0=ac f_{a0}(c)=p_0 R(a,c)-d(a,c)-K(a,0,c).
\]
Indeed \(g(a,c,0)=(p_0 R(a,c)-d(a,c))/(c(a-c))\), with the analogous denominator \(a(a-c)\) for \(g(0,a,c)\). Swapping the two arguments gives
\(K(a,0,c)=0,\ d(a,c)=p_0 R(a,c)\) identically. All three g values entering \(f_{ab}(0)\) now vanish for distinct nonzero roots a,b.

Use (2) with those roots. The spectral consequence gives
\(f_{ab}(a)=-2a\,d(a,b)/[(b-a)E]\).
On the other hand \(f_{ab}(a)=-g(a,b,a)=-[K(a,b,a)+2d(a,b)]/(a-b)^2\). Thus, in characteristic three,
\[
            K(a,b,a)= (a+b)d(a,b)/(b-a).
\]
This is symmetric in a,b. Put \(P(T)=\sum p_iT^i,\ R(T)=\sum r_iT^i\). The autocorrelation identity at the end of mark3 §1 therefore reads
\[
 -2P(T)R(T)=(1+T^n)\frac{1+T}{1-T}\,p_0 R(T).
\]
If \(R\ne0\), cancel it, clear denominators and set \(T=1\), yielding \(p_0=0\), then \(P=0\). This proves the unpadded inverse.

## Application and replay

Apply the entirety of mark3 §3 to the path of the m nonleaves, with no extra padding, taking \(w_i=\ell_i\). Its first-variable degree bound is now \(3m\). The just-proved lemma allows nonzero marks on either endpoint. The finite field rank checks of mark3 apply unchanged. The separate script dec14-caterpillar-unpadded.py performs direct spot checks on the spectral formula and the corrected nonzero endpoint identity, not used as a substitute for the proof.
