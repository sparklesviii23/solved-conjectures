# Polar and low-secondary cost exclusions at visibility 3/4

For a qutrit contact tuple, let \(A_iP_i=0\), \(A_i\succeq0\), \(s_i=\operatorname{tr}A_i>0\), and \(\sum_i c_iP_i=I\). Write \(p_i=c_i/3\), normalize \(\sum_i p_i s_i=1\), and let \(m=\min_i s_i\). The eigenvalues of \(A_i/s_i\) are \(1-\epsilon_i,\epsilon_i,0\), and \(\alpha_i=1-2\epsilon_i\). An assigned basis passes at \(v\) if its total cost is at most \((1-v)/3\) times its sum of assigned traces. One may retain at most nine contact projectors. A zero cost passes by a constant report. [Contact reduction](../../directional-selection/Strict-counterexamples.md)

## Volume polar with unequal traces

Sample an independent triple \(S\) with probability \(\det(G_S)\prod_{i\in S}c_i\), using its weighted polar factor as a labeled basis. This probability sums to one by Cauchy–Binet. The inclusion probabilities for one label and for a pair are \(c_i\) and \(c_ic_j(1-x_{ij})\), respectively, with \(x_{ij}=\operatorname{tr}(P_iP_j)\). These follow by differentiating \(\det(I+\sum_i t_i c_iP_i)\) at zero. For positive squared column weights \(z_i\), put \(B=\operatorname{diag}(\sqrt z)G_S\operatorname{diag}(\sqrt z)\). Conditional on \(i\in S\), sample \(X\) from the spectral measure of \(B/z_i\) in coordinate \(i\). The conditional mean overlap amplitude is \(\mathbb E\sqrt X\). The conditional mean squared overlap is at least its square.

The conditional moments are \(\mathbb E X=1\), \(\mathbb E X^2=1+U_i\), and \(\mathbb E X^{-1}\le1+V_i\), where
\[
U_i=\sum_{j\ne i}c_j z_j x_{ij}(1-x_{ij})/z_i,\qquad V_i=2(1-c_i).
\]
The second moment follows from pair inclusion. For the inverse moment, the cofactor cancels the triple determinant in the probability. Enlarging the remaining sum to all pairs independent of the completing label gives the second elementary symmetric function of \(I-c_iP_i\), which is \(3-2c_i\).

The scalar interpolation lemma gives \((\mathbb E\sqrt X)^2\ge[1+(1/\sqrt{U_i}+1/\sqrt{V_i})^{-2}]^{-1}\). For completeness, the two-point law of mean one with the prescribed second and inverse moments has node product \(U_i/V_i\) and node sum \(1+U_i+U_i/V_i\). The cubic Hermite interpolant of \(x^{3/2}\) at the two positive nodes lies below \(x^{3/2}\), since the fourth derivative is positive. Its cubic coefficient is negative by the third divided difference, and its constant is nonpositive by the bound at zero. Division by \(x\) gives a lower bound on \(\sqrt x\) that averages at least as high as for the two-point law. On that law, with nodes \(l,h\), \(\sqrt X=(X+\sqrt{lh})/(\sqrt l+\sqrt h)\). If either moment parameter vanishes, \(X=1\) almost surely by strict convexity. [Interpolation lemma](../../Dual-weighted-polar.md)

For a support cap \(N\), trial isotropic visibility \(u\), \(q=(1+2u)/3\), choose
\[
g=\frac{1-a-3b}{N-1},\quad H(c)=1-(a+b)c,\quad
z(c)=10^{-5}+H(c)\left[\sqrt{q/(1-q)}-1/\sqrt{2(1-c)}\right]_+^2.
\]
Use a zero bracket at \(c=1\). The verifier covers \(c,x\in[0,1]\) in
\[
 c z(c)x(1-x)\le acx+bc+g.
\]
Maximizing the difference in \(x\) gives \(c[z(c)-a]_+^2/(4z(c))\). The function \(z\) is decreasing, and for fixed \(a>0\) the remaining factor is increasing in \(z\), so rational outward bounds on each interval suffice. Sum the inequality over \(j\ne i\) with \(c=c_j\) and \(x=x_{ij}\). The resulting inequality \(z_iU_i\le H(c_i)\) proves conditional squared overlap at least \(q\). The five rows below use the respective exact \(a,b\) from the verifier.

