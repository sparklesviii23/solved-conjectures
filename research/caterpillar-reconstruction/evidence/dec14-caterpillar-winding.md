# Resolving sparse clusters by winding at the negative real palette

Partial theorem for Bingham et al., arXiv:2610.31785v1, Conjecture 6.1. The result concerns binary caterpillars, where every site of the nonleaf spine \(0,\ldots,M\) has one pendant leaf except for r internal bare sites (defects). As usual the two spine endpoints are occupied. The distances here are physical spine distances, not ordinal labels.

**Theorem.** There is an absolute C such that, if all spacings between consecutive members of (left end, defects, right end) of a binary tree are at least \(C(r+1)\), then the full polynomial \(P(q,t)\) distinguishes it from **any subcubic caterpillar**, without spacing assumptions on the rival. There is no upper bound on spacings or on r. This gives the one-sided subcubic version of dec14-caterpillar-dual.md. The separate dec14-caterpillar-dark.md covers arbitrary degrees of the rival, with a stronger spacing hypothesis.

The actual new lemma is a local multiplicity identity: it applies even with many short spacings in both words. Its estimates are uniform in r. No inference from finite examples is needed.

## 1. Winding lemma

Fix a large integer K. Suppose there are no three defects of span less than K, and the distance to a defect from either end is at least \(K/3\). Put \(q=-\exp z\). For every half-integer \(D\in\mathbb Z+1/2\) with \(D_0\le D\le K/4\), where \(D_0\) is an absolute constant, the number of zeros with multiplicity of \(P(-\exp z,1)\) in \(|z|<3^{-D/2}\) is exactly
\[
          r-2\#\{j:\text{the jth and (j+1)st defects have distance }<D\}.              \tag{1}
\]
There are no zeros on the circle.

Use the centered palette \(x_i=(-1)^i\exp((i-3/2)z)\) for \(i=0,1,2,3\); the omitted common scale is nonzero. Write \(S=\sum x_i,\ B=\operatorname{diag}(S-x_i),\ C=B^{-1},\ g_i=x_i(S-x_i),\ G=\operatorname{diag}g,\ T=(\mathbf1\mathbf1^\top-I)G\). As in dual.md §1 the scalar is
\[
            g^\top T^{d_1} C T^{d_2}\cdots C T^{d_{r+1}}\mathbf1 ,
\]
where the d's include both terminal spacings. At zero \(G=-I,\ C=-\operatorname{diag}((-1)^i)\) and T has a simple eigenvalue \(-3\) and a threefold eigenvalue 1. Near zero let \(\lambda\) be the analytic simple branch and put
\[
 v_i=1/(\lambda+g_i),\quad \mu=(v^\top Gv)^{-1},\quad l=\mu v^\top G,\quad
 \Pi=vl,\quad A=T/\lambda,\quad R=A-\Pi .
\]
Then \(g^\top v=1,\ lv=1,\ l\mathbf1=\mu\), and \(A^d=\Pi+R^d\) for \(d\ge1\). At zero \(\Pi=\mathbf1\mathbf1^\top/4\) and \(R=-(I-\Pi)/3\). Thus throughout a sufficiently small fixed disk we may assume \(\|R\|\le .34\) in Euclidean operator norm. All other matrices and vectors above are analytic and bounded there, and \(\lambda,\mu\) stay bounded away from zero.

