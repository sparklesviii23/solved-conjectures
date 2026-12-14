# One dissenting bipartition sign in the contact alphabet

A partial reconstruction theorem for Bingham et al., Conjecture 6.1, arXiv:2610.31785v1. Work within the class of caterpillars with at least two nonleaf-spine sites, at most one leaf attached to each, and spacings between successive leaf-bearing sites in \(\{1,b\}\), b any fixed even integer at least two. Let r count b's and s count 1's.

**Theorem.** If \(r\ge2\), the bipartition imbalance (absolute difference of class orders) is \(r-2\), and **either s is odd or r is even**, the full invariant \(P_T(q,t)\) determines the tree up to reversal within this class. There is no size bound and no constraint on the arrangement or sizes of any of the short runs apart from the stated imbalance and parity. The companion alternating.md covers absolute imbalance r with no parity condition. The theorem here leaves the case r odd and s even, and lower imbalances, open.

The proof uses the four-color scalar at two points, a primitive cube root and minus one. It does not use individual three-color palettes. The replay is a check on exact identities, not a finite verification substitute for the proof.

## 1. Necessary local obstruction

Use the notation of dec14-caterpillar-runs.md §1 and the first formulas of §2; **not** the run restriction. The nonleaf-spine length in edges \(M=br+s\) and the number of marks \(L=r+s+1\) are known, hence r and s. We know the multiset union of the one-based long-gap labels \(U_j,V_j\) read from the two ends (\(0\le j<r\)), by dec14-caterpillar-binary.md §2. In particular \(V_j=L-U_{r-1-j}\). Put
\[
 E_j=(-1)^{U_j-j-1},\quad E_j^*=(-1)^{V_j-j-1}=\epsilon E_{r-1-j},\quad
 \epsilon=(-1)^s.
\]
Each mark cancels its pendant leaf in the bipartition imbalance, and the odd number \(b-1\) of unmarked sites in the j-th long contributes the sign of its first one, at distance \(U_j+(b-1)j\) from the first mark. Thus the absolute imbalance is \(\lvert\sum E_j\rvert\), determined by the two-color terms. We may assume \(r\ge3\): indeed a nonisomorphic collision would have an aligned first asymmetric gap, then a first swap k with both ends having used a common **positive** number a of longs before k (runs.md). The first k positions from the two ends are disjoint, so \(r\ge 2a+1\).

Suppose there is such a collision. Each tree has a majority sign \(\tau\) among its \(E_j\), with exactly one exceptional index l. We will prove in §2 that the multisets \(\{E_j,E_j^*\}\) agree for every j. We record the consequence.

Let i be the first discrepancy of the unordered cumulative positions, necessarily after k. Immediately before i the two wings have used A and B long gaps, \(A<B\), in either tree. At i one tree puts a long on the near wing with A earlier longs, the other on the farther wing. The latter uses w shorts on its nearer wing starting at i before its next long, so w is positive. In the two rank-A label pairs there is one common label before i: indeed the number of rank-A labels through any index \(j<i\) is the number of wings having used at least \(A+1\) longs through j. The remaining label is i on one tree, \(i+w\) on the other. The common rank-A parity pair therefore makes w even.

