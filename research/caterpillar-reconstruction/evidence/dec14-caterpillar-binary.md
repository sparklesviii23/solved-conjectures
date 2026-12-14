# Two signatures for unbounded spines

Notation as in dec14-caterpillar-five.md. These are partial reconstruction results for arXiv:2610.31785v1 Conjecture 6.1, **not** full reconstruction. For a canonical spine put \(b_i=\deg(v_i)-1\), now indexing \(0,\ldots,m-1\). Both \(m\) and \(\sum b_i=n-2\) are recovered by §1 of that note. We assume \(m\ge2\).

## 1. A variance decoder

For a specified alphabet \(b_i\in\{a,b\}\), \(0<a<b\), let \(d=\gcd(a,b)\), \(A=a/d,\ B=b/d,\ g=B-A\).

**Result.** The principal specialization with \(t\) retained distinguishes every pair of caterpillars in that alphabet, with no spine-length bound, if
\[
 A\bmod 6,\ B\bmod 6 \text{ are } \{1,4\}\text{ or }\{2,5\}.
\]
For alphabet \(\{1,2\}\) (subcubic trees), the same conclusion holds if either tree has at least one endpoint of the canonical spine of degree three. Comparisons against trees outside the specified alphabet are not asserted.

Let \(D_j\) count unordered vertex pairs of distance \(j\). The two evaluations \(\sum_j D_j(-1/r)^j\) for \(r=2,3\) are known. Indeed for any palette of size \(r+1\) with uniform proper coloring of a tree, color transitions along a path are uniform on all other colors. On every centered color statistic the transition operator acts as \(-1/r\). Therefore the variance of the sum of color labels is the single-vertex variance times \(n+2\sum_jD_j(-1/r)^j\). For \(r=3\) use \(P(q,1)\), and for \(r=2\) use the summed three-palette polynomial \([t^3]P+2[t^2]P\) and subtract each component's known mean-square term with the common known count \(3\cdot2^{n-1}\); no individual triple polynomial is needed.

In this fixed alphabet both symbol counts are known. Thus \(D_1=n-1\) and \(D_2=\sum_i\binom{b_i+1}2\) are known, while for \(u\ge1\),
\[
 D_{u+2}=\sum_{i:i+u<m} b_i b_{i+u},
\]
by choosing the first and last internal vertices of the path. Set \(w_i=b_i/d\) and
\(C_k=\sum_{i=0}^k w_iw_{m-1-k+i}\), \(0\le k\le m-2\).
Multiplying the remaining evaluated distances by \((-r)^{m+1}/d^2\) gives \(\sum C_k(-r)^k\).

If two words give the same evaluations, each coefficient difference is divisible by \(g\). Whenever the coefficients match through \(k-1\), their next difference **divided by \(g\)** is zero modulo 6, by the two evaluations. In particular endpoint products \(A^2, AB, B^2\) distinguish the unordered endpoint type since the divided differences are \(A,B,A+B\), all nonzero modulo 6 in the stated cases.

When the endpoints differ, orient them in the same order. At the next unknown level \(i\le\lfloor(m-1)/2\rfloor\), the two new letters contribute, after division and removal of a known constant, one of \(0,A,B,A+B\) modulo 6. These are distinct. If the two indices coincide the two choices remain distinct. This recovers the two ends inward.

When both endpoints equal \(E\), put \(x_i=(w_i-A)/g,\ y_i=x_{m-1-i},\ s_i=x_i+y_i,\ z_i=x_i-y_i\). The coefficient identity is
\[
 4C_k=\sum_{i=0}^k\big((2A+g s_i)(2A+g s_{k-i})-g^2z_i z_{k-i}\big).
\]
Initially \(z_0=0\). Recover \(s_i\in\{0,1,2\}\) in order until the first asymmetry \(s_h=1\) (if none, done), orienting so \(z_h=1\). At each index \(k\) through \(2h\), only the new \(s_k\) matters, since \(z_h^2\) is fixed. For \(k>2h\), the only new orientation is \(z_{k-h}\), whose absolute value is already known from \(s_{k-h}\). Thus at each step the difference between two candidate coefficients divided by \(g\) is
\[
 E\,\Delta s_k-\tfrac{g}{2}\,\Delta z_{k-h}
\]
with the second term absent through \(2h\). Since \(E\not\equiv0,3\bmod6\), the first term alone can vanish modulo 6 only for equal \(s_k\). If the orientation differs, the second term is \(\pm g\); \(g\equiv3\bmod6\) cannot equal \(E t\bmod6\) for \(-2\le t\le2\), and for the subcubic case \(E=2,\ g=1\) parity suffices instead. Thus both the new sum and the orientation are forced. All needed orientations have \(h\le i\le\lfloor(m-2)/2\rfloor\), so are determined at \(k=h+i\le m-2\). This proves the result.

