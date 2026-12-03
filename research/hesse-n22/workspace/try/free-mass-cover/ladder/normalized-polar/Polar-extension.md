# Every qutrit POVM is projectively simulable at visibility 0.702

Seven rational profiles cover the normalized minimum-cost interval \([363/1000,11/20]\) at \(v=351/500\). Three profiles at 0.705 cover \([11/20,1]\). Each passing assignment also passes at a smaller visibility because its allowed cost increases. A two-column simulator covers its lower tail. The proof applies to any finite number of reported outcomes and to arbitrary effect ranks through the noisy-Helstrom contact reduction in the [pair-potential theorem](../../fixedframe/paircover/Pair-cover.md). The exact Hesse threshold and unrestricted visibility 0.75 remain open.

## The row inequality

Write \(P_i\) for the contact rays, \(A_i\succeq0\) for complementary costs, \(s_i=\operatorname{tr}A_i\), and \(p_i>0\) for normalized physical weights. They satisfy \(A_i P_i=0\), \(\sum p_iP_i=I/3\), \(\sum p_i s_i=1\). There are at most nine contacts. Define \(m=\min s_i\), \(\alpha=(1-v)/3\), and \(B_i=A_i-\alpha s_i I\).

If every binary assignment fails, minimizing its cost over spectral projectors gives \(\|B_i-B_j\|_1<v(s_i+s_j)\). For distinct labels let \(x=\operatorname{tr}(P_iP_j)\), \(a_{ij}=\operatorname{tr}(A_iP_j)\), and \(y=(a_{ij}+a_{ji})/(s_i+s_j)\). Testing against \(P_j-P_i\), of norm \(\sqrt{1-x}\), proves \(0\le y\le v\sqrt{1-x}\). Complementary positivity also gives \(y\le1-x\).

Use the ordered pair sampler \(\Pr(i,j)=3p_ip_j(1-x)/2\), assign its two polar columns to \(i,j\), and assign the normal line to a minimum-cost label. The combined mean cost of the plane columns is \(3\sum_{i\ne j}\omega_{ij}\ell(x)y\), where \(\omega_{ij}=p_ip_j(s_i+s_j)/2\) and \(\ell(x)=(1-\sqrt{1-x})/2\). The mean normal-line projector is \(I/3\), and the marginal planted-label weights are \(p_i\). [Polar sampling identities](../../recovery/Polar-pairs.md)

The verifier checks \(\ell(x)y\le b x+c y\) on the entire allowed interval. The expression is affine in \(y\). At zero it follows from \(b\ge0\). At the other endpoint set \(u=\sqrt{1-x}\). For \(u\le v\) the polynomial to verify is \(b+(c-b-1/2)u^2+u^3/2\). For \(u\ge v\) it is \(b+v(c-1/2)u+(v/2-b)u^2\). Here \(b=33/250\) and \(c=1561/100000\) at \(v=351/500\). The exact polynomial checks include both endpoints.

Tightness gives \(\sum\omega x=1/3-S\) and \(\sum\omega y=1/3\), where \(S=\sum p_i^2 s_i\). The expected surplus is therefore at least
\[
2\alpha-vm/3-b(1-3S)-c .
\]
In any band with upper endpoint \(m_h\), failure implies
\[
\sum_i p_i\bigl[s_i(b+c-3bp_i)-2\alpha+vm_h/3\bigr]>0 .
\]
Subtract a nonnegative multiple of this expression in the row certificate of the pair-potential theorem. The table's remaining exact checks, including the positivity of its STAR ternary kernel, are those of the parent theorem.

## The small-minimum interval

Binary failure also implies \(s_i\le Rm\), \(R=3/(1-v)-2\), by assigning the orthogonal complement of \(P_i\) to a minimum-trace label and \(P_i\) to \(i\). The resulting inequality is strict for different labels. For \(r=\sqrt R\), Cauchy–Schwarz and the endpoint values of the convex function \((s+mr)^2/s\) on \([m,Rm]\) give
\[
(1+mr)^2\le S\sum_i (s_i+mr)^2/s_i\le 9Sm(1+r)^2 .
\]
Thus \(S\ge4r/[9(1+r)^2]\). An integer square root supplies a rational upper enclosure for \(r>1\), which gives a lower bound on the displayed expression. At \(m=363/1000\) and \(v=351/500\) the resulting lower surplus is
\[
578509088752477/54007497260208375000>0 .
\]
Every smaller \(m\) inherits this lower bound. The seven middle-band endpoints at 0.702 are 0.363, 0.368, 0.380, 0.393, 0.411, 0.440, 0.480, and 0.550. The three 0.705 tables cover [0.550,0.600], [0.600,0.690], and [0.685,1].

At \(v=141/200=0.705\), the same construction also certifies \(m\le7/20\) or \(m\ge11/20\), with \(b=33/250\) and \(c=801/50000\). At 0.71 the analogous verified ranges are \(m\le 33/100\) and \(m\ge13/20\). The [conditional-pair theorem](../../recovery/conditional-pair/Conditional-pair.md) covers the full interval at 0.705. The [cost-ratio certificate](Cost-ratios.md) extends the 0.71 ranges using optimal plane assignments.

## An obstruction to the scalar pair-potential proof at 0.71

Four abstract labels have weight \(p=3/16\) and cost trace \(s=9/25\). Five have \(p=1/20\) and \(s=73/25\). A seven-atom rational pair distribution has the required mean overlap and mean directional cost in both label types. Its pointwise pair caps, Naimark overlap cap, binary row bounds and normalization all hold. At 0.71 its all-distinct surplus is strictly below −0.002 and the left side of the scalar polar failure cut equals \(36451/6000000>0\). Integrating any putative row/pair potentials against this distribution contradicts their required positive margin. Refining the scalar profile grids cannot certify visibility 0.71. Establishing a physical qutrit counterexample would additionally require a single common frame and complementary cost tuple on that frame. The calculation concerns the scalar relaxation. [Exact obstruction verifier](verify_pair_obstruction.py)

Run the [standalone verifier](verify_polar_extension.pyz) with `python3 -ISB verify_polar_extension.pyz`. Its inputs, polynomial arithmetic, proof notes and all numerical tables are included.