| Support cap \(N\) | Conditional isotropic visibility \(u\) | Trace-weighted mean anisotropy allowed at \(3/4\) |
| --- | --- | --- |
| 5 | \(329/400\) | \(29/71\) |
| 6 | \(797/1000\) | \(47/203\) |
| 7 | \(39/50\) | \(3/22\) |
| 8 | \(307/400\) | \(7/93\) |
| 9 | \(7577/10000\) | \(77/2423\) |

Indeed \(A_i\preceq s_i(1+\alpha_i)(I-P_i)/2\), and the score uses the exact \(c_i\) inclusion marginals. Thus the expected score is nonnegative whenever
\[
 (1-u)(1+\bar\alpha)\le 1-v,\qquad
 \bar\alpha=\frac{\sum_i c_is_i\alpha_i}{\sum_i c_is_i}.
\]
This allows independently varying traces, eigenvalues, and eigendirections. At nine contacts the previous \(757/1000\) weighted bound gave \(\bar\alpha\le7/243\).

## Simultaneous overlap and nearly isotropic subsets

The simultaneous overlap theorem selects one weighted triple with squared overlap at least \(q_N\) on all three selected labels. It suffices that every \(\alpha_i\le(u_N-v)/(1-u_N)\), where \(u_N=(3q_N-1)/2\). [Simultaneous overlap theorem](../../directional-selection/weights/Six-rays.md)

| Support cap \(N\) | \(q_N\) | Maximum anisotropy allowed at \(3/4\) |
| --- | --- | --- |
| 6 | \(8621/10000\) | \(863/4137\) |
| 7 | \(1277/1500\) | \(27/223\) |
| 8 | \(1267/1500\) | \(17/233\) |
| 9 | \(21/25\) | \(1/24\) |

The nine-label guarantee includes every tuple with \(\epsilon_i\ge23/48\) on all labels. The increased volume bounds give stronger tests for \(N\le8\) and tolerate heterogeneity.

Select a subset \(G\) with \(\alpha_i\le a\) and reweight its contacts nonnegatively. Set \(C=\sum_{i\in G}w_iP_i\succ0\), \(k=\lambda_{\min}(C)/\lambda_{\max}(C)\). The rays along \(C^{-1/2}\psi_i\) form a Parseval frame with weights \(w_i\|C^{-1/2}\psi_i\|^2\). For \(H=C^{-1/2}\) with extreme eigenvalues \(\ell,h\), the chord \(H^2\preceq(\ell+h)H-\ell h I\) gives squared overlap between \(\psi_i\) and \(H\psi_i/\|H\psi_i\|\) at least \(4\ell h/(\ell+h)^2\). Their projective angle has sine at most \(d=(1-\sqrt{k})/(1+\sqrt{k})\). By the triangle inequality for projective angles, the selected simultaneous triple for the whitened frame has true leakage at most \((\sqrt{1-q_N}+\sqrt{q_N}\,d)^2\) when \(d^2<q_N\). This follows by taking the sine of the summed maximal angles in \([0,\pi/2]\) and upper bounding the first cosine factor by one. The original assigned costs pass if
\[
 3(1+a)(\sqrt{1-q_N}+\sqrt{q_N}\,d)^2\le 2(1-v).
\]
At \(v=3/4\) this holds for isotropic subsets of size at most \(6,7,8,9\) having \(k\ge.87,.91,.95,.97\), respectively. For \(a=.02\) it holds at \((N,k)=(8,.97),(9,.99)\). Discarded labels may have arbitrary traces and spectra.