In fact **both endpoints must begin with a long, and \(B-A=1\)**. To verify this implication carefully put \(c=b-1,\ D=c(B-A)\), \(A_j=1+\cdots+z^{j-1}\). By (3) in runs.md we have, through degree c,
\[
 U=A_u-z^c,\quad V=A_v-z^c,\quad
 W=A_w-z^c-[D=c]z^c,\quad P'=(1+z-z^{g+1})/(1-z),
\]
where u,v are positive short lengths and g is the initial short length on the primed wing. Here U,V without indices denote the local factors, not long labels. The first difference between UV and \(P'W\) through this range must be divisible by six. The linear terms are \([u\ge2]+[v\ge2]-2[c=1]\) and \(2+[g>0]-[c=1]-[D=1]\) respectively. Their discrepancy has magnitude less than six, hence is zero, giving \(g=0\) for either simultaneous orientation, and \(D=1\) if \(c=1\).

For \(c>1\), (4) of runs.md gives
\[
                 (1-z^u)(1-z^v)=1-z^w\bmod z^c .
\]
At least one of u,v is at least c. If \(w<c\) the other equals w, giving degree-c coefficient of UV at most \(w-2\) and at least \(w-3\), while \(P'W\) gives \(w-1-[D=c]\). If \(w\ge c\), then \(w>c\) since w is even and c odd; both u,v are at least c. The coefficients are \(c-1-[u=c]-[v=c]\) and \(c-[D=c]\). In both cases equality modulo six forces \(D=c\). This proves the implication with no parity assumptions on u,v themselves.

Because the two endpoints start with a long, \(E_0=E_0^*=1\). Now the first asymmetric spacing has at least one long already before it, so the prior balancing requires \(a\ge2\), and \(r\ge5\).

## 2. The cube-root test: the exceptional rank

Put \(\omega\) a primitive cube root. At \(q=\omega\) the four weights are \(x=(1,\omega,\omega^2,1)\), with sum one. As in cyclic.md write \(D_x=\operatorname{diag}(x),\, A_x=\mathbf1 x^\top-D_x,\ K_d=A_x^dD_x^{-1}\). The mark weights \(g_i=x_i(1-x_i)\) vanish at colors 0 and 3, leaving just 1 and 2. Write \(G=\operatorname{diag}(g_1,g_2)\) and \(T_d=K_d|_{1,2}\,G\). Then
\[
     F=P_T(\omega,1)=(g_1,g_2)T_{d_1}\cdots T_{d_{L-1}}\mathbf1 .
\]
In the ordered basis \(\mathbf1,T_1\mathbf1\) the initial column is \((1,0)^\top\), terminal row \((0,6)\), and
\[
 T=T_1=\begin{pmatrix}0&3\\1&0\end{pmatrix},\qquad
 2T_0=\begin{pmatrix}3&-3\\1&3\end{pmatrix},\qquad
 2T_2=\begin{pmatrix}3&21\\1&3\end{pmatrix},\qquad
 2T_3=\begin{pmatrix}12&6\\2&12\end{pmatrix}.
\]
These follow by direct multiplication; in particular \(T^2=3I\). The characteristic polynomial of \(A_x\) is \(z^4-2z-3\), so \(T_d=2T_{d-3}+3T_{d-4}\) for \(d\ge4\). In particular
\[
           Y=2T_b=\begin{pmatrix}A&3d\\e&A\end{pmatrix},\qquad
           Z=TYT^{-1}=\begin{pmatrix}A&3e\\d&A\end{pmatrix}
\]
with \(A,d,e>0,\ d\ne e\), and \(\det Y\ne0\). For positivity use the recurrence and the displayed starts (also \(2T_4\) has \(A,d,e=9,1,7\)). The first differences d minus e for indices 0 through 15 are
\[
 -2,0,6,0,-6,12,18,-12,6,72,30,-24,162,276,42,252;
\]
all subsequent ones are positive by the recurrence. For the determinant, in the original coordinates \(G\) is invertible modulo two in \(\mathbb Z[\omega]/(2)\) and \(A_x^4\equiv I\). Thus \(\det T_b\bmod2\) is the determinant for index 0 or 2, respectively 3 or \(-3\) reduced modulo two. Determinants are unchanged by the basis change in characteristic zero.

Move every T factor to the right. Since the number of shorts preceding rank j has parity \(E_j\), the resulting long factors are Y for positive sign and Z for negative. Apart from known factors, if the majority sign is positive, F is
\[
             (Y^l Z Y^{m-l})_{21}\quad(s\ {\rm even}),\qquad
             (Y^l Z Y^{m-l})_{22}\quad(s\ {\rm odd}),\qquad m=r-1 .
\]
Here and in the sequel matrix entries are indexed from 1. With negative majority swap Y,Z.

If s is even the majority is the same between aligned trees. Indeed \(E_0,E_0^*\) are already aligned from their labels before k. If equal they are the majority since they are different sites. Otherwise the sole exception lies at the first or last rank, and the common k-label belongs to rank a, internal on both sides. Its sign equals the majority on either tree, proving the assertion. Hence we can fix d,e, swapping their names globally if necessary. If s is odd, orient the two trees independently to have positive majority, possible by reversal.

To see the information supplied by these entries let \(\lambda=A+\sqrt{3de},\mu=A-\sqrt{3de},\ t=\mu/\lambda\). Thus \(0<|t|<1\). In \(Y^j=c_jI+d_j(Y-AI)\), we have
\[
                 c_j=(\lambda^j+\mu^j)/2,\qquad
                 d_j=(\lambda^j-\mu^j)/(2\sqrt{3de}).
\]
In the even case the varying part of the 21 entry is
\[
 d c_l c_{m-l}+3e^3d_ld_{m-l},
\]
up to terms independent of l. Thus after discarding a constant and dividing by \(\lambda^m\), the varying contribution is
\((d-e^2/d)(t^l+t^{m-l})/4\). This determines \(\{l,m-l\}\), since equal values imply
\((t^l-t^{l'})(1-t^{m-l-l'})=0\).
In the odd case the varying part of the 22 entry is \(3d^2 c_l d_{m-l}+3e^2 d_l c_{m-l}\); hence it is affine with nonzero slope in \(t^l-t^{m-l}\). This determines l itself in the chosen orientation by the analogous identity with \(1+t^{m-l-l'}\). In either case each pair \(\{E_j,E_j^*\}\) agrees as asserted.

## 3. Completion

If s is odd, §1 forces both endpoints long. Thus \(E_0=1,E_{r-1}=-1\), so the sole exception is at one end. In the aligned comparisons the long labels at rank 1 agree on each wing before k since \(a\ge2\). Therefore the majority signs agree on the left wings, and agree on the right wings with the opposite sign. The k-label changes wings at the same rank a, which is internal on both sides. It cannot have opposite signs. This rules out the odd-s case.

Now s and r are even. At \(q=-1\) the four-color scalar gives the alternating sum \(\sum_{j=0}^{r-1}(-1)^jU_j\). In detail, use the letter word of odd.md §1: a mark contributes B before the A at its own site, and an unmarked site contributes just A, including a final A for normalization. The output at minus one is \(-4(-3)^N\), where N counts even A positions excluding the final letter, since every step toggles parity and every A landing in the constant state earns a factor \(-3\). So we know the count of even B positions. In a run of h shorts after j longs there are \(h+1\) B's, all in even positions exactly when j is odd, since each b gap switches parity and each short preserves it. With r even this count is exactly
\[
                 \sum_{j\ {\rm odd}}(U_j-U_{j-1})
                         =-\sum_j(-1)^j U_j .
\]

The corresponding sum for V is the same, since \(V_j=L-U_{r-1-j}\). Write \(x=U_l\) for the exceptional label. Since \(L=r+s+1\) is odd, the exceptional label on the other wing is \(L-x\). For all regular labels we have \((-1)^j=-\tau(-1)^{U_j}\), with the sign reversed at the exceptional one, and likewise for V. Therefore
\[
       \sum_j(-1)^j(U_j+V_j)
       =-\tau\!\!\sum_{p\ \mathrm{in\ the\ multiset\ union}}\!\!(-1)^p p
                 +2\tau(-1)^x(2x-L).
\]
All terms except x are fixed. This determines \(\{x,L-x\}\) by absolute value. At the first unordered conflict i of §1 there is exactly one long among the two wings on each tree, i.e. exactly one occurrence in the common label union. It is exceptional on both trees or neither. Thus \((-1)^{i-A-1}=(-1)^{i-B-1}\), contrary to \(B-A=1\). This proves the theorem.

## 4. Replay

The companion dec14-caterpillar-nearalt.py recomputes the four-color transfers over Eisenstein integers for every even b between 2 and 200 on the isolated long and short-long-short probes. It then checks the full scalar formulas on 21,020 words (4,272, 2,988, 8,192, 5,568 grouped by twice s parity plus r parity) with r=3…8, s=0…7, b=2,4,6,8, and the stated one-exception imbalance, including the r odd and s even case for the cube-root identity alone.
