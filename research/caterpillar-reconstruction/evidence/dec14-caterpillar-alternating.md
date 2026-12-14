# Alternating long-gap positions in the binary spacing problem

A further partial theorem on Bingham et al., Conjecture 6.1 (arXiv:2610.31785v1), independent of the root-of-unity argument in dec14-caterpillar-cyclic.md.

**Theorem.** Both caterpillars have zero or one pendant leaf at each site of their nonleaf spine, at least two pendant-bearing sites (marks), and all spacings between successive marks lie in \(\{1,b\}\), for a fixed even integer \(b\ge2\). Suppose that on the first tree every two consecutive occurrences of b have an even number of 1s between them. Then equal \(P_T(q,t)\) implies isomorphism. The two outside runs of 1s have arbitrary lengths and parities; internal runs may be zero and have no upper bound. The rival need not satisfy any parity hypothesis.

1. Put \(c=b-1\) and let r count long spacings b. This count is known from L, the number of marks, and M, the number of spine edges, since \(M=L-1+cr\). If \(r=0\) there is no ambiguity. Let \(U_j\) be the one-based position of the \((j+1)\)-st long spacing in the sequence of all spacings (\(0\le j<r\)), and \(V_j\) similarly from the other end. Each mark and its pendant leaf cancel in the bipartition difference. Each long spacing leaves c bare sites, an odd number, with their first at physical distance \(U_j+cj\) from the starting endpoint. Thus the absolute bipartition difference is
\[
                        \left|\sum_j(-1)^{U_j+j}\right|.
\]
It is determined by the two-color terms of \(P_T\) (for instance their least q exponent gives the smaller class size). The hypothesis means the positions \(U_j\) alternate in parity, or equivalently the displayed quantity equals r. This forces the same property on the rival, and the V lists alternate as well.

2. Assume a nonisomorphic collision and use the notation of dec14-caterpillar-runs.md §1 and the beginning of §2, without the run bound. In particular j is the first asymmetric spacing index, k the first ordered swap after alignment, i the first unordered position conflict. Immediately before k both wings have the same **positive** number a of earlier long spacings, since a prior asymmetry was balanced. The first labels \(U_0,V_0\) are therefore already aligned separately across both words. At k the long spacing appears on opposite wings of the two words, at the same rank a. Since all four label lists alternate in parity and their initial labels match across words, it follows that **all four lists have the same label parity at every rank**.

Hence the earlier short-start lengths \(u,v\) in (3) of runs.md are even: at either k or j both wings had the same number of longs before that index, and the difference of the two next long labels is the length of the short run that starts on the other wing. A following long exists since both wings of either tree use r longs. At i let the nearer, more distant wings have A and B earlier long spacings, \(A<B\). Their separation is \(D=c(B-A)\). One tree receives its rank-A long at i, the other on its nearer wing at \(i+w\), so w is even too. Moreover i is rank B on the other tree's more distant wing. Equality of the label parities forces **\(B-A\) even**.

3. The variance trade in runs.md gives the opposite. In detail, for \(A_m=1+z+\cdots+z^{m-1}\), its factors through degree c are
\[
       U=A_u-z^c,\quad V=A_v-z^c,\quad
       W=A_w-z^c-[D=c]z^c,\quad P'=(1+z-z^{g+1})/(1-z).
\]
The first nonzero coefficient of \(UV-P'W\) through degree c, if any, must be divisible by six. The linear coefficient of UV is \(2-2[c=1]\); that of \(P'W\) is \(2+[g>0]-[c=1]-[D=1]\). Thus \(g=0\), and if \(c=1\) we already have \(D=c\), impossible.

For \(c>1\), (4) from runs.md gives, literally modulo \(z^c\),
\[
                    (1-z^u)(1-z^v)=1-z^w .
\]
At least one of u,v is at least c (otherwise two negative terms versus at most one), say v. Since u,v,w are even and c odd, \(v\ge c+1\), and \(\min(c+1,u)=\min(c+1,w)\). The degree-c coefficients of UV and \(P'W\) are respectively
\[
             \min(c+1,u)-2,\qquad \min(c+1,w)-1-[D=c].
\]
Therefore \(D=c\), contradicting the evenness of \(B-A\). This proves the theorem.

**Local consequence.** The same proof shows that in *any* nonisomorphic comparison with even b, if \(u,v,w\) are even then both trees start with long spacings at both ends and the two cumulative long counts just before the first unordered conflict differ by precisely one. Indeed, for the endpoint conclusion alone even w suffices: the displayed linear coefficient of UV can then only decrease, while that of \(P'W\) is already at least the displayed upper bound. This applies after reversing both words too.
