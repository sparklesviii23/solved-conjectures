# Removing one ray from flagged Hesse

Two related frames give opposite answers to the fixed-frame coverage test. At the exact ququart threshold, every free-mass certificate for the ten flagged-Hesse rays uses all ten labels. After removing one SIC ray and whitening the other eight to restore a physical qutrit measurement, adjoining the original sharp flag gives a projectively simulable ququart measurement at **0.79145**. The true flagged-Hesse threshold is between 0.78233002283305 and 0.78233002283306.

## All ten labels are necessary at equality

Use the indexing, witness and exact constants of the threshold certificate. Write \(P_0,\ldots,P_8\) for the nine rays on the top three-space, \(P_f\) for the flag, \(Q_i=I_4-P_i\), \(v=t_4\), \(\alpha=(1-v)/4\) and \(u^2=1-3\alpha\). A free-mass certificate is a genuine projective mixture \(M\) satisfying \(Q_iM_iQ_i\preceq\alpha\operatorname{tr}(M_i)Q_i\) on every used label. For unused labels take \(M_i=0\).

The interior Hesse witness \(W\) at offset \(-17/25\) has a Helstrom dual \(Y\) with \(A_i=Y-D_v(W_i)\) positive definite on each complement and zero on each ray, as follows directly from the block eigenvalues in the threshold and ridge certificates. Since \(A_i-\alpha\operatorname{tr}(A_i)I=v(D_v^{-1}(Y)-W_i)\), the summed complementary cost surplus on \(M\) is \(v(\operatorname{tr}Y-\langle W,M\rangle)\). This is nonnegative by the exact projective ceiling and nonpositive by the proposed certificate. Every used basis therefore attains the Hesse support, and every complementary matrix inequality is an equality.

The only attaining label patterns at this offset consist of the flag and an independent triple \(S\). All other patterns have a strictly smaller bound in the threshold verifier. In particular the flag must be used. Write \(A=[\psi_i]_{i\in S}=L\operatorname{diag}(h,m,d)R^*\) and \(\Pi_j\) for the three left spectral projectors. The top blocks of the four labeled columns are uniquely determined up to column phases at the level of their projectors. For each useful label the kernel of the active upper dual gives the qutrit direction \(B_i=C\psi_i\), with
\[
 C=\Pi_h/h+\Pi_m/m+u\Pi_d/d.
\]
Indeed the kernel direction is proportional to \(L\operatorname{diag}(1/(hu),1/(mu),1/d)L^*\psi_i\). For the flag the kernel requires the smallest left eigendirection. The top block of completeness fixes their four outer-product coefficients uniquely. Congruence by \(B^{-1}\), for the invertible matrix with columns \(B_i\), sends the three useful outer products to coordinate projectors. The transformed flag direction has three nonzero coordinates since the smallest right eigendirection has equal squared coordinates \(1/3\), as follows from the constant diagonals of \(I,A^*A,(A^*A)^2\). These four projectors are independent. The known attaining basis consequently gives the top effects \(B_iB_i^*\) and \((1-u^2)\Pi_d\) for every optimizer, including arbitrary flag phase.

Suppose ray zero is unused and set \(Q_i^{(3)}=I_3-P_i\). For each of the 48 possible useful triples form the real numbers
\[
 f_S=\operatorname{tr}(P_0\Pi_d)-1/3,\qquad
 a_S=\sum_{i\in S}\operatorname{tr}\left[P_0
 (Q_i^{(3)} C P_i C Q_i^{(3)}-\alpha Q_i^{(3)})\right].
\]
The equality on the flag forces \(\sum_S\lambda_S f_S=0\). The useful-label equalities give \(\sum_S\lambda_S a_S=0\), since each used label has trace one per occurrence. Outward rational interval arithmetic on all 48 triples gives
\[
 f_S-4a_S>2/25.
\]
This contradicts the two average identities. Weyl translations allow any missing SIC label. Conversely the actual Hesse simulator uses all ten labels and satisfies each inequality with equality. The unsupported ray-deletion tuple cannot be scaled to a physical frame. In the qutrit block, every remaining SIC ray has squared overlap \(1/4\) with the missing ray, while the maximally mixed state has overlap \(1/3\).

