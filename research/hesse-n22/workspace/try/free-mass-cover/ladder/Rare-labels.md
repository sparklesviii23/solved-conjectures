# A deletion test for unequal-weight qutrit contact frames at 0.70

Start with physical kernels \(\sum c_iP_i=I_3\) and choose any nonempty survivor set \(J\). Put \(R=\sum_{i\notin J}c_iP_i\), \(S=I-R\), \(t=\|R\|_{\rm op}\). Whiten the survivors by \(S^{-1/2}\), producing weights \(c'_i=c_i\operatorname{tr}(P_i S^{-1})\). Any row of the following table suffices to certify every cost on the original frame at visibility 0.70. Additional labels and their costs can be arbitrary.

| Simulator visibility on the survivors | Required interval for every \(c'_i/3\) | Generic transfer | Certified maximum \(t\) with collision cross blocks |
|---|---|---:|---:|
| 0.726 | [0.114, 0.140] | 0.057 | 0.246 |
| 0.730 | [0.120, 0.132] | 0.0659 | 0.277 |
| 0.733 | [0.123, 0.130] | 0.0724 | 0.294 |
| 0.740 | [0.136, 0.155] | 0.0876 | 0.307 |
| 0.746 | [0.140, 0.148] | 0.1006 | 0.338 |
| 0.762 | [0.162, 0.174] | 0.1349 | 0.376 |

The tests can be evaluated from the original coefficients alone by replacing the survivor interval \([L,U]\) with \(3L\le c_i\le 3U(1-t)\). Indeed \(I\preceq S^{-1}\preceq I/(1-t)\). Any unweighted-direction upper bound on \(t\) such as the sum of discarded weights is sufficient. For instance every nine-ray physical frame with one effect of trace 0.06 and the other effects each of trace 0.3675 passes independent of all overlaps and cost matrices. The eight-survivor 0.730 row verifies this since \(0.36\le0.3675\le0.396(1-0.06)\). Similarly any eight-ray frame with one weight 0.08 and seven others each of weight \(2.92/7\) passes using the 0.740 row. Each test includes intervals around such examples.

The [recovery argument](../recovery/Recovery.md) certifies the indicated survivor visibilities by checking rational polynomial minorants on the trace bands. Minimax gives a single projective mixture on the whitened rays whose trace-normalized used effects \(N\) have complementary operator norm at most \(a=(1-b)/3\). No bound on an off-diagonal block is assumed. For an old ray at sine distance at most \(r\) from the new ray, any unit vector in its orthogonal complement has component of length \(s\le r\) along the new ray. If \(z\) is the \(N\)-expectation on its normalized complementary component, then \(0\le z\le a\) and the expectation on the new ray is at most \(1-z\). Positivity bounds the complete expectation by \((\sqrt{(1-s^2)z}+s\sqrt{1-z})^2\). With \(A=1/10\) this is at most \(A\) provided
\[
 r\le\sqrt{A(1-a)}-\sqrt{a(1-A)} .
\]
In this range the bound increases with \(s,z\), as also follows by writing both as sines of angles. Whitening rotates each surviving ray by sine distance at most \((1-\sqrt{1-t})/(1+\sqrt{1-t})\) by the condition-number lemma. Consequently \(t\le4r/(1+r)^2\) suffices. The verifier checks all six survivor bands and this scalar comparison with rational arithmetic. It loads the previously archived recovery algebra from its standalone project bundle. [Verifier](verify_rare_labels.py)

## Sharper transfer using the actual projective mixture

The band proof certifies the fixed mixture retaining precisely the independent triple draws with three distinct labels. Denote its unnormalized effects by \(F_i\), with original raw visibility \(w\). The raw effect on label \(i\) was \(3p_iD_w(P_i)\). Subtracting the all-identical and two-equal draws controls its cross block explicitly.

Write \(P=P_i=uu^*\), \(Q=I-P\), and let \(G(P;Y,Y)\) denote the unique-label raw effect for a repeated draw. If \(Y=P_j\), \(x=\operatorname{tr}(PY)\), define real polynomials \(S(x),T(x)\) by \(QG(P;Y,Y)u=S(x)QYu\) and \(QG(Y;P,P)u=T(x)QYu\). In the archived Gram chart these equal \(d_0-d_2+(1-2x)o_{02}\) and \(o_{02}\). Inserting the raw ten coefficients directly gives, with \(U=(x-1/3)^2\), \(Z=2(x-1/3)/3\),
\[
 S(x)=\tfrac23[e-g-c+(2g-f)x]-2L-JZ-2KU,\qquad
 T(x)=\tfrac23(c+f-e-g)+2Lx+JU+2KZ .
\]
Here \(c,e,f,g,L,J,K\) are the archived simulator coefficients, independent of any frame weights. When the repeated label gets both slots, its effect is \(3h(x)I-G(Y;P,P)\). The cross block of the retained mixture is therefore
\[
 QF_i u/(3p_i)=-\sum_{j\ne i}p_j[p_j S(x_{ij})-p_i T(x_{ij})]Q P_j u.
\]
Since \(\sum_jp_jP_j=I/3\), subtracting any common constant from the bracket preserves this vector. For each band \([l,h]\), the verifier supplies a rational center \(C\) and bound \(M\) such that \((rS(x)-qT(x)-C)^2 x(1-x)<M^2\) throughout \(0\le x\le1\), \(q,r\in[l,h]\). It checks all four endpoint pairs with exact degree-six Bernstein polynomials.

The trace divided by \(3p_i\) equals \(1-3p_i^2h_* -3\sum_{j\ne i}p_j(p_j+2p_i)h(x_{ij})\). Because the quadratic in \(x\) defining \(h(x)\) is convex, it is bounded by its chord between zero and one and \(h_*=h(1)\). Tightness gives \(\sum_{j\ne i}p_jx_{ij}=1/3-p_i\). A common positive lower bound is
\[
 D=1-3h^2 h_* -9h[h(0)(1-l)+(h_*-h(0))(1/3-l)].
\]
The normalized cross-block norm is at most \(k=M(1-l)/D\). On the old complement the normalized effect already has operator norm at most \(a=(1-b)/3\). At sine displacement \(r\) its new complementary norm is at most \(a+(1-a)r^2+2kr\), by resolving the rotated vector into the original two blocks. Inserting \(r=(1-\sqrt{1-t})/(1+\sqrt{1-t})\) proves the last column.

In particular start with **any** eight-ray physical frame whose weights divided by three are in \([0.123,0.130]\). Choose any positive omitted operator \(R\) of norm at most 0.294. Multiply the eight frame columns by \((I-R)^{1/2}\), then adjoin any rank-one decomposition of \(R\). This yields unequal-weight physical contact tuples, for all omitted directions, at 0.70. It includes nine labels with a new effect of trace 0.279. The original interval-free weight test and all transformed tests retain the outcome labels.

## Reducing the residual with proportional labels

There is an additional exact band \(49/625\le p_i\le98/625\) at 0.70. Its upper endpoint is twice its lower endpoint \(L\). Whenever \(p_i\ge L\), split that physical weight into \(k=\lfloor p_i/L\rfloor\) equal proportional copies. Each resulting probability belongs to \([L,2L]\). The all-distinct-draw proof ranges over every positive label count, and distinct labels are permitted to have coincident kernel projectors. Retaining the common cost on all copies and merging their reports recovers the original labels. Thus any physical frame with **all positive effect traces at least \(147/625=0.2352\)** passes at 0.70, for arbitrary complex directions, larger traces and complementary costs.

The existence of a trace below 0.2352 does not force the remaining rays into any single survivor trace band. The [global normalized-cost certificate](../fixedframe/paircover/Pair-cover.md) covers the remaining frames at 0.70. The deletion tests alone give no general conclusion for those frames.