A singleton defect has normalized amplitude \(H=l C v\). We have
\[
                        H(z)=z+O(z^2).
\]
To see this, write \(\epsilon_i=(-1)^i,\ \gamma_i=i-3/2\). At zero \(g_i'=-2\epsilon_i-2\gamma_i,\ C'_{ii}=2+\epsilon_i\gamma_i\). The weight \(p_i=\mu g_i/(\lambda+g_i)^2\) has \(p_i(0)=1/4,\ p_i'(0)/p_i(0)=-g_i'(0)/2\), by logarithmic differentiation, \(\sum p_i=1\) and \(\sum g_i'=0\). Thus \(H'(0)\) is the mean of \(2+\epsilon_i\gamma_i+\epsilon_i g_i'/2\), namely 1.

Group together every pair of defects separated by \(d<K/3\). These pairs are disjoint by hypothesis. A pair has normalized amplitude
\[
       H_d=l C A^d C v=H^2+l C R^d C v.
\]
The last term at zero is \((-1/3)^d\), since \(C(0)\mathbf1\) is perpendicular to \(\mathbf1\) and \(C(0)^2=I\). On the circle of radius \(\rho=3^{-D/2}\) we have, uniformly in d,
\[
       H_d=z^2+(-1/3)^d+o(1)\max(\rho^2,3^{-d})                    \tag{2}
\]
as \(D_0\) tends to infinity. In fact for \(d\le 2D\), telescope the d powers using \(\|R(z)-R(0)\|=O(\rho)\): the error in the last term is \(O((d+1)\rho e^{O(d\rho)}3^{-d})\). For \(d>2D\) use \(O(.34^d)=o(\rho^2)\).

Because D is half-integral, the two main terms of (2) differ in magnitude by a factor at least \(\sqrt3\). By Rouché's theorem a pair contributes zero zeros inside when \(d<D\), and two when \(d>D\); each singleton contributes one. On the circle every cluster matrix \(U=C\) or \(U=C A^d C\) is uniformly bounded, with
\[
                      |l U v|\ge c\rho^m,\qquad
        m=1\text{ or }2\text{ according to cluster size},
\]
for some absolute \(c>0\).

It remains to show these zero counts add without a loss depending on r. Divide the scalar by \(\lambda^M\); replace each power \(A^g\) **between** clusters or between a cluster and an end by \(\Pi+sR^g\), \(0\le s\le1\). The internal power in a pair is left intact. If the clusters on the two sides have sizes m and h (size zero denotes an end), then
\[
                       .34^g=o(\rho^{m+h}).                          \tag{3}
\]
Indeed g is at least \(K/3\). If one of two actual clusters is a pair, then \(g\ge2K/3\) by the no-three hypothesis. These bounds suffice since \(D\le K/4\), using \(.34^{1/3}<3^{-1/4}\).

Work from right to left. On arrival at a cluster of size m the current column has form \(a(v+\eta)\) with \(a\ne0,\ l\eta=0,\ \|\eta\|\le c_0\rho^m\) for a fixed sufficiently small \(c_0>0\). Initially this follows from \(l\mathbf1=\mu\) and (3). After multiplication by U the scalar \(l U(v+\eta)\) has modulus at least \(c\rho^m/2\), choosing \(c_0\) small using the uniform norm bounds. Thus after the next long power, the new transverse error is at most \(O(.34^g/\rho^m)=o(\rho^h)\) by (3). This proves the same bound for the next cluster. At the left end the final scalar is nonzero by \(g^\top v=1\) (here g denotes the palette vector). With no defects and \(M\ge1\) the same assertion follows directly from \(g^\top\Pi\mathbf1=\mu\) and \(R^M\mathbf1=O(\rho)\) uniformly since \(R(0)\mathbf1=0\). No number of induction steps enters these bounds.

The homotopy therefore never crosses zero on the circle. By the argument principle the zero count is that at \(s=0\), namely the count for \(\mu\prod_U(lUv)\). This proves (1).

## 2. Reconstruction

By dec14-caterpillar-binary.md §1 any subcubic rival with a degree-three spine end is already excluded. For binary rivals the values M, r, and \(L=M+1-r\) agree (dec14-caterpillar-five.md §1). By binary.md §2 the polynomial gives the **multiset union from both ends** of the ordinal labels i between consecutive occupied sites i and \(i+1\) with a nonempty bare gap. For \(r=0\) there is nothing to prove. Otherwise take K to be the target minimum spacing. Since all target defects are isolated, the multiset has size \(2r\), and the rival's defects are also isolated. A defect with ordinal label i and j prior defects from that end has physical position \(i+j\). Thus the nearest defect to either end is at least K on the rival, since the smallest label among both wings is that common minimum terminal distance. On each target wing successive labels differ by at least \(K-1\). Among any three consecutive rival defects the three labels therefore span at least \(K-1\) by the pigeonhole principle, so the defects span at least \(K+1\).

Apply (1) to both words at the largest half-integer \(D\le K/4\). The target has r zeros there. So does the rival, and consequently no rival spacing is below D. For large K, \(D\ge K/5\). Choosing the theorem's C sufficiently large gives the linear separation required for both words by dual.md, and hence isomorphism.

Only the four-color scalar is needed for the winding count and the ordinal-label argument. The reconstruction step in dual.md and the subcubic endpoint exclusion use the full invariant. This is not a proof for arbitrary caterpillars.
