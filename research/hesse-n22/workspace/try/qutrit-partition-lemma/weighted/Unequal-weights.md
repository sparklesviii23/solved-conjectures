# Unequal weights and a universal dual bound

The fixed determinant partition protocol has an exact trace obstruction at unequal contact weights. It also fails the weaker signed contact-cost criterion by at least \(213/100\) in the three-triple normalization on a tuple with nine distinct rays, positive determinant normalization, and a contact weight of \(1/10000\). For equal weights the determinant exchange argument below proves
\[
 v_{\mathrm{det\text{-}part}}\ge \frac{13\sqrt3}{112}>\frac15
\]
on every frame. The universal \(3/4\) question remains open.

## Contact weights cancel from the partition law

Write \(E_i=c_iP_i\) with \(c_i>0\) and \(\sum_i c_iP_i=I\). Cauchy–Binet gives the triple coefficient \(D_T\prod_{i\in T}c_i\) in \(\det(\sum_i z_i c_iP_i)\). A partition uses each label once, so
\[
 w_c(\pi)=\left(\prod_i c_i\right)\prod_{T\in\pi}D_T,\qquad
 Z_c=\left(\prod_i c_i\right)Z.
\]
When \(Z>0\), the normalized partition law and the triple marginals depend only on the rays. For each label \(\sum_{T\ni i}m_T=1\), so the output effect has trace \(1/3\) after the uniform choice of triple. The physical target \(c_i(vP_i+(1-v)I/3)\) has trace \(c_i\) at every visibility. In the three-triple normalization, the witness \(W_i=(3c_i-1)I\) has partition score zero and target score \(\sum_i(3c_i-1)^2>0\). This holds for arbitrary partition probabilities.

The alternative unit-trace targets \(S_i(v)=vP_i+(1-v)I/3\) sum to \(3I+vK\), where \(K=\sum_iP_i-3I\). The constant traceless witness \(W_i=K\) gives \(\Phi_T(W)=\operatorname{tr}K=0\) on every triple and target score \(v\operatorname{tr}K^2>0\) whenever \(K\ne0\) and \(v>0\).

The polynomial remains stable under positive \(c_i\), and the coefficient \([z_0\cdots z_8]\det(\sum_i z_i c_iP_i)^3\) equals \(6Z_c\). The log-gradient at the all-ones point is \(3c_i\), so the equal-weight capacity-one argument for the all-ones exponent requires equal weights. The capacity can be zero for distinct rays. Take seven rays \((1,k,0)\) for \(k=-3,-2,-1,0,1,2,3\) and two rays \((1,0,\pm3)\). Give the first seven raw outer products coefficients \((11/360,1/30,11/120,26/45,11/120,1/30,11/360)\) and the last two coefficients \(1/18\). Direct summation gives the identity. Multiplying each raw coefficient by the squared ray norm gives strictly subunit positive contact weights. Each independent triple contains at most two rays from the seven-ray plane, which forces \(Z=0\). Scaling the seven planar variables together to infinity also forces zero capacity because every term of the cubed determinant has combined degree at most six in those variables.

## Signed contact-cost obstruction with positive normalization

For a PSD contact cost \(A_i\) supported on \(P_i^\perp\), write \(s_i=\operatorname{tr}A_i\) and \(B_i=(s_i/12)I-A_i\). The desired weighted effects at \(v=3/4\) have signed score zero, since \(\operatorname{tr}(B_iS_i(3/4))=0\) for each label. The fixed-law test against these signed costs requires \(\sum_Tm_T\Phi_T(B)\ge0\).

Use the nine real homogeneous rays
\[
 e_0,\quad 10e_0\pm e_1,\quad 10e_0\pm e_2,\quad
 20e_0\pm e_1,\quad e_1,\quad e_2.
\]
Set \(\epsilon=1/10000\) and \(b=(1-\epsilon)/6\). Assign weight \(\epsilon\) to \(e_0\), weight \(101b/100\) to each ray with leading coefficient ten, weight \(401b/400\) to each ray with leading coefficient twenty, and weights \(1-b/40,1-b/50\) to \(e_1,e_2\), respectively. The opposite signs cancel off-diagonal terms and the weighted frame operator is the identity. An independent partition uses \((e_0,e_1,e_2)\), the two positive-sign coefficient-ten rays with the negative-sign coefficient-twenty ray, and the two negative-sign coefficient-ten rays with the positive-sign coefficient-twenty ray. Thus \(Z>0\).

