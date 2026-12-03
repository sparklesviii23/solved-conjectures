# What the first-power partition law actually guarantees

The polynomial in the **84 triple variables** fails real stability. The first-power law still provides a valid positive distribution on partitions. Its equal-weight matrix system admits a covering-free lower bound of \(13/64\) for arbitrary Hermitian witnesses. This improves the archived \(13\sqrt3/112\) within this fixed law. The threshold \(3/4\) remains open for the law. An archived full-spark frame already rules out its universal \(t_3\).

## An obstruction for every random partition

Write \(X_T=1_{T\in\pi}\). Given a triple \(T\) and \(i\notin T\),
\[
 \sum_{S\ni i}\operatorname{Cov}(X_T,X_S)=0
\]
because exactly one block covers \(i\). Take two distinct partitions of positive probability. Some block \(T\) of one intersects a different block \(U\) of the other. Choose \(i\in U\setminus T\). The \(U\) term equals \(-\mathbb E X_T\,\mathbb E X_U<0\), so another term is strictly positive. Only point masses on partitions have pairwise negative dependence on these block indicators.

For three copies of each coordinate line, the 36 rainbow partitions have equal weight at every positive determinant power. For \(T=(0,3,6)\) and \(S=(1,4,7)\), each marginal is \(1/9\) and the joint is \(1/36\). Their covariance is \(5/324>0\). The multiaffine generating polynomial therefore violates the necessary Rayleigh inequality at the all-ones point. Determinants such as \(\det(\sum_i z_iP_i)^3\) live in different variables. Real stability there does not transfer to the law recording whole triples. [Borcea, Brändén and Liggett](https://arxiv.org/abs/0707.2340)

## Which Hall inequalities are sufficient?

Let \(m_T=\Pr(T\in\pi)\), \(B_i(v)=vP_i+(1-v)I/3\). All row and block traces are fixed. The local triples of normalized effects \(Q_{iT}\) have trace one, are positive, and sum to \(I\). Every such qutrit triple is a mixture of labeled orthonormal bases. Indeed, if all effects have rank at least two, traceless Hermitian perturbations supported on their ranges have at least nine real parameters and their sum has at most eight constraints. A small signed perturbation witnesses non-extremality. If one effect has rank one it is a projection. The other two live on its two-dimensional complement and sum to the identity there. They commute, and their trace-one spectra give a mixture of the two labeled eigenbases. Compact convex separation now gives the exact criterion
\[
 \sum_T m_T\Phi_T(W)\ \ge\ \sum_i\operatorname{tr}(W_iB_i(v))
 \quad\hbox{for every Hermitian tuple }W,
\]
where \(\Phi_T\) maximizes the labeled sum over orthonormal bases. Each \(W_i\) may be made traceless. The finite SDP description of qutrit projective simulability also appears in [Oszmaniec et al.](https://arxiv.org/abs/1609.06139).

For \(W_i=s_iQ\) with a common rank-one direction \(Q\), the local support is \(\max_{i\in T}s_i\). Sorting the \(s_i\) and taking differences of consecutive levels shows that all such tests are equivalent to the 512 matrix inequalities
\[
 \sum_{i\in L} B_i(v)\ \preceq\ C_L I,
 \qquad C_L=\sum_{T:T\cap L\ne\varnothing}m_T .
\]
The coefficient is the expected **number** of blocks meeting \(L\). Shifting the scalar levels uses \(\sum B_i=3I\). Rank-two common directions follow by taking complements. At Hesse and at the full-spark Weyl benchmark all 512 inequalities pass at \(v=1\), by exact principal minors. The full-spark frame's matrix threshold is strictly below \(0.789924\). Even testing every cut and every common direction leaves a gap exceeding 0.21 on that single frame.

## A lower bound for different directions

Put \(a_{ij}=\sum_{T\supset\{i,j\}}m_T\). The archived determinant-swap estimate gives
\[
 \sum_{i\in L,j\notin L}a_{ij}\ge\kappa |L|(9-|L|),\qquad \kappa=13/84.
\]
For two invertible triples \(X,Y\), exchanging columns \(i,j\) multiplies partition weight by \(|(X^{-1}Y)_{ij}(Y^{-1}X)_{ji}|^2\). The three unsquared factors in one row sum to one. Cauchy–Schwarz and inverse-swap counting give cut lower bounds \(2,5/2,39/14,10/3\) for sizes one through four. The verifier replays the counts. Integrating the cut inequality over thresholds proves the same inequality for every distance \(|w_i-w_j|\), and then for any average of such distances. [Original cut derivation](../../qutrit-partition-lemma/weighted/Unequal-weights.md)

Use the Haar orbital average
\[
 N(A)=\mathbb E\left|\operatorname{tr}\!\left(AU\,\mathrm{diag}(1,0,-1)\,U^\dagger\right)\right|.
\]
Let \(D(A)=\lambda_{\max}(A)-\lambda_{\min}(A)\). Then
\[
 \frac7{24}D(A)\ \le\ N(A)\ \le\ \frac13D(A).
\]
For a proof, shift and rescale the eigenvalues to \((1,t,0)\). Convexity and symmetry about \(t=1/2\) give the extrema at the midpoint and endpoints. At an endpoint the average is \(\mathbb E|p_1-p_3|=1/3\), where \(p\) is uniform on the two-simplex (one Haar row). At the midpoint shift to eigenvalues \((1/2,0,-1/2)\). Compress the random orbit matrix to the fixed extreme two-plane. Its eigenvalues interlace as \(0\le x\le1,\ -1\le y\le0\). The squared coordinates of the plane normal satisfy
\[
 p_+=(1-x)(1-y)/2,\qquad p_-=(1+x)(1+y)/2.
\]
These follow by evaluating the characteristic polynomial of the compression at \(1,-1\), or expanding its two-dimensional principal minor in the eigenbasis. The Jacobian has absolute value \((x-y)/2\), hence the joint density is \(x-y\). In a uniform complex two-dimensional basis the absolute diagonal difference averages \((x-y)/2\). With the additional \(1/2\) from \(A\), the answer is \(\frac14\int_0^1\int_{-1}^0(x-y)^2\,dy\,dx=7/24\).

A local feasible triple starts each effect at \(I/3\). For each of its three oriented pairs \(i,j\), transfer \((P_{\max}-P_{\min})/6\) from \(j\) to \(i\) using the extreme eigenprojectors of \(W_i-W_j\). Each effect stays positive, since it receives only two perturbations of norm at most \(1/6\). This proves \(\Phi_T(W)\ge\frac16\sum_{i<j\in T} D(W_i-W_j)\) for traceless witnesses. The coarea estimate applied to \(N\) now gives
\[
 \sum_{i<j}a_{ij}D(W_i-W_j)\ge (7/8)\kappa\sum_{i<j}D(W_i-W_j).
\]
Finally tightness gives
\[
 \sum_i\operatorname{tr}(W_iP_i)
 =\tfrac19\sum_{i<j}\operatorname{tr}[(W_i-W_j)(P_i-P_j)]
 \le\tfrac19\sum_{i<j}D(W_i-W_j),
\]
using the spectrum \((s,0,-s)\), \(s\le1\), of \(P_i-P_j\). Combining proves feasibility at \((9/6)(7/8)\kappa=13/64\). It covers every signed rank-one family \(s_i(R_i-I/3)\) with arbitrary strengths and directions. If the strengths coincide then **every difference is at the midpoint spectrum**, so the factor \(7/8\) cancels and the bound improves to \(13/56\). These are proved guarantees. Sharp universal thresholds for either rank-one class remain undetermined. The plus-SIC pure-projector witness already gives an upper bound below \(0.790710\) for both classes.

## An exact obstruction to two-step scaling

Use three copies of an anchor line and two copies of each of three planar trine lines in its orthogonal plane. Their unweighted projector sum is \(3I\). Every supported triple contains one anchor and two different planar lines with squared overlap \(1/4\). For an invertible matrix \(X\) of three unit columns, row whitening gives its polar unitary \((XX^\dagger)^{-1/2}X\). Further column normalization and row whitening fix it exactly. Starting with column normalization gives the same result.

The polar basis matches the anchor perfectly. Its two planar diagonal fidelities both equal \(q=(2+\sqrt3)/4<1\), by the diagonal of the square root of the two-column Gram matrix. Even allowing a different mixing parameter \(\eta_T\) with white effects for each triple fails. Summing the three anchor scores forces \(\sum_T m_T\eta_T=3v\). The six planar scores then sum to \(2+(6q-2)v\). Their required sum is \(2+4v\). These disagree for every positive visibility. This exact example tests the indicated row/column scaling of rank-one input triples with arbitrary triple-wise white mixing. Other nonlinear maps can change the marginal transport and remain open.

## Shared benchmarks

| Frame or tuple | First-power result |
|---|---|
| B1 and B2, Hesse with any tested costs | The matrix system reaches \(t_3\) exactly. Consequently every witness passes at both requested targets. The common-direction tests reach 1. |
| B3, \(m=63/100\) | Unequal row weights put this frame outside the stated equal-weight marginal system. For its physical costs, the **signed partition test** passes at \(3/4\) and fails at \(t_3\). Its exact crossing lies strictly between \(0.791914\) and \(0.791916\). |
| B4, full-spark Weyl | Archived exact matrix interval \([0.789921,0.789924)\) replayed. Every common-direction test passes at 1. |
| B4, squared-law counterexample frame | New first-power primal gives \(v\ge0.8616\) on the same exact enclosed frame where the squared law has \(v<0.623244\). The archived upper bound rounded to nearest is \(0.623243\). |

At Hesse the 72 positive triples have determinant \(3/8\) and marginal \(1/24\). The polar basis of each such triple has fidelity \(s^2/9\) at each label, \(s=\operatorname{tr}\sqrt{X^\dagger X}\), \(s^3-6s=8\sqrt{3/8}\). Their equal singular-value invariants and circulant rephasing give this formula; the matching upper bound follows from the majorant \((s/3)(XX^\dagger)^{1/2}\succeq P_i\). For exact achievability the checker shows, at every label, that the averaged polar effect belongs to \(\mathrm{span}(I,P_i)\). It expands \((XX^\dagger)^{-1/2}\) as a quadratic in \(XX^\dagger\) by functional calculus and checks all six coefficient matrices; the coefficients are common to all supported triples because their spectra agree. Unit trace and fidelity then determine the effect. Thus \(v=(s^2-3)/6=t_3\); the identity follows by substituting \(s^2=4+4\cos(\pi/9)\) in the squared cubic on its upper root. [Triple support derivation](../../qutrit-partition-lemma/sic/Deformation.md)

For B3 let \(C=\sum_T m_T\min_{\{Q_i\}_{i\in T}}\sum_{i\in T}\operatorname{tr}(A_iQ_i)\) over labeled bases. Its signed test is \((1-v)\sum_i s_i/3-C\). A rational Gram–Schmidt basis for every triple gives an upper bound on \(C\). Independently, 84 rational matrices \(H_T\) with shifts \(d_{Ti}\) satisfying \(A_i\succeq H_T+d_{Ti}I\) yield a lower bound. Outward radical intervals enclose every determinant and cost. Both calculations use \(e_i=(.48,.48,.48,.50,.50,.50,.49,.49,.49)\) as in the source fixture. A previous weighted-check helper interleaved these values. The local copy corrects the order; earlier folders were left untouched. Putting all the weight on the partition \((0,3,6),(1,4,7),(2,5,8)\) instead gives a strictly positive score at \(0.830768\) using the very same local basis data. This directly isolates the cost of the fixed partition probabilities. The negative score at \(t_3\) bounds this particular fixed-partition expectation. An unrestricted basis is free to choose another assignment and distribution.

For the squared-law counterexample, rational conditional effects from a floating-point primal are independently checked positive with unit traces and block sums \(I\). The archived enclosure supplies an exactly tight frame within radius \(e\) of its rational projectors. Each determinant error is bounded by \(100e\). Normalizing the partition products gives total distribution error at most \(2(280)(300e)/Z\) relative to the nominal law. After adding white noise down to \(0.8616\), the checker transfers the residual row errors along a spanning tree of pair marginals at least \(1/20\). Transfers in each triple are proportional to its mass over the corresponding edge marginal, so a tree edge routes its entire subtree error. At most two tree edges occupy any triple. Twice the sum of the eight row residual norms divided by the edge floor is less than the reserved minimum eigenvalue. This proves exact positive feasibility after the correction.
