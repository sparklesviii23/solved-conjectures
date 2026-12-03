# How many Hesse rays can certify all complementary costs?

Let \(P_i\) be the nine qutrit Hesse projectors, \(Q_i=I-P_i\), \(t=(1+4\cos(\pi/9))/6\) and \(\alpha=(1-v)/3\). A support \(J\) passes at \(v\) if some mixture of genuine labeled bases, using only labels in \(J\), has effects \(F_i\) satisfying
\[
 Q_iF_iQ_i\preceq\alpha\operatorname{tr}(F_i)Q_i.
\]
This certifies every complementary cost on these rays simultaneously, including after adding arbitrarily many other rays. The matched basis for an individual cost can depend on that cost. Let \(s_k\) be the largest passing visibility using at most \(k\) of the nine Hesse rays. The bounds here concern support in the certificate for this specific frame.

| Number of allowed Hesse rays | Certified result |
|---|---|
| 3 | \(s_3<5/8\), even allowing arbitrary POVM effects on the three labels |
| 4 | \(0.781\le s_4<0.782\). Four actual bases suffice for the lower bound on every four-point affine cap. |
| 5 | \(0.790\le s_5<0.792\). Nine actual bases suffice on 72 of the five-point supports. |
| 6 | \(s_6=t\). Exactly 72 of the 84 six-point supports work at equality, each with a positive mixture of 17 bases. The other 12 fail. |

In particular an all-cost method using five or fewer rays per frame fails on Hesse at every visibility at least 0.792. At 0.70 and 0.75 the smallest successful Hesse support has four rays. At 0.790 it has five. At 0.792 and at the exact threshold it has six. This still permits an individual cost tuple to have a single passing basis at all these levels.

## General positive tests

For any three independent unit ray columns \(V\), let the largest and smallest singular values be \(h,l\), with \(G=V^*V\). The polar basis has assigned amplitude \((\sqrt G)_{ii}\). The chord of the square root on \([l^2,h^2]\), together with \(G_{ii}=1\), yields
\[
 (\sqrt G)_{ii}\ge (1+hl)/(h+l).
\]
For one reported rank-one column the compression operator norm equals its leakage, \(1-|\langle u_i,\psi_i\rangle|^2\). Consequently the triple suffices whenever \((1+hl)^2\ge(1-\alpha)(h+l)^2\). A simpler sufficient condition is \((h-l)/(h+l)\le\sqrt\alpha\).

There is also an immediately testable restriction on frame weights. Suppose \(\sum c_iP_i=I\) and three weights sum to \(2+\mu>2\). On the three selected weighted columns let \(B=V\operatorname{diag}(\sqrt{c_i})\). The unselected positive effects have trace \(1-\mu\), so \(\mu I\preceq B^*B\preceq I\). Its polar basis has amplitude at least \((c_i+\sqrt\mu)/(\sqrt{c_i}(1+\sqrt\mu))\), by the same chord bound. Minimizing over \(c_i\) bounds the leakage by \(((1-\sqrt\mu)/(1+\sqrt\mu))^2\). An uncovered physical frame must have its three largest weights summing to less than \(2+((1-\sqrt\alpha)/(1+\sqrt\alpha))^2\). Both tests apply in arbitrary complex direction and preserve the outcome labels.

One can test an individual triple sharply even when the polar sufficient condition is inconclusive. Its largest attainable minimum assigned amplitude is
\[
 \max_{U\in U(3)}\min_i|\langle u_i,\psi_i\rangle|
 =\min_{p\ge0,\,\sum p_i=1}\|V\operatorname{diag}(p)\|_*.
\]
Column phases make assigned amplitudes real and nonnegative. The variational characterization of the nuclear norm then gives the upper bound for every fixed \(p\). For the reverse, minimize the right side with all \(p_i\ge\epsilon>0\) and take the polar factor of the weighted column matrix. The gradient coordinates are its real assigned amplitudes, each between 0 and 1. At a minimizing weight all coordinates with \(p_i>\epsilon\) have the common gradient \(m\), and all others have gradient at least \(m\). Euler's identity shows \(m\ge(\|V\operatorname{diag}(p)\|_*-3\epsilon)/(1-3\epsilon)\). Take a compact subsequential limit of the unitaries as \(\epsilon\downarrow0\). Dependent triples follow by continuous approximation. This test is for one assigned basis.

## Certification at Hesse equality

The archived Hesse support theorem states that the 72 independent triples each give a unique attaining basis up to ordering and column phases, namely their polar basis. All other strategies score strictly less against \((P_i)\). Write \(b=1+2t\) for this maximum. The compression inequality implies \(\operatorname{tr}(P_iF_i)\ge(1-2\alpha)\operatorname{tr}F_i\). Summing and using \(\sum_i\operatorname{tr}F_i=3\) gives total score at least \(b\) at \(v=t\). Thus every positive-weight atom attains the support and every used compression is exactly scalar on its two-dimensional complement. [Attaining bases](../../variational/Local-curvature.md)

Label the rays \(Z^bX^a(0,1,-1)/\sqrt2\) by \(3a+b\), with indices modulo 3. The independent triples are the noncollinear triples in this affine plane. For each such triple \(S\), write \(B_{S,i}\) for its polar column projector and zero for an unused label. At equality the remaining feasibility problem is linear:
\[
 \lambda_S\ge0,\quad\sum_S\lambda_S=1,\qquad
 \sum_S\lambda_S\left(Q_iB_{S,i}Q_i-\tfrac12\operatorname{tr}(Q_iB_{S,i})Q_i\right)=0.
\]
Conversely any solution suffices. Every nonzero polar column has fidelity \(b/3\) to its assigned ray, so the scalar compression of each mixture is exactly \(\alpha\operatorname{tr}(F_i)Q_i\).

