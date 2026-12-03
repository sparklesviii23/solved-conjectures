# Transferring the unrestricted qutrit simulator to physical ququart contacts

Let \(\sum_i p_iP_i=I_4/4\), \(A_iP_i=0\), \(A_i\succeq0\), \(s_i=\operatorname{tr}A_i\), and normalize \(\sum p_i s_i=1\). Put \(x_{ij}=\operatorname{tr}(P_iP_j)\), \(a_{ij}=\operatorname{tr}(A_iP_j)\), \(m=\min s_i\), and \(\alpha=(1-v)/4\). The contact reduction permits at most 16 positive ray probabilities. A labeled projective strategy passes if its expected sum of \(\alpha s_a-\operatorname{tr}(A_aQ)\) is nonnegative. A zero trace passes by a constant report.

The small-minimum argument and sixteen overlapping rational profiles establish **unrestricted projective simulability of every finite complex four-dimensional POVM at visibility 3/5**. The verifier checks the entire physical interval of normalized minimum traces, including its endpoints. The conjectured four-dimensional flagged-Hesse threshold remains open.

Run `python3 -ISB verify_transfer.pyz` from any directory, using the full path to the archive. Its replay includes the unrestricted qutrit 7/10 proof, the four-dimensional raw-simulator polynomial checks, every pair profile and the exact minimum-trace interval union.

## Pivoting at \(v=3/5\)

Plant ray \(i\) and report its label. On \(Q_i=I-P_i\) run the unrestricted qutrit simulator at \(w=7/10\) for the compressed POVM \(4p_jQ_iP_jQ_i\). The three simulated effects are indexed by the original labels and can be realized on an orthonormal basis of the complementary three-space. Its depolarizing identity term has coefficient \(b=(1-w)/3=1/10\). Complementarity yields \(\operatorname{tr}(A_jQ_iP_jQ_i)=x_{ij}a_{ji}\). The combined four-column surplus is
\[
 G_i=\alpha s_i+4\sum_jp_j\{(\alpha-b)(1-x_{ij})s_j+
                    [b-(w+b)x_{ij}]a_{ji}\}.
\]
At \(v=3/5\) every pivot whose \(\sum_jp_j(8x_{ij}-1)a_{ji}\le s_i/4\) passes. In particular every frame with \(\max_{i\ne j}x_{ij}\le1/4\) passes at \(3/5\) for arbitrary complementary costs. Indeed the weighted mean of the pivot surpluses is \(K(1-\rho)-v\), where \(K=(1+2w)/3=4/5\) and \(\rho=4\sum_{i,j}p_i p_j x_{ij}a_{ji}\). Tightness gives \(\sum_{i,j}p_i p_j a_{ji}=1/4\), and \(a_{ii}=0\).

## Small minimum trace

Choose two proposed rays with probability proportional to \(p_i p_j(1-x_{ij})\). Give their plane's two polar-orthogonalized columns to the proposed labels. Assign both axes perpendicular to their plane to a least-trace label. The pair marginals equal \(p\). The mean plane projector is \(I_4/2\), by summing
\[
 (1-x)P_{\rm span}=P_i+P_j-P_iP_j-P_jP_i
\]
over independent proposals and dividing by \(3/4\). The expected surplus is \(2\alpha-vm/2\) minus the two matched-column costs. Put \(y_{ij}=(a_{ij}+a_{ji})/(s_i+s_j)\). The latter cost equals \((8/3)\sum_{i\ne j}p_i p_j(s_i+s_j)y_{ij}\ell(x_{ij})/2\), where \(\ell(x)=(1-\sqrt{1-x})/2\).

If all binary assignments fail then for \(B_i=A_i-\alpha s_iI\), \(\|B_i-B_j\|_1<v(s_i+s_j)\), by choosing the negative spectral subspace of their difference. Hölder's inequality against \(P_j-P_i\) gives \(y_{ij}\le v\sqrt{1-x_{ij}}\), and positivity gives \(y_{ij}\le1-x_{ij}\). The unnormalized off-diagonal moments of \(x,y\) are precisely \(1/4-S,1/4\) with \(S=\sum_i p_i^2s_i\). Binary failure gives \(s_i\in[m,7m]\) at \(v=3/5\). Cauchy–Schwarz gives \((1+\sqrt7 m)^2\le S\sum_i(s_i+\sqrt7m)^2/s_i\le16Sm(1+\sqrt7)^2\). It follows that \(S\ge4\sqrt7/[16(1+\sqrt7)^2]\). On the entire pair domain \(\ell(x)y\le(23/200)x+(7/500)y\), verified as two univariate rational polynomials after putting \(t=\sqrt{1-x}\). These bounds give positive surplus for \(m\le43/100\) at \(3/5\).

