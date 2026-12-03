# Shared splitting directions for qutrit clocks

Suppose two unit rays coincide at a unit vector \(p\). After matching their phases they split as \(p\pm td+O(t^2)\), with \(p^*d=0\). Choose another ray \(q\) distinct from \(p\). Assign clock coefficients \(1,\omega^2,\omega\) to \(q,p_+,p_-\), respectively. Permutations only rotate or conjugate the contrast phases and preserve the unordered eigenbasis.

Put \(P=pp^*, Q=qq^*, D=pd^*+dp^*\), and \(s=\sqrt{1-|p^*q|^2}>0\). Write \(u_+,u_-,k\) for unit eigenvectors of \(Q-P\) with eigenvalues \(s,-s,0\). The simple limiting clock column is \(u_+\). In coordinates \((u_-,k)\) the other two limiting projectors are the eigenprojectors of
\[
 M_q(d)=\begin{pmatrix}
 (3/2)u_-^*Du_- & 2u_-^*Dk\\
 2k^*Du_- & -(3/2)u_-^*Du_-
 \end{pmatrix}
\]
whenever this matrix is nonzero and the approaching triple is independent. Thus all the regular first-order choices for this pair depend on one real projective direction in four variables. An overall sign exchanges the two columns.

## Proof

On independent triples \(C=X\Lambda X^*\) has positive determinant. Its polar unitary \(U\) has determinant one and equals the polar unitary of \(C+\operatorname{adj}(C)^*\). Indeed if \(C=UH\) the latter matrix is \(U(H+\operatorname{adj}H)\). At the limit \(C_0=Q-P\), the augmented matrix is invertible and its polar in the ordered basis \((u_+,u_-,k)\) is \(U_0=\operatorname{diag}(1,-1,-1)\). This supplies a differentiable extension about this rank-two contrast. The positive root at the center is \(H_0=\operatorname{diag}(s,s,0)\).

Write \(K=U_0^*U'(0)\). Differentiating the Hermiticity of \(U^*C\) gives
\[
 KH_0+H_0K=U_0^*C'-C'^*U_0,\qquad \operatorname{tr}K=0 .
\]
Here \(C'=-i\sqrt3 D\). Any common first-order movement of the pair or of \(q\) adds a Hermitian term to \(C'\), which drops out on each diagonal block of \(U_0\). Also \(D_{kk}=0\) and \(D_{++}=-D_{--}\). The equation gives \(K_{--}=i\sqrt3 D_{--}/s\), \(K_{-k}=2i\sqrt3 D_{-k}/s\), and \(K_{kk}=-2i\sqrt3 D_{--}/s\). After removal of its scalar part the compressed derivative of \(U\) is therefore a nonzero scalar times \(M_q(d)\). Projecting the eigenvector equation onto the isolated and repeated blocks gives first-order eigendirections equal to those of this compression when its eigenvalues differ. If the compression vanishes, higher orders can determine the columns.

## A constraint from tightness

For a nine-ray unit frame with \(\sum Q=3I\), let \(s_q^2=1-|p^*q|^2\) and \(k_q\) be a unit normal to \(p,q\) when \(s_q>0\). For \(s_q=0\) give the term weight zero. With \(B=I-P\),
\[
 s_q^2 k_q k_q^*=s_q^2 B-BQB,\qquad
 \sum_q s_q^2 k_qk_q^*=3B,\qquad \sum_q s_q^2=6.
\]
For every unit \(d\perp p\), some partner has \(a=|k_q^*d|^2\ge1/2\). For that partner \(|u_-^*p|^2=(1+s_q)/2\), \(|u_-^*Dk_q|^2=(1+s_q)a/2\), and \(|u_-^*Du_-|^2\le(1-s_q^2)(1-a)\). The last estimate follows by resolving \(d\) into the in-plane direction perpendicular to \(p\) and the normal. Consequently the squared diagonal entry of \(M_q(d)\) divided by its squared off-diagonal entry is at most \(9(1-s_q)(1-a)/(8a)\le9/8\). Each of its two eigenvectors puts at least \((1-3/\sqrt{17})/2\) of its probability on each of \(u_-,k_q\).

## A four-variable certificate to seek

Fix a limiting frame and a Hermitian score tuple \(W\), and let \(T\) be its target score at visibility \(3/4\). Extend \(M_q(d)\) by zero on \(u_+\), put \(S=I-u_+u_+^*\) and \(m_q(d)^2=\operatorname{tr}(M_q(d)^2)/2\). For two candidate labels \(a,b\) on the split columns let
\[
 h=T-\max_c u_+^*W_cu_+ -\operatorname{tr}[(W_a+W_b)S]/2,\qquad
 \ell(d)=\operatorname{tr}[(W_a-W_b)M_q(d)] .
\]
If \(h\le0\), one ordering of these labels already attains the target, including at a repeated eigenvalue by averaging the two orderings. For \(h>0\), strict failure when \(m_q(d)>0\) requires \(\ell(d)^2-4h^2m_q(d)^2<0\), by evaluating both orderings. At \(m_q(d)=0\) that quadratic is zero. These are real quadratic forms on the same four coordinates of \(d\). A nonnegative combination with positive definite matrix rules out every nonzero splitting direction for this witness. This is a sufficient certificate for the first-order model. Existence for every witness and frame remains open.

## Certified examples

The base was obtained by phase-aligning and averaging pairs (3,9) and (7,8) of the saved record, followed by tight-frame correction. Identical nominal rays undergo identical corrections in the exact-center proof. The center certificate uses only triples avoiding both repeated pairs. Its neighborhood bound therefore holds for simultaneous complex splittings in all directions. On the finite split, the primal and dual fixtures identify the same center through identical nominal rays, denominator and correction radius. Run the accompanying standard-library replay for both examples.