All entries of that linear system, up to one shared positive multiple, belong to \(\mathbb Z[x,\omega]\), where \(x\) is the root in \((3,4)\) of \(x^3-9x-9=0\), and \(\omega^2+\omega+1=0\). To construct them, write \(V_0\) for the unnormalized ray matrix, \(G_0=V_0^*V_0\), \(G=G_0/2\). The elementary symmetric functions of \(G\) are \(3,9/4,3/8\). If \(s=\operatorname{tr}\sqrt G\), then the elementary symmetric functions of \(\sqrt G\) are \(s,p=(s^2-3)/2,d=\sqrt6/4\). From \(p^2=9/4+2ds\) follows \(s=\sqrt6\,x/3\). Cayley–Hamilton gives \(G^{-1/2}=(G+pI)(sG+dI)^{-1}\). Hence the columns of
\[
 V_0[3G_0+(2x^2-9)I]\,\operatorname{adj}(2xG_0+3I)
\]
are common scalar multiples of the polar columns. The verifier checks that all squared norms agree, including across triples.

Reducing at \(109\), \(x\mapsto13\), \(\omega\mapsto45\) proves full column rank on every five-point support and on the 12 six-point supports whose complements are affine lines. A nonzero modular minor certifies a nonzero characteristic-zero minor. The defining cubic is irreducible by the rational root test, and the chosen cubic field is real, so adjoining \(\omega\) has degree two. On the representative six-point support complementary to \((0,1,3)\), group the 17 candidate triples into five orbits of sizes 3, 6, 6, 1, 1. Four integral rows give a kernel vector by cofactors. Exact arithmetic checks strict positivity in the real embedding and all traceless equations on every one of the 72 complementary noncollinear cases after transport. Normalizing the positive weights finishes the construction.

## Certificates at rational visibilities

At lower visibilities, label orbits can be reduced under the affine group of \(\mathbb F_3^2\). Weyl translations act transitively on the labels. The Fourier matrix fixes the fiducial ray, acting on displacements by a quarter-turn. The diagonal chirp \(\operatorname{diag}(\omega^{j^2})\) fixes the fiducial ray and acts by the shear \((a,b)\mapsto(a,b+2a)\). Together these generate the special linear part. Complex conjugation fixes the fiducial and reverses the sign of \(b\), supplying the remaining linear maps. All tests below are invariant under these unitaries and antiunitaries.

For a noncollinear triple the verifier constructs three costs \(A_i=Q_iB_iQ_i\) and a common \(Y\), with \(B_i\succ0\), \(\operatorname{tr}Y>0\), and \(A_i-\operatorname{tr}(A_i)I/8\succ Y\). Therefore all assignments and even all normalized positive effects on these labels violate the compression test at 5/8. For a dependent triple its common orthogonal line projector is a cost for all three labels, giving total cost 1 on any normalized tuple and allowed cost \(1-v\).

For the four- and five-ray upper bounds the verifier checks all constant, ordered binary, and distinct ternary assignments on each inequivalent support. Constants fail since \(v\operatorname{tr}A_i>0\). For a double label \(a\) and single label \(b\), the least cost is \(\operatorname{tr}A_a+\lambda_{\min}(A_b-A_a)\). For each distinct assignment \(S\) a Hermitian \(Y_S\) and scalars \(t_{Si}\) satisfy \(A_i-Y_S-t_{Si}I\succ0\) and \(\operatorname{tr}Y_S+\sum_{i\in S}t_{Si}>\alpha\sum_{i\in S}\operatorname{tr}A_i\). The same costs apply to all assignments on that support. Each omitted support is a unitary or antiunitary image of an explicitly checked representative. The costs may change with the chosen support, so these upper bounds do not yield a separator for all nine labels.

For the lower bounds, rational Eisenstein columns generate complete orthonormal bases by exact projection and normalization of their projectors. The four-cap uses the four distinct triples once at equal weight. The five-point support uses nine triples at positive rational weights. Hermitian principal minors certify the strict compression inequalities. The tabulated bounds on \(s_k\) only require one successful support per lower bound and coverage of all supports per upper bound. [Arithmetic verifier](verify_ladder.py) · [Certificate data](subset-certificates.json)

## Independent ray perturbations

For a trace-normalized used effect \(N\), put \(Q=I-P\), \(\|QNQ\|\le a\), \(\|QNP\|\le g\). If \(\|P'-P\|\le r\), every unit vector orthogonal to \(P'\) has its component on \(P\) bounded by \(r\). Its \(N\)-expectation is at most \(a+2gr+r^2\). The four-cap certificate verifies \(a<(1-0.781)/3\) and \(g<0.227\). Hence the same four bases cover any frame containing four such rays perturbed independently by operator distance 0.0215 at 0.75, or 0.052 at 0.70. All other labels are arbitrary.

On the full nine-ray Hesse simulator \(F_i=(tP_i+(1-t)I/3)/3\). The exact leakage increase on replacing \(P_i\) by \(P'_i\) is \(t\|P_i-P'_i\|^2\) after normalization by \(\operatorname{tr}F_i\). Consequently each of nine rays may move independently by up to \(\sqrt{(t-v)/(3t)}\), exceeding 0.134 at 0.75 and 0.197 at 0.70. The [global qutrit certificate](../fixedframe/paircover/Pair-cover.md) covers all physical supports at 0.70. Global coverage at 0.75 and at the exact Hesse threshold remains open.

Run `python3 -ISB verify_ladder.py` with the JSON beside it. No third-party Python packages are used.