## Pair certificates for the normalized minimum

Use the projective ternary simulator and oriented repeated-draw matrices of [the adaptive spare-label proof](../Universal-spare.md). Write \(w_0\) for its raw four-dimensional visibility, \(g=9\kappa/8\), \(h_*\) for the all-identical mass scalar and \(k=1/3-\alpha\). The trace for a singleton label on a repeated draw is \(3h+\ell\); that of the other label is \(9h-\ell\). Deletion of the complete repeated branch gains
\[
 H_{ij}=s_i U+s_j V+Y a_{ij}+X a_{ji},\qquad
 U=\ell-\alpha(3h+\ell),\ V=3h-\ell-\alpha(9h-\ell),
\]
where \(Y=(d_a-\ell)/(1-x)\), \(X=(\ell-d_2)/(1-x)\), including their polynomial continuations at \(x=1\). On the off-kernel coordinate \(d_a=(1-x)d_0+xd_2-2x(1-x)o_{02}\). These quantities are computed by restricting the original matrix polynomials to two rays. Their defining expressions have degree at most three before division, verified by the displayed formulas for the original matrix. The net surplus after deleting repeated draws is at least
\[
 w_0-v+3vh_*\sum_i p_i^3 s_i+
 3\sum_{i<j}p_i p_j(p_jH_{ij}+p_iH_{ji})+g\Gamma .
\]
The saved-spare gain obeys \(\Gamma\ge v(1-m)/4\), and also \(\Gamma\ge3k\sum_i p_i^2(s_i-1)+\sum_i p_i^2\sum_jp_j a_{ji}\). The second inequality drops a nonnegative conditional-deficit term from the adaptive spare-label proof. Choose nonnegative \(\beta,\eta\) with sum at most one to combine these two bounds.

Under simultaneous failure, one may add any nonnegative multiple \(\gamma\) of \(1-v/K-\rho\), and each of the terms \(p_i\lambda_i G_i\) with \(\lambda_i\ge0\), to a claimed positive lower bound for the resulting surplus. At \(v\le3/5\), omitting the positive term involving \(\alpha-b\) in the latter only lowers the score. After collecting the cross terms for an unordered pair and dividing by \(3p_i p_j\), the verifier bounds them below by
\[
 A_i+A_j+(B_i+B_j)x+C_i a_{ij}/s_i+C_j a_{ji}/s_j+D_i s_j+D_j s_i .
\]
Here \(A,B,C,D,\lambda\) interpolate bilinearly on a grid in \((p,s)\). The exact off-diagonal row sums of \(1,x,a_{ij}/s_i,s_j\) are \(1-p_i,1/4-p_i,1/4,1-p_i s_i\).

At the vertices the pair variables \(y=a_{ij}/s_i,z=a_{ji}/s_j\) are nonnegative, at most \(1-x\), and at most the binary-test caps computed over adjacent cells. Optional profiles use \(sy+tz\le(s+t)v\sqrt{1-x}\) with \(s=s_i,t=s_j\). If \(r\) is a lower bound on \(\min(s/t,t/s)\), this implies \(y+z\le(1+r)v(41/25-x)/(8/5)+(1-r)(1-x)\). Indeed \((41/25-x)/(8/5)\) majorizes \(\sqrt{1-x}\) by tangency at \(\sqrt{1-x}=4/5\). When this tangent times \(v\) exceeds \(1-x\), the displayed cap follows directly from the individual bounds. The verifier enumerates all vertices of this polygon as affine functions of \(x\), restricts them to the exact intervals where they are feasible, then proves the resulting cubics by rational Bernstein subdivision. At fixed \(x,y,z\) the pair inequality is separately affine in the two labels' probability and trace coordinates.