The equal-trace ordinary volume bound is \(11573/15000\) for isotropic costs. It allows \(\max_i\alpha_i\le323/3427\) at \(3/4\) for equal traces. More generally it passes whenever \((s_{\max}/\sum_i p_i s_i)(1+\max_i\alpha_i)\le3750/3427\), by the same averaging and the volume inclusion marginals. The sharp equal-trace isotropic theorem, using a selected basis, gives \(t_3=(1+4\cos(\pi/9))/6>793128/10^6\). Thus it suffices that \((s_{\max}/s_{\min})(1+\max_i\alpha_i)\le 1/[4(1-793128/10^6)]\). At equal traces this allows \(\max_i\alpha_i\le5391/25859\). [Ordinary volume bound](../../Dual-weighted-polar.md) · [Sharp isotropic theorem](../../global-door/Sharp-qutrit-isotropic.md)

## Low-secondary subsets

The pure-pole argument and its conditioned subset version apply when selected labels \(G\) have \(\epsilon_i\le e\). For these labels let \(Q_i\) be a top cost ray. Use any \(X_i\succeq0\) supported on \(Q_i^\perp\) with \(C=\sum_{i\in G}X_i\succ0\), and set \(k=\lambda_{\min}(C)/\lambda_{\max}(C)\). In particular, one may take \(X_i=w_iP_i\). [Pure-pole argument](../../directional-selection/anisotropy/Pure-pole.md) · [Conditioned subset version](../../directional-selection/anisotropy/Mixed-subframe.md)

The smallest-purity element of \(\operatorname{conv}\{Q_i:i\in G\}\) has purity \(t\le T(k)=(4+k^2/2)/(k+2)^2\). For \(t>1/2\), if \(r_j\) are its ordered eigenvalues, the inverse of its shift by \(-tI\) is nonpositive on every \(Q_i^\perp\) by the indefinite Cauchy–Schwarz inequality and hull optimality. Tracing against \(C\) gives \(k/(r_1-t)\le1/(t-r_2)+1/(t-r_3)\). At fixed \(t\) the implied upper bound on \(k\) is largest when \(r_1\) is largest, with \(r_2=r_3\). This rearranges to \(t\le T(k)\).

Try the binary plane strategies for cost rays at separation squared at least \(u(k)^2=32(1-T(k))/21\). With no such pair and with \(t>1/3\), a minimizing convex combination uses at most eight cost rays on an exposed hyperplane. Its active probabilities \(w_i\) have row sums \(1-t\) for the squared separations and thus \(w_i\le11/32\). The identity \(10\sum w_i^2-16\sum w_i^3-1=\sum(w_i-1/8)^2(6-16w_i)\) after zero padding gives a mean sum of pair separations of at least \(24(1-t)/7\) conditional on three distinct draws. The three-ray optimum passes at visibility \(\min(1,\sqrt{2(1-\operatorname{tr}\tau^2)})\), where \(\tau\) is their equal-weight average cost ray. The pure three-ray lemma applies the rank-one determinant identity to the optimal exclusion dual and optimizes over its two negative eigenvalues. Since \(2(1-\operatorname{tr}\tau^2)\) is \(4/9\) times the sum of separations, the chosen triple passes at \(u(k)\). At \(t=1/3\) independent draws already give \(\sqrt{8/9}>u(k)\).

Apply that selection with pure cost traces \(s_i(1-2\epsilon_i)\). The domination \(A_i\preceq s_i[(1-2\epsilon_i)Q_i+\epsilon_i I]\) gives the following sufficient visibility for the original costs.
\[
 v\le(1-2e)u(k)-e,\qquad u(k)=\frac4{\sqrt{21}}\frac{\sqrt{k(k+8)}}{k+2}.
\]
The traces on discarded labels and their eigendirections are unrestricted. For the whole frame take \(k=1\). At \(3/4\) the endpoint is
\[
 e_*=\frac{4/\sqrt{21}-3/4}{1+8/\sqrt{21}}\in(0.044749,0.044750).
\]

| \(k\) at least | \(e\) at most |
| --- | --- |
| \(0.57\) | \(0.0002\) |
| \(0.60\) | \(0.0049\) |
| \(0.70\) | \(0.0184\) |
| \(0.80\) | \(0.0290\) |
| \(0.90\) | \(0.0376\) |
| \(1\) | \(0.044749\) |

## What the scalar exclusions leave open

