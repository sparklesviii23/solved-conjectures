# Rigidity of oriented fragments and a single reversal

For Bingham et al., arXiv:2610.31785v1, Conjecture 6.1. This is **not** a derivation of the rooted message from the prescribed unrooted output.

## 1. Binary encoding

For a palette \(J\) of integer colors among \(0,1,2,3\), write \(x=(q^i)_{i\in J}\), \(D=\operatorname{diag}(x)\), \(S=\mathbf1^{\mathsf T}x\). Use letters
\[
 A=\mathbf1 x^{\mathsf T}-D,\qquad B=S I-D .
\]
The word \(B^{\ell_1}A\cdots A B^{\ell_m}\) encodes the path of \(m\) spine sites carrying \(\ell_i\) pendant leaves. Canonical words for trees of order at least three start and end with B, and \(|w|=n-1\). The vector \(w\mathbf1\) (word interpreted as a matrix product) gives root-color-conditional weights with the root's own weight omitted, and \(x^{\mathsf T}w\mathbf1=F_J(w)\) is the proper coloring polynomial on \(J\). In particular both matrices are self-adjoint for the bilinear form \(D\), and \(A\mathbf1=B\mathbf1\). The convention for oriented fragments is that the final exponent \(\ell_m\) is positive unless the word is empty; the first may be zero.

## 2. Unrestricted projective rooted injectivity

For the four-color palette alone, \(w\mapsto [w\mathbf1]\) is injective into projective space over \(\mathbf Q(q)\) on the oriented fragments just defined. In particular neither equality up to a scalar nor equality of exclusion vectors \(Aw\mathbf1\) affords a nontrivial end-limb replacement. No length or degree limits are required.

Substitute \(q=1+3z\) and write \(\widetilde B=B/3\); this is integral and reduces to \(\mathrm{diag}(1,1-z,1+z,1)\) over \(\mathbf F_3\). Normalize each word by one division by three per B. For any nonempty suffix \(s\) ending in B, the similarly normalized \(G=A s\mathbf1\), reduced modulo three, is nonzero, satisfies \(\sum G_c=0\) and \(G_0=G_3=G_1+G_2\). Indeed the last positive B run of length \(a\) yields \((G_1,G_2)=((1+z)^a-1,(1-z)^a-1)\). Earlier sites of count \(b\ge0\) transform the pair by
\[
 \begin{pmatrix}-1&(1+z)^b-1\\ (1-z)^b-1&-1\end{pmatrix},
\]
whose determinant has constant term one. A trailing empty suffix at an A is forbidden by convention. Every normalized word vector is therefore nonzero modulo three.

The normalized root vectors have form \(\widetilde B^{\ell_1}G\) as above or \(\widetilde B^{\ell_1}\mathbf1\) for the terminal site. Their reductions are projectively defined over \(\mathbf F_3(z)\) even if the original vectors agree only projectively: all pairwise cross-minors vanish, and neither reduction is zero. The first-site count is recovered as the **first** nonnegative integer \(e\) for which \(\widetilde B^{-e}\) times the reduced vector has either zero coordinate sum or all coordinates equal. For \(e=\ell_1\) exactly one test succeeds, identifying continuation versus termination. For \(e<\ell_1\) the coordinate sum is nonzero: in the continuation case it is the mod-three four-palette partition function of the word with root count \(\ell_1-e>0\) and positive last count, after normalization; apply §1 of dec14-caterpillar-five.md. In the terminal case it has constant term one. Nor can the entries be equal: in the terminal case the diagonal powers are not constant as a vector; in the continuation case equality would require
\[
 (1-z)^{-(\ell_1-e)}+(1+z)^{-(\ell_1-e)}=1
\]
by \(G_0=G_1+G_2\), impossible at \(z=0\).

Now invert \(B^{\ell_1}A\) on the **original** projective vector over \(\mathbf Q(q)\) if continuing; both factors are invertible. Iterate. The full ordered fragment follows.

Four unrooted extension measurements would suffice for this task, for example \(F(B^j w),\ j=0,1,2,3\) form a Vandermonde system with distinct nodes \(S-x_c\), nonzero weights \(x_c\). However the problem supplies \(F(w)\) and color-usage information, **not** these extension measurements.

