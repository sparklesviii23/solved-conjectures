# Allowing either endpoint phase in the two-phase theorem

Extension of dec14-caterpillar-duophase.md and dec14-caterpillar-duoinverse.md; notation and dependencies as there. Partial theorem for Bingham et al., arXiv:2610.31785v1, Conjecture 6.1.

**Theorem.** Write a binary caterpillar as the pendant counts 0 or 1 on its canonical nonleaf spine. Its two extremal runs are occupied. Delete either such run if it consists of a single site. Suppose r runs remain, \(r\ge2\), and every remaining run has length at least \(\exp(Cr^2)\) for a sufficiently large absolute C. Then \(F=P(q,1)\) distinguishes the caterpillar among **all caterpillars**, without imposing anything on its rival. The deleted sites are part of the tree and included in F. Equivalently all maximal runs have independently arbitrary large lengths except that each of the two end runs may instead be a singleton. The cap types need not agree.

## 1. Projected-word rigidity

Use the energy argument, folding and two independent choices P,D from duophase §§1–2. On the target each end is now either the singleton \(E_0(1)\) with the first long phase bare, or \(E_1(\varnothing)\) with the first long phase occupied. Interior transitions have empty word as before. We show that for **every possible folded factor**, the order grade
\[
           G=o_{DP}+o_{PD}+15o_{PP}+\tfrac13o_{DD}
\]
is nonpositive. The target has total grade zero. Its singleton end has orders \(o_{PP},o_{DP},o_{PD},o_{DD}=-1/4,5,-9/4,3\), using \(E_0(1)=z_0\lambda_0/\lambda_1\); the other end type has all orders zero. For interiors of length at most two the result and equality cases are already in duophase §§2–3.

For any longer interior or an end of length at least two, \(o_{PP}\le0\). In fact at a vertex with e leaves the PP costs for colors 0 and 1 are e and 1. The two alternating color paths have average bulk cost exactly the PP order of the charge \(C(W)\). Each endpoint adjacent to a projected mode has weight \(z_s v_s\), whose orders at colors 0,1 average to zero for either s. Positivity of all terms on PP proves the bound. The same estimates apply to a singleton end using its two color choices.

For an end we have \(o_{DP}+o_{PD}=o_{PP}+o_{DD}\), since the numerator depends on only one phase and the denominator separates. Thus ends of length at least two have strictly negative grade by DD negativity in duophase §2. For a singleton end with letter \(e=s+a\) where \(a\ge1\), the PP order is \(1/4-e/2\) when \(s=0\) and \(1/2-e/2\) when \(s=1\), by the PP row for \(l_s\). Unless \(s=0,e=1\), this is at most \(-1/2\), while DD is at most two. This proves strict negativity for every disallowed end.

For a longer interior remove the two extreme letters as in duophase §2. In each of the four branch choices the order is the minimum cost of a proper path on the remaining \(k\ge1\) sites, with endpoint multipliers \(K u_{s,a}\) and \(K u_{t,b}\), plus a separable prefactor order. Here \(s+a,t+b\) are the removed letters. The table of orders for either endpoint multiplier is
\[
\begin{array}{c|c|c}
       &P&D\\\hline
 s=0,\ a>0 &(1/2,\min(a,3/2),1/2,1/2)&(1,0,0,0)\\
 s=1,\ a>0 &(0,1,0,0)&(1,0,0,0)\\
 s=1,\ a=-1 &(0,-1,-1,-1)&(1,-1,-1,-1)
\end{array}
\]
by the leading terms of \(l_s\) and duophase (1). There is no cancellation: endpoint color 3 is never minimal since color 2 at that endpoint is strictly better, and color 1 is also strictly better if color 2 conflicts with the neighbor. When \(k=1\) color 2 works simultaneously for both multipliers. With color 3 excluded at endpoints all minimizing paths have the same leading sign.

In each row the difference D minus P has oscillation at most two over the colors. Thus
\[
                  o_{DP}+o_{PD}-o_{PP}-o_{DD}\le2 .
\]
Indeed, compare DP to PP using a PP minimizing path, and PD to DD using a DD minimizing path, changing the phase-0 branch only. If both endpoint matrices have the same phase, the entire difference is zero, so this reasoning is needed only for distinct phases. Finally \(o_{DD}\le-2\), by the alternating 1,2 cost \(-3k+\lfloor3k/2\rfloor\) in duophase §2. Hence \(G\le2-8/3<0\) for these interiors.

The surviving factors are now precisely those permitted before, with either choice of end. The total DD order determines the number of singleton ends. Cancel the matching end multiset. As in duophase §3 the PP order first fixes the number of empty transitions, then the DD magnitude, PP magnitude and DP order exclude the three residual interiors. Thus both words have the same number of long phases and the same end types (up to reversal). Duophase §4 gives the grouped inverse problem with the end factors adjusted as below, since its proof used only bounded fixed endpoint matrices and common charges.

## 2. Inverse with mixed ends

Work in the centered, scaled setup of duoinverse. Call the end types H and V for horizontal and vertical first steps. H has a separate singleton site and projection ratio \(L_i/L_+\sim\eta_H\,\mathrm i\sqrt{C_i/12}\,z\) with \(\eta_H=-1/3\) by duoinverse (3). For V use \(L_i=\langle{\bf1},\psi_{1,i}\rangle=\sqrt{\lambda_{1,i}\mu_{1,i}}/\lambda_{1,i}\), giving \(\eta_V=-2\).