The whole-frame cutoffs leave a common-spectrum band \(e_*<\epsilon<23/48\). Mean anisotropy and the subset conditions can additionally pass particular tuples in that band. The band is physically populated throughout \(1/9\le m\le1\), for example by taking the nine Hesse rays with \(p_i=1/9\), traces \(m,(9-m)/8,\ldots,(9-m)/8\), and complementary normalized eigenvalues \(3/4,1/4\). This normalization respects \(m\le s_i\le10m\), the necessary trace-ratio restriction from binary failure at \(3/4\). The example demonstrates independence of the spectral and minimum-trace cuts.

On the equal-trace Hesse frame, choose every cost's anisotropy to be \(21/100\). This exceeds even the sharp equal-trace isotropic scalar cap, and \(\epsilon_i=79/200\) exceeds the low-secondary cap. The fixed distinct STAR score is the same as at isotropic costs. In its repeated-draw expansion the coefficients depend only on \(p_i=1/9\) and \(x_{ij}=1/4\), and \(\sum_j p_ja_{ij}=s_i/3\). Its visibility is \(286391707545531/389032572993674<3/4\). Every basis with a normal to two distinct Hesse rays has isotropic normalized cost at least \((3-\sqrt3)/4\). For the mixed costs this falls by at most the factor \(79/100\), still leaving it strictly above \(1/4\). This includes the exact plane optimum, arbitrary normal labeling, and every conditioning of the pair sampler. [Archived exact Hesse calculation](../../free-mass-cover/Result.md)

The genuine canonical volume polar passes this example. On Hesse, Weyl covariance reduces the conditional complementary leakage matrix to one label. The diagonal cube-root phase on the missing coordinate and the qutrit Fourier transform stabilize that label and permute the frame. The former has independent eigendirections on its complement, and the latter mixes them. The leakage matrix is therefore scalar. Its trace gives the canonical polar's visibility \(t_3\), so the same sampling passes arbitrary complementary Hesse costs. For the Weyl \((0,4,5)/\sqrt{41}\) frame, the archived \((.789553,.789560)\) result refers to the exact volume-sampled optimized ternary SDP with the binary fallback. [Weyl benchmark](../../PGM-door.md)

Joint failure for genuine weighted volume, optimized conditional pair, and STAR on general frames remains unresolved. These exclusions apply only to the specified contact classes.

## A geometric neighborhood of Hesse

Let \(R_j\) be the nine projectors of any unitarily rotated Hesse frame. Suppose for each \(j\) there is an available contact label \(a(j)\) with projector \(P_{a(j)}\), where labels may repeat. If
\[
 \max_j\left(1-\operatorname{tr}(P_{a(j)}R_j)\right)
 \le \frac{t_3-3/4}{3t_3},
\]
the costs pass at \(3/4\). A rational sufficient squared radius is \(599/33047\), using \(t_3>793128/10^6\). This includes projector operator distances at most \(0.1346\).

Use the fixed canonical Hesse basis mixture whose effect on reference label \(j\) is \(F_j=[t_3 R_j+(1-t_3)I/3]/3\), and replace each reported label \(j\) by \(a(j)\) in every basis. Since \(A_{a(j)}P_{a(j)}=0\) and \(A_{a(j)}\preceq s_{a(j)}(I-P_{a(j)})\), the contribution of \(F_j\) costs at most
\[
 \frac{s_{a(j)}}{3}\left[\frac{1-t_3}{3}
       +t_3\left(1-\operatorname{tr}(P_{a(j)}R_j)\right)\right].
\]
Also \(\operatorname{tr}(F_j)=1/3\), so the gate bounds the total cost by the required \(1/12\) times the total assigned trace. The proof uses only the existence of the nine label choices. The physical contact weights, the unused contacts, and all the cost spectra and traces can be arbitrary. [Canonical Hesse mixture](../../polar-repair/Polar-repair.md)

## Replay

Run from an empty directory.

    python3 -IS /absolute/path/to/verify_poles.pyz

The replay checks the rational endpoints, volume weight intervals, the equal-trace Bernstein spectral minorant, and the simultaneous overlap estimates on the three-dimensional overlap cube using outward integer arithmetic.
