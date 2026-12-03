# Eliminating the costs at a fixed qutrit frame

Throughout, \(v=3/4\), \(\alpha=1/12\), \(Q_i=I-P_i\), \(\sum_i c_iP_i=I\), and positive contact costs obey \(A_i=Q_iA_iQ_i\), \(\sum_i c_i\operatorname{tr}A_i=3\). For any projectively simulable labeled measurement \(F\), its surplus is \(\sum_i\operatorname{tr} A_i H_i(F)\), where
\[
 H_i(F)=\alpha\,\operatorname{tr}(F_i) Q_i-Q_iF_iQ_i.
\]

## One finite SDP for the exact worst B1/B2 margin on this frame

Let \(V\) be the actual volume-polar POVM including the probability of selecting each label. For the optimized conditional-pair branch, each pivot can choose any fixed default label. An ordered pair has conditional probability \(w_{ij}=c_j(1-\operatorname{tr}P_iP_j)/2\). Omit zero-probability pairs. Write \(\Pi_{ij}\) for the projector onto their plane.

Choose a volume weight \(v_0\ge0\), pivot/default weights \(d_{ib}\ge0\), and \(\lambda_i=\sum_b d_{ib}\) with \(v_0+\sum_i\lambda_i=1\). For each ordered pair choose a plane effect \(0\preceq X_{ij}\preceq\lambda_i\Pi_{ij}\) of trace \(\lambda_i\). Then the complete convex hull of the two branches consists of
\[
 F_l=v_0V_l+\sum_i d_{il} Q_i/2+
 \sum_{i,j} w_{ij}\left[{\bf1}_{l=i}X_{ij}
 +{\bf1}_{l=j}(\lambda_i\Pi_{ij}-X_{ij})\right].
\]
Indeed, on a two-dimensional plane any trace-one positive effect is a mixture of rank-one projectors, and its complement supplies the other column. Each pair may draw its axes independently. Conditional on the pivot the mean normal is \(Q_i/2\), since the tight-frame identity gives \(\sum_j w_{ij}(I-\Pi_{ij})=Q_i/2\). Axes can be aggregated across defaults because the normal is fixed for each pair and its reported label never changes the matched columns.

The worst normalized surplus over **all** costs on the frame, taking the better of B1 and B2 for each tuple, equals
\[
 3\max_{F,\gamma}\{\gamma:H_i(F)\succeq\gamma c_iQ_i\ \text{for all }i\}.
\]
The convex sets of costs and strategies are compact, and the score is bilinear. Minimax interchanges minimum and maximum. For a fixed measurement the minimizing costs can put all normalized trace on a single label, in the weakest eigendirection of its two-dimensional block. Requiring positive traces gives the same infimum by a limit. At nine contacts the primal has at most 72 plane effects of dimension two. This formulation retains all cost orientations and all choices of in-plane axes. It can be used on each frame without relaxation. Uniformity as the frame varies is a separate quantifier.

## Exact certificates and what a neighborhood means

The verifier accepts rational nonnegative strategy weights summing to one. For a pair it constructs the reported plane ray from a Gaussian-rational combination of the two exact input rays, and constructs its orthogonal complement in the plane. For each label it sums the certificate matrices and checks positivity on the entire contact complement through exact principal minors. The opposite bound on the minimax value comes from one physical tuple on the identical frame, evaluated against the true volume-polar ensemble and the analytic optimum for every pivot and default. [Mixture verifier](fixture/cover.py) · [Physical tuple verifier](fixture/replay.py)

A strict gap \(\gamma c_i\) certifies nearby contact geometries too. Set \(t_i=\operatorname{tr}F_i\). For a new projector \(P_i'\) let \(\delta_i=\|P_i-P_i'\|_{\rm op}=\sqrt{1-\operatorname{tr}(P_iP_i')}\). The same measurement satisfies
\[
 \|F_i^{1/2}(I-P_i')\|\le\sqrt{\alpha t_i-\gamma c_i}+\sqrt{t_i}\,\delta_i .
\]
Thus \(\delta_i\le\sqrt3\,\gamma c_i/t_i\) suffices to keep its surplus nonnegative on arbitrary costs annihilating \(P_i'\). This follows by rationalizing \(\sqrt\alpha-\sqrt{\alpha-\gamma c_i/t_i}\), using \(1/(2\sqrt\alpha)=\sqrt3\). The mixtures retained here have all \(t_i>0\). The neighborhood statement uses the fixed measurement from the reference frame. Running the adaptive branches afresh on the new frame is a different claim.

## Enclosing the genuine volume-polar factor

The frozen data store integer rays, integer cost factors, and a rational proposal \(C\) for each polar unitary. Solving the nine identity equations gives exact positive frame weights. Project the cost factors onto their exact contact complements, square, and normalize. Compute each triple's determinant probability exactly and check their sum is one. Interval square roots enclose the actual weighted column matrix \(T\) around a rational matrix \(T_0\).

For each positive-volume triple take \(H=\operatorname{Herm}(C^\dagger T_0)\), verify \(H\succ0\), and put \(h=\det H/(\operatorname{tr}H)^2\le\lambda_{\min}(H)\). For \(\delta=\|C^\dagger C-I\|_F<1\), the unitary \(U_0=\operatorname{polar}(C)\) obeys \(\|C-U_0\|_F\le\delta\), by its singular values. Bound
\[
 E=\|T-T_0\|_F+\|T_0-CH\|_F+\delta\|H\|_F .
\]
The true polar \(U\) maximizes \(\operatorname{Re}\operatorname{tr}U^\dagger T\). Comparing to \(U_0\) gives \(h\|U-U_0\|_F^2/2\le E\|U-U_0\|_F\), whence \(\|U-C\|_F\le\delta+2E/h\). Per-column projector errors are at most \((2+\delta)(\delta+2E/h)\). After projection onto \(Q_i\) and averaging with exact probabilities, these bounds certify the matrix inequalities used above. The numerical SVDs and SDP solver only generate proposals. The verifier uses fractions and outward integer square roots.