First suppose there is one end of each type, and orient each word with H on the left. The signed turn sum and duoinverse (5) still hold: each leading negative-end coefficient is multiplied by a fixed constant depending on the end type, **not the mode**. At order four in the two-negative comparison (6) is also unchanged once the directions are fixed: all changes to endpoint corrections multiply fixed leading terms. We spell out how to fix directions, since the two first steps are now opposite.

The signed sums \(s_u^++s_u^-\) determine aggregate horizontal counts starting with one. Let \(f(j)\) denote the difference of horizontal indicators as in duoinverse, so \(f(1)=1,\ f(T)=-1,\ x_u=f(u)-f(u+1)\). Suppose b is the first discrepancy between the two candidates in the ordered steps just after b. Thus \(x_b\ne x'_b\), and \(b\le T/2\) since both orientations are being read. If there is any nonzero \(x_h\) for \(0<h<b\), the triple \(h,b-h,T-b\) contradicts (5) as before. Otherwise both words have constant steps on each orientation through b. At b the only ambiguous choice preserving the aggregate would be **both** orientations turning versus neither. The case \(2b=T\) forces both to turn, since the two initial runs already reach the middle and their directions are opposite. For \(2b<T\), name the word with both turns first, so \(x_b=2,\ x'_b=0\). Then (5) at \(b,b,T-2b\) forces \(x_{2b}=2\). Meanwhile at \(b,j,T-b-j\) for \(0<j<b\) it forces \(x_{b+j}=0\). Thus \(f(2b)=-1\) and \(f(2b+1)=-3\), impossible.

With directions known, suppose b is the first nonzero \(\delta_b=s_b\Delta X_b\). By duoinverse (6) both signed cuts are present, all prior true segment lengths on each orientation agree, and \(|\Delta X_b^+|=|\Delta X_b^-|\ne0\). The positive/negative convolution (11) holds with constant coefficients \(\eta_H,\eta_V\) in P,Q respectively, by the calculation above. At b the only differing terms in (11) have one endpoint, so
\[
  6\,|(-3)^{Z_b^+}-(-3)^{Z_b^{\prime+}}|
       =|(-3)^{Z_b^-}-(-3)^{Z_b^{\prime-}}|.
\]
Removing powers of three gives \(2|1-(-3)^k|=|1-(-3)^l|\), where \(k,l\) are the two absolute changes in Z. Each is the absolute slope change divided by the slope \(1\) or \(2/3\) on the segment just completed. Thus they are equal or in ratio \(2:3\) or \(3:2\). None works: the only increasing case is \(k=2j,l=3j\), and \(3^{3j}-1>2(3^{2j}+1)\) for \(j\ge1\). There is no such b, and the slope sums in order finish the reconstruction.

## 3. Both ends V

All of duoinverse §§1–5 applies unchanged apart from a common multiplier in the leading endpoint coefficient and starting both step words vertically. The argument for duoinverse (8) uses a common endpoint factor for the two orientations, and the ratios between negative modes remain \(\sqrt{C_j/C_i}\). In §6 simply use \(\eta=-2\) instead of \(-1/3\) for both constants in (11). Thus the only point to check is the contradiction in (15) with the factor \(1/3\) replaced by 2.

Keep the notation of duoinverse §§5–6 and write \(i,j,k,l=Z_e^+,Z_e^-,Z_e^{\prime+},Z_e^{\prime-}\). Then \(i+j=k+l\). Put \(U=|i-k|,\ V=|i-l|\), both nonzero by (13),(14). Let \(R,S\) be as in (12). Keeping the signs before taking absolute values in (15) gives
\[
 -2s_e \big((-3)^i+(-3)^j-(-3)^k-(-3)^l\big)
 =s_a s_b\big((-3)^{Z_a^+}-(-3)^{Z_a^-}\big)
            \big((-3)^{Z_b^+}-(-3)^{Z_b^-}\big).
\]
In fact \(i-k=-y_b/2\) by the derivation of (13) and \(1/t_b-1/t_{\rm next}=-s_b/2\); also \(i-l=y_a/(s_e t_e)\) by (14). Thus the signs of the largest terms on each side are respectively
\[
             \operatorname{sign}(y_a y_b)(-1)^{m+U+V},\qquad
             \operatorname{sign}(y_a y_b)(-1)^{m'+R+S},
\]
where \(m=\min(i,j,k,l)\) and \(m'\) is the sum of the smaller Z values at a and at b. These are the signs of the sides themselves by the factorizations into two differences of powers. The exact 3-adic orders give \(m=m'\), hence \(U+V\equiv R+S\bmod2\).

Removing powers of 3 now gives
\[
     2|1-(-3)^U|\,|1-(-3)^V|
       = |1-(-3)^R|\,|1-(-3)^S|.
\]
The bounds \(8/9\le |1-(-3)^d|/3^d\le4/3\) show the sums of exponents differ by at most one. By parity they are equal. Unless \(R=S=1\), the normalized right side is at most \((4/3)(28/27)<2(8/9)^2\), a contradiction; if \(R=S=1\) then \(U=V=1\) is also impossible. This finishes the last end case.