## 2. A separate mod-nine contact signature

Assume all pendant counts \(\ell_i\) are 0 or 1 (the remaining subcubic endpoint case). Let \(L=\sum\ell_i\ge2\). Write \(d_j\) for the positive distance between the \(j\)th and \((j+1)\)st pendant-bearing sites, \(1\le j<L\); the first and last sites both bear leaves, hence \(\sum d_j=m-1\). Then \(P(q,1)\) determines all the indexed numbers
\[
 [d_j=1]+[d_{L-j}=1].
\]
This result is independent of the variance decoder.

Work at \(q=1+3z\), over \(\mathbf Z_{(3)}[z]\). Write \(\mathbf1\) for a column of four ones, \(J=\mathbf1\mathbf1^{\mathsf T}\), \(E=J/4,\ N=I-E\), \(X=(q^i)_{i=0}^3,\ D=\mathrm{diag}(X)\), \(S=\sum X_i\), \(V=(SI-D)/3,\ R=(I-J)D,\ A=z\,\mathrm{diag}(0,1,2,3)\). Then
\[
 (-1)^{m-1}3^{-L}P(1+3z,1)=X^{\mathsf T} V R^{d_1}V\cdots R^{d_{L-1}}V\mathbf1.
\]
Modulo 9, \(R=N-3E+3NA\), so for \(d\ge1\)
\[
 R^d=N+3(dNAN+NAE)-3[d=1]E .
\]
This follows either by induction or by inserting exactly one perturbation of \(N\). Modulo 3, \(V=I-A\). Inserting \(NAN\) at a gap into the otherwise reduced product gives the same scalar at every gap, since \(NVN=N-NAN\) commutes with \(NAN\) on the range of \(N\). Thus the contribution with coefficient \(3d\) depends only on \(\sum d_j\). All other terms are independent of the gap word except
\[
 -3\sum_{j=1}^{L-1}[d_j=1]h_j h_{L-j}\pmod9,\qquad
 h_j=\mathbf1^{\mathsf T}V(NV)^{j-1}\mathbf1\bmod3 .
\]
The \(1/4\) from the projection \(E\) reduces to one.

Now \(h_1=1\). For \(j\ge2\), set \(v=A\mathbf1,\ K=NAN\) modulo 3. Then
\(h_j=v^{\mathsf T}(I-K)^{j-2}v\).
Since \(K^2v=-z^2v,\ v^{\mathsf T}Kv=0,\ v^{\mathsf T}v=2z^2\),
\[
 h_j=2z^2 B_{j-2},\qquad B_a=\tfrac12((1+t)^a+(1-t)^a),\quad t^2=-z^2
\]
where \(t\) here is a formal auxiliary letter. The products \(h_j h_{L-j}\) for \(1\le j\le L/2\) are linearly independent over \(\mathbf F_3\): for \(L\ge4\) the first has order two at zero, the others at least four. With \(n=L-4,\ a=j-2\) the rest reduce to \(B_a B_{n-a}\), which upon dividing out \((1+t)^n/4\) and putting \(y=(1-t)/(1+t)\) become
\[
 (1+y^a)(1+y^{n-a}),\quad 0\le a\le n/2.
\]
Each positive \(a\) has a unique inner monomial \(y^a\) (coefficient two if \(a=n/2\)), and \(a=0\) is nonzero. Cases \(L=2,3\) are immediate. The recovered paired counts are between zero and two, so reduction modulo three loses nothing; a central gap yields a single indicator.

### Scope and examples

The two distinct spines \(1122221121\) and \(1112212221\) in degree-minus-one notation have the same entire pair-distance distribution, but distinct contact vectors \((1,1,2,2,1,1)\) and \((1,2,1,1,2,1)\). The contact signature **does not** complete the variance method: the spines \(11222111121\) and \(11121112221\) have identical distances and identical contact vector \((1,1,2,1,1)\), but unequal proper four-color polynomials.

Replay: dec14-caterpillar-binary.py, Python 3.10+, assertions enabled. Exact variance, contact, and alphabet checks are sanity checks only, not the proof.
