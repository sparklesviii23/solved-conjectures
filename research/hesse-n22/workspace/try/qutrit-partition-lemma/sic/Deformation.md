# Hesse loses visibility under an arbitrarily small phase change

Take the nine cyclic shifts of \((0,1,-e^{it}\omega^z)/\sqrt2\), where \(z=0,1,2\) and \(\omega=e^{2\pi i/3}\). Hesse is \(t=0\). Every frame in the path is tight and equiangular. The traceless matrix witness \(W_i=P_i-I/3\) alone proves that Hesse is **not a local minimum of the fixed determinant-law threshold** on this path.

For an equiangular triple with ray column matrix \(X\), Gram determinant \(d\) and Gram matrix \(G\), the exact basis score for the three positive witnesses \(P_i\) is
\[
h(d)=s(d)^2/3,\qquad s(d)^3-6s(d)=8\sqrt d,\qquad \sqrt6\le s(d)\le3.
\]
Indeed one can rephase the Gram matrix to be circulant. The diagonal of its square root is constant \(\gamma=\operatorname{tr}\sqrt G/3\). The polar basis attains \(3\gamma^2\). Conversely \(H=\gamma(XX^*)^{1/2}\) dominates each \(P_i\), by the rank-one domination test on the span of \(X\). Its trace is \(3\gamma^2\). This argument allows singular triples by polar completion or restriction to the support. The singular values of \(X\) have squared sum 3, pairwise products of their squares summing to \(9/4\), and product \(\sqrt d\). Squaring the second elementary symmetric function of the singular values yields the cubic above.

For a partition \(\pi\), put \(w_\pi=\prod_{T\in\pi}d_T\). The visibility is bounded above by
\[
 U(t)=\frac{\sum_\pi w_\pi\sum_{T\in\pi}h(d_T)}{6\sum_\pi w_\pi}-\frac12 .
\]
The factor six is the slope of the target score in conditional trace-one units. At Hesse, \(U(0)\) equals the exact Hesse threshold.

Triples from one row have determinant zero, and two-row triples have \(d_*=3/8\). One ray from each row gives \(d_k=(1-\cos(3t+2\pi k/3))/4\), where \(k\) is the sum of the three phase indices modulo three. Thus \(d_0=9t^2/8+O(t^4)\), and \(d_{1,2}=d_*\pm(3\sqrt3/8)t-9t^2/16+O(t^3)\). The score on a newly opening triple is \(2+O(|t|)\), and its partition weight is already \(O(t^2)\). For the quadratic coefficient it suffices to use the value 2 there. The helper expands the smooth scores at \(d_*\) by implicit differentiation of the displayed cubic. Reflection of the phase indices gives \(U(t)=U(-t)\). Exact interval arithmetic on the 280 products proves
\[
 U(t)=U(0)+b t^2+O(|t|^3),\qquad -0.11<b<-0.08.
\]
Every sufficiently small nonzero \(t\) therefore gives a strictly smaller fixed-law threshold.

The same mechanism rules out a Hesse floor for **every power \(0<\alpha<1\)**. Among the 280 partitions, 168 use three triples already positive at \(t=0\), and 81 use exactly one opening triple and two positive ones. Three use three opening triples, and the rest have an identically zero factor. In the 168 smooth terms, linear changes cancel by reflection. Put \(h_*=h(3/8)>2\). An opening triple has \(d_0/(3/8)=3t^2+O(t^4)\) and loses \(h_*-2+O(|t|)\) in score. Thus
\[
 U_\alpha(t)-v_H=
 -\frac{81}{6\cdot168}\,3^\alpha(h_*-2)|t|^{2\alpha}
 +o(|t|^{2\alpha}).
\]
Its strictly negative leading coefficient settles all these powers by one count. The \(\alpha=1\) expansion above is needed because the smooth terms then contribute at the same order.

## A simple single witness below Hesse

The plus-sign SIC (\(t=\pi\)) gives three dependent triples, 18 with determinant \(1/8\), 54 with \(3/8\), and nine with \(1/2\). Directly summing the same scalar formula gives \(U(\pi)<0.790710\). This example involves only Gram determinants and a cubic root per triple.

A neighboring frame has **Gaussian-rational projectors and a Gaussian-rational separating witness**. Its nine rays are cyclic shifts of \((0,1,r)\), with \(r=p/q,u+iv,u-iv\), normalized projectively. Here \(p=1000048,\ q=1000047\). Choose \(a=-1122473827167,\ b=1319326550912\), so \(a^2+b^2=p^4+p^2q^2+q^4\). Rotate \((a,b)\) by the rational unit-circle point associated with half-angle tangent \(-12000436/10^7\), obtaining \((a',b')\). Set \(u=(a'-p^2-q^2)/(pq)\), \(v=b'/(pq)\). This ensures that the three off-diagonal entries sum to zero; cyclic shifts equalize the diagonal. The verifier checks tightness, purity and every entry using rationals. Its pure-projector witness gives \(v_{\rm det}<0.79073\).

## Two-sided intervals on that identical rational frame

| Weights | Certified interval |
|---|---:|
| Square root | \([0.78191,0.78193)\) |
| Determinant | \([0.79070,0.79072)\) |
| Square | \([0.80083,0.80085)\) |
| Adaptive | \([0.80575,0.80578)\) |

The upper certificates use exact inequalities \(H_T+d_{iT}I\succeq W_i\). To certify the lower bounds, round two conditional triple effects preserving their unit traces and define the third by subtraction from the identity. Verify all principal minors. Scale this simulator by \(a<1\) and reserve \((1-a)I/3\) in each slot. The remaining traceless label errors sum to zero. On a spanning tree send each subtree error along its parent edge \(ij\), distributed across all triples containing \(i,j\) in proportion to \(m_T\). The normalized correction for an edge is the subtree error divided by \(c_{ij}=\sum_{T\supset\{i,j\}}m_T\). There is a tree with every \(c_{ij}\ge1/20\). A triple contains at most two tree edges. The verifier shows twice the sum of eight error norms divided by this conductance lower bound fits inside the reserved white margin. In particular the repair preserves the prescribed partition law. Square-root weight enclosures use integer square roots.

[Scalar certificate](verify_sic.py) · [Rational frame and four interval checks](verify_rational.py) · [Encoded primals and duals](rational.json.gz)