For the seven clustered labels \(C\), let \(A_i=I-P_i\). For the two axial labels outside \(C\), let \(A_i=(I-P_i)/100\). Every clustered projector satisfies \(P_i\preceq P_{e_0}+I/10\). The aggregate effects \(Y_i=\sum_{T\ni i}F_{iT}\) of any allowed protocol each have trace one and sum to \(3I\). Hence
\[
 \sum_{i\in C}\operatorname{tr}(A_iY_i)
 \ge 7-\operatorname{tr}\!\left(P_{e_0}\sum_{i\in C}Y_i\right)-\frac7{10}
 \ge \frac{33}{10}.
\]
The remaining costs are nonnegative and the trace allowance is \(\sum_i s_i/12=117/100\). Therefore
\[
 \sum_Tm_T\Phi_T(B)\le\frac{117}{100}-\frac{33}{10}=-\frac{213}{100}.
\]
This failure applies to every adaptive distribution on partitions. The costs satisfy \(0<\sum_i c_i s_i<3\). Rescaling all \(A_i\) by \(3/\sum_i c_i s_i\) gives the normalization \(\sum_i c_i s_i=3\) and preserves the same upper bound. An unrestricted simulator may choose different label frequencies and lies outside this argument.

## Archived fixture outcomes

The physical weighted marginals fail on every exactly replayed tuple by the trace witness. The unweighted frame operators are also non-tight. The separate signed-cost test passes on these archived costs. All lower bounds are rounded down to a multiple of \(1/10000\).

| Fixture | Signed support lower bound |
| --- | ---: |
| Central shared tuple, \(m=63/100\) | \(1156/10000\) |
| archived.json | \(3142/10000\) |
| belt.json | \(2321/10000\) |
| heterogeneous.json | \(3011/10000\) |
| minimax_upper.json | \(3220/10000\) |
| polar_failure.json | \(5805/10000\) |
| portfolio.json | \(2266/10000\) |
| weyl.json | \(1740/10000\) |

For the seven rational fixtures, the verifier solves for the contact weights in the Hermitian frame equation. It reconstructs the original positive contact costs by projecting the stored factors onto the contact complements. The support lower bounds use coordinate bases, exact Gaussian-rational Gram–Schmidt applied to the stored approximate polar columns, and exact bases containing a contact ray. Every cost is evaluated on the same physical tuple. The central shared tuple uses three Fourier phases on each coordinate plane. Its determinants and costs on Gaussian-rational bases reduce to rational expressions and square roots. Integer square-root bounds enclose the radicals on a \(10^{-24}\) grid. The lower support bounds use upper cost numerators and lower positive partition normalization.

The ten archived run logs contain 8,266 score rows. Exactly 311 have stored volume-polar excess greater than zero, with 303 in the polar run and eight in the full run. The score logs omit their frame and cost arrays. Replaying the original searches with their original flags and six saved full-run seed arrays recovered every positive row. The decompressed JSON outputs agree byte for byte on all 600 polar rows and all 440 full rows. The recovery summaries record both SHA-256 digests.

The replay used Python 3.13.5, NumPy 2.5.5, SciPy 1.18.1, and Clarabel 0.11.1. The polar run used seed 375, one round, walk exponents from \(-3.5\) to \(-0.3\), and fixed.json as its start. The full run used seed 2375, 12 rounds, the pointwise mode with binary and block cuts, fixed_first.json, and the six full_seeds arrays. The program replay_trials.py reads these archived inputs and saves the recovered tuples. The package also includes exact rational reconstructions of the 11 named numerical selections with both geometry and costs, including the Weyl diagnostic. Their signed support lower bounds are all at least \(733/10000\).

For the recovered rows and named selections, the verifier checks Gaussian-rational reconstructions built by rounding the archived numerical rays and positive cost factors, solving the exact contact weights, projecting the factors onto the exact contact complements, and normalizing the costs. A coordinate basis or an exact orthogonalization of two rounded polar columns supplies a certified signed-cost bound on each triple. The physical target trace obstruction applies to every reconstructed tuple. The exact fixture results concern these rational realizations of the recovered numerical inputs.

All 311 reconstructions pass the signed-cost test. The smallest certified lower bound is \(1489/10000\) on full trial 6. The rare-label counterexample above gives the opposite conclusion outside the archived cost sample.

## Equal-weight dual bound from determinant swaps

Let \(a_{ij}=\sum_{T\supseteq\{i,j\}}m_T\) for distinct labels. For a label subset \(L\), write \(a(L,L^c)=\sum_{i\in L,j\notin L}a_{ij}\). A partition having triple counts \(k_1,k_2,k_3\) of labels in \(L\) contributes \(\sum_r k_r(3-k_r)\) cut edges. We show
\[
 a(L,L^c)\ge\frac{13}{84}|L|(9-|L|).
\]