## 3. Variance factorization for a reversed block

Suppose two canonical words \(u z v,\ u z^{\rm rev} v\) are related by reversing one contiguous binary block. Here \(u,v\) may be empty, and a block may cut through a pendant run. Write \(U=u^{\rm rev},V=v\), each viewed as an oriented rooted fragment. Let
\[
 R_U(t)=\sum_{x\in U} t^{\mathrm{dist}(\mathrm{root},x)}
 =1+\sum_{i=1}^{r-1}(1+\ell_i)t^i+\ell_r t^r
\]
for a fragment with \(r\) sites, using \(R_\varnothing=1\) (the root alone). If \(z=B^{a_1}A\cdots A B^{a_d}\), either extreme \(a_i\) may be zero. For the tree of the block \(z\), let \(R_L,R_R\) count distances from its two endpoints. Then
\[
 R_L(t)-R_R(t)=\sum_{i=1}^d(a_i-a_{d+1-i})t^i .
\]
For any tree let \(\mathcal D(t)=\sum_{\{x,y\},x\ne y}t^{\mathrm{dist}(x,y)}\). The change between the two words' distance polynomials is exactly
\[
 \Delta\mathcal D(t)=(R_U(t)-R_V(t))(R_L(t)-R_R(t)).
\]
Indeed the two exterior trees are glued to the indicated endpoints, roots identified. Pairs entirely within a piece and pairs from opposite exterior pieces do not change. The two terms for exterior nonroot vertices versus the middle change by \((R_U-1)(R_L-R_R)+(R_V-1)(R_R-R_L)\).

By §1 of dec14-caterpillar-binary.md the specialization recovers \(\mathcal D(-1/3)\) and \(\mathcal D(-1/2)\); the former already follows from \(t=1\) in the coloring invariant.

**Consequence 1.** Within the class of caterpillars of maximum degree at most four, a single reversal as above cannot preserve the given invariant unless the whole words are identical or reflected.

To see this, every coefficient of \(R_U,R_V\) lies in \([0,3]\). If agreement holds at both evaluations then \(U=V\): the highest coefficient difference is divisible by both two and three, and iterating after its cancellation gives the result. If one exterior piece has at least one A, one end of the block spine is internal to the whole spine in both words (if \(d=1\) the block already equals its reflection). Thus, because the block is reversed and **both** trees meet the degree bound, both \(a_1,a_d\) and all intermediate \(a_i\) are at most two. A nonzero anti-reciprocal integer polynomial with a root \(-1/p\), \(p\ge2\), has a coefficient of magnitude at least \(p^2-p+1\): it also has a root \(-p\) and is divisible in \(\mathbf Z[t]\) by \((1+pt)(p+t)\). In the nonzero quotient take the first coefficient of maximum magnitude \(M\). Its contribution at the next degree in the product gives a lower bound \((p^2+1)M-p(M-1)-pM\ge p^2-p+1\). Hence \(R_L-R_R\) cannot vanish at **either** tested point unless identically zero. So either \(z\) is palindromic or both evaluations force \(U=V\), which is whole-word reflection. If neither exterior contains A, \(R_U-R_V\) is a monomial times a constant and the middle difference has coefficients at most three; use the same bound for \(p=3\) alone.

**Consequence 2.** A swap of adjacent distinct letters cannot preserve the invariant nontrivially within maximum degree six. Now \(R_L-R_R=\pm(t-t^2)\) is nonzero at both evaluations and exterior coefficients are at most five. The same base-six argument applies. An exact scalar identity for this case, for any palette, is
\[
 F_J(uBAv)-F_J(uABv)=F_J(uA)F_J(v)-F_J(u)F_J(Av),
\]
since \(B=A+S I-\mathbf1 x^{\mathsf T}\). This reduces unrestricted adjacent swaps to a single rooted ratio \(F_J(Aw)/F_J(w)\) on the four-color palette, with an additional summed three-palette constraint; full projective identifiability does not by itself imply identifiability from that ratio.

For maximum degree three, Consequence 1 even holds with the four-color \(t=1\) specialization alone: exterior coefficients at most two suffice in base three.