## Restoring physicality

Let \(D=(3I_3-P_0)^{-1/2}\). The top effects \(E_i=DP_iD\), \(1\le i\le8\), sum to \(I_3\), each with trace \(3/8\). Add \(E_9=P_f\) on the fourth line. This family lacks full nine-ray Weyl covariance. The data contain 96 weighted labeled bases and their equal-weight flag-sign dephasings. They come from two triple types after whitening, two polar tilts of each type, and the 24 geometrical symmetries stabilizing the omitted ray. Verification works on their actual matrix entries.

Each stored matrix \(T\) has rational entries and \(\|T^*T-I\|_{\rm op}\le10^{-10}\) by an exact row-sum test. Its genuine polar unitary differs from \(T\) by at most \(10^{-10}\) in operator norm, by the singular values. Its column projectors differ by at most \(3\cdot10^{-10}\). No label repeats within one atom. After flag dephasing and averaging with exact positive masses, the resulting genuine projective mixture \(F\) has
\[
 \max_i\|F_i-D_s(E_i)\|_{\rm op}<2\cdot10^{-9},
 \qquad s=79145045/10^8.
\]
The verifier checks matrix row sums with outward rational intervals for the original algebraic effects.

For \(b=79145/100000\), \(\lambda=b/s\), correct these small residuals exactly by using the simulator at \(1/4\). For every POVM \(R_i\) in dimension four, refine spectrally into \(c_jP_j\). Sample \(j\) with probability \(c_j/4\) and measure its line. On success output \(j\), on failure sample the same trace distribution independently. This simulates \(D_{1/4}(R)\) by projective measurements after merging labels. Here use
\[
 R_i=\operatorname{tr}(E_i)I/4+
 \frac{\lambda}{1-\lambda}D_{1/4}^{-1}(D_s(E_i)-F_i).
\]
The effects sum to identity. Since the inverse has operator-to-operator norm at most 7, the verified error bound makes every effect positive. Thus \(\lambda F+(1-\lambda)D_{1/4}(R)=D_b(E)\) exactly.

This simulation certifies every normalized nine-effect POVM \(E'\) with \(\max_i\|E'_i-E_i\|_{\rm op}\le1/5000\) at \(t=782331/10^6>t_4\). Use the center simulator with mass \(t/b\). For the remaining mass, the inverse at \(1/4\) applied to \(D_t(E'_i-E_i)\) costs at most \((8t-1)/5000\) in operator norm by its explicit formula. This is smaller than \((1-t/b)(3/32)\), the minimum remaining white-noise budget. The proof allows general complex off-block and higher-rank perturbations.

A larger region follows for the complementary-cost formulation. For any rank-one center \(E_i=c_iP_i\) simulable at \(b\), fix its actual mixture \(F_i=c_i[bP_i+(1-b)I/d]\). At perturbed kernel projectors \(P_i'\), the largest eigenvalue of its compression per unit label trace is exactly
\[
 (1-b)/d+b\|P_i-P_i'\|_{\rm op}^2.
\]
This follows from the single nonzero squared sine of the angle between the two lines. Consequently one mixture works for all costs on these new kernels at \(t\) whenever \(b\|P_i-P_i'\|^2\le(b-t)/d\) on each used label. For the whitened ququart center, a uniform ray radius **53/1000** is valid at \(782331/10^6\). Any number of further rays can have arbitrary directions since they carry zero mixture mass. This second statement concerns the entire complementary-cost family, and does not by itself give a simulation of a specified POVM with arbitrary weights on those rays.

Run `python3 -IS verify_ququart.pyz` from any directory using the absolute archive path. The package includes the existing exact-threshold checker, the existing rational interval arithmetic, the new verifier and the compressed basis data. The exterior of the certified regions, including general qutrit-plus-flag frames and fully irreducible ququarts, remains unresolved.