Take two full-rank triples \(X,Y\) in a positive-weight partition and use their unit rays as matrix columns. Put \(H=X^{-1}Y\). Swapping their \(i\)-th and \(j\)-th columns multiplies the partition weight by \(|H_{ij}(H^{-1})_{ji}|^2\), by determinant expansion in the replaced columns. For every \(i\) these complex products sum to one over \(j\), so their squared magnitudes sum to at least \(1/3\). Swapping any of \(r\) specified source columns with the three columns of the destination triple therefore gives total weight at least \(r/3\) times the original partition weight. Source partitions of zero weight contribute zero to this bound.

The types in the table record the three counts in decreasing order. Swaps send one selected label to a block with no selected labels. Dividing total exported weight by the number of possible inverse swaps gives the following inequalities between normalized masses.

| Size of \(L\) | Source → target | Exported weight factor | Max inverse swaps | Target/source mass bound |
| --- | --- | ---: | ---: | ---: |
| 2 | \(200\to110\) | \(4/3\) | 4 | \(1/3\) |
| 3 | \(300\to210\) | \(2\) | 1 | \(2\) |
| 3 | \(210\to111\) | \(2/3\) | 12 | \(1/18\) |
| 4 | \(310\to211\) | \(1\) | 2 | \(1/2\) |

In the first row, choose which of the two one-label blocks returns to the source, then choose one of its two unselected labels to reverse the swap. In the second row, the two-label and one-label blocks uniquely determine the reversed swap. In the third row, choose an ordered pair of different one-label blocks in six ways and one of two unselected labels in the block that returns to two labels. In the fourth row, one of the two one-label blocks returns to zero labels and the two-label block returns to three labels, giving two choices. The checker also enumerates these swaps across all partitions of a representative cut.

For cut sizes \(1,2,3,4\), respectively, the resulting lower bounds on the expected cut counts are \(2,5/2,39/14,10/3\). At size three, the \(300,210,111\) masses sum to one and obey \(p_{210}\ge2p_{300}\) and \(p_{111}\ge p_{210}/18\). Their respective cut counts are \(0,4,6\). Multiplying the first inequality by \(39/28\) and the second by \(45/14\) gives the lower bound \(39/14\). Taking complements handles larger cuts. The minimum ratio to \(|L|(9-|L|)\) is \(13/84\).

For real numbers \(w_i\), integrate the cut bound over the threshold sets \(L_t=\{i:w_i>t\}\). The identity \(|w_i-w_j|=\int |1_{i\in L_t}-1_{j\in L_t}|\,dt\) gives
\[
 \sum_{i<j}a_{ij}|w_i-w_j|\ge\frac{13}{84}\sum_{i<j}|w_i-w_j|.
\]
Apply this with \(w_i=\langle G,W_i\rangle_{\mathrm{HS}}\) for a rotation-invariant Gaussian \(G\) on the real space of traceless Hermitians. Averaging replaces \(|w_i-w_j|\) by a common positive constant times \(\|W_i-W_j\|_{\mathrm{HS}}\).

Orient the three pairs of a triple. For a pair \(i\to j\), take extremal eigenprojectors \(E^+_{ij},E^-_{ij}\) of \(W_i-W_j\). Add \((E^+_{ij}-E^-_{ij})/6\) to the effect at \(i\) and subtract it at \(j\), starting every effect at \(I/3\). Each effect receives two perturbations of norm at most \(1/6\), so the three effects are positive, have trace one and sum to \(I\). The qutrit triple decomposition in the partition lemma identifies these POVMs with mixtures of labeled bases. Therefore
\[
 \Phi_T(W)\ge\frac16\sum_{\{i,j\}\subset T}\operatorname{diam}(W_i-W_j)
 \ge\frac{\sqrt{3/2}}6\sum_{\{i,j\}\subset T}\|W_i-W_j\|_{\mathrm{HS}}.
\]
For traceless Hermitian \(X\), set \(d=\lambda_1-\lambda_3\) and \(e=\lambda_2-\lambda_3\). Then \(\|X\|_{\mathrm{HS}}^2=2(d^2-de+e^2)/3\le 2d^2/3\).

Finally \(\sum P_i=3I\), \(\operatorname{tr}W_i=0\), and \(\|P_i-P_j\|_{\mathrm{HS}}\le\sqrt2\) give
\[
 \sum_i\operatorname{tr}(W_iP_i)
 =\frac19\sum_{i<j}\operatorname{tr}((W_i-W_j)(P_i-P_j))
 \le\frac{\sqrt2}9\sum_{i<j}\|W_i-W_j\|_{\mathrm{HS}}.
\]
Combining the estimates gives the fixed-law inequality at visibility \(13\sqrt3/112\) in all matrix directions. The proof gives a direct lower bound on triple support and requires no numerical evaluation of the two-scalar support formula. The rational check \(25\cdot507>12544\) certifies the simpler threshold \(1/5\).