The per-label surplus uses the exact row sums, the normalization \(\sum p_i s_i=\sum p_i=1\), and the contact count at most 16. The certificate subtracts \(\nu p_i(s_i-1)+\mu(1-16p_i)\) with \(\mu\le0\), so a positive row sum after subtraction proves a positive physical surplus. Row polynomials have degree at most three in \(p\) and two in \(s\). The verifier checks their tensor Bernstein coefficients over each closed cell. It also checks the full binary-test domain \((1-v)/[v(3-4p)]\le s\le(1+3v)/(1-v+4vp)\), \(ps+(1-p)m\le1\), and \(16p_i p_j x\le (1-4p_i)(1-4p_j)\).

## Conditional reporting on the spare line

In a determinant-weighted triple draw with unit spare line \(Q\), select its first proposed label \(i\). Its marginal is \(p_i\), and \(\mathbb E[Q\mid i]=(I-P_i)/3\). A report \(j\) therefore has conditional expected cost \(ks_j-a_{ji}/3\). Choose \(j\ne i\) with probability \(4p_j x_{ij}\), where tightness makes their sum \(1-4p_i\). In the remaining probability \(4p_i\), use either an independent original label or a fixed cheapest report \(b\). Subtracting either expected cost from the original \(v/4\) gives the exact savings
\[
 \Gamma_{\rm original}=\frac{\rho-1/4}{3}
       +4k\sum_i p_i^2(s_i-1)+\frac43\sum_i p_i^2t_i ,
 \quad t_i=\sum_jp_j a_{ji},
\]
\[
 \Gamma_{\rm cheapest}=\frac{\rho-1/4}{3}
       +4k\sum_i p_i^2(s_i-m)+\frac43\sum_i p_i^2 a_{bi}.
\]
For example, the sum of \(4p_i p_jx_{ij}s_j\) over distinct labels is \(1-4\sum_i p_i^2s_i\). These strategies coexist with the complete deletion of repeated draws because the determinant vanishes on every repeated draw. Profiles marked `direct` or `cheap` use their respective lower bound for \(\Gamma\) at weight \(\eta\) and the fixed cheapest unconditional report at weight \(\beta\).

On a closed band \(m_l\le m\le m_h\), put \(\tau=1/16\). The cheapest label obeys \(\sum_i p_i a_{bi}=m/4\) and \(0\le a_{bi}\le(1-3\alpha)m_h-\alpha s_i\). Hence
\[
 \sum_i p_i^2 a_{bi}\ge \tau m_l/4
    -\sum_i p_i(\tau-p_i)_+[(1-3\alpha)m_h-\alpha s_i].
\]
The verifier tests that \(\tau\) lies at a probability-grid boundary before using the resulting piecewise cubic.

Some profiles use the sharper oriented binary-test cap. Give one column to \(j\) and all its perpendicular columns to \(i\). Failure for every such column requires \(\lambda_{\max}(A_i-A_j)\le K=(1-3\alpha)s_i-\alpha s_j\). Compress to the two-ray span. The trace of this compression is \((a_{ij}-a_{ji})/(1-x)\), its determinant equals \(-a_{ij}a_{ji}/(1-x)\), and positivity of \(KI-(A_i-A_j)\) on that span gives
\[
 a_{ij}\le K-xK^2/(K+a_{ji}).
\]
The right side increases in both arguments on their nonnegative domain. Adjacent-cell upper bounds on \(K/s_i\) and \(a_{ji}/s_i\) turn this into an affine cap in \(x\). Parallel or zero cases follow directly or by continuity. These caps add straight sides to the same polygon checked by the standalone verifier.

The optional subset of profiles with positive \(\omega\) use another conditional inequality. With \(z_i=\mathbb E[\bar h(Q)-\min_a h_a(Q)\mid i]\), every label gives \(3z_i+t_i\ge 3k(1-s_j)+a_{ji}\). Apply the same probabilities \(4p_jx_{ij}\) in the conditional bound, and fill the remaining \(4p_i\) with \(3z_i+t_i\ge t_i\). In the inequality \(\Gamma\ge3k\sum p_i^2(s_i-1)+\sum p_i^2(3z_i+t_i)\), this replaces a fraction \(\omega\) of the simple \(t_i\) lower bound. The affine underestimate \(4p_i^2\ge p_i/2-1/64\) preserves separate affinity of the pair coefficients. If \(\omega=0\), the earlier spare inequality suffices.
