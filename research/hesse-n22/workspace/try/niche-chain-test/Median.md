# Gear 3 · Three-point median rounding

**DROP the unweighted selection rule.** Maximizing \(L(q)/L(p)\) can select a multiset with physical visibility \(5/7=0.714285\ldots\) on a contact tuple that permits visibility one. The universal unweighted constant itself satisfies
\[
\frac{71}{100}\le C_3\le \frac{1+4\cos(\pi/9)}6=0.793128413857\ldots .
\]
These bounds leave its \(3/4\) test open.

## Exact failure of the selection rule

Use the three coordinate kernel projectors \(P_1,P_2,P_3\), so \(p=(1,1,1)/3\). Take
\[
A_1=\operatorname{diag}(0,2,8),\qquad
A_2=\operatorname{diag}(1/2,0,1/2),\qquad
A_3=\operatorname{diag}(1/2,1/2,0).
\]
Their traces are \(s=(10,1,1)\) and \(L(p)=4/3\). For each multiset, the diagonal of the feasible trace-one effects in the three-slot SDP is doubly stochastic. Permutations are feasible and attain the extrema, so \(3L(q)\) is the maximum assignment score with entries \(s_i/3-(A_i)_{jj}\). Maximizing over multisets allows each coordinate to select its label independently. The strict coordinate maxima are \(10/3,4/3,1/3\), attained by labels \(1,1,3\), respectively. Thus \(q=(2,0,1)/3\) uniquely maximizes the unweighted quotient, with
\[
L(q)=5/3,\qquad \frac{L(q)}{L(p)}=5/4,\qquad
\frac{3L(q)}{\sum_i q_i s_i}=\frac57<\frac34.
\]
The multiset \((1,2,3)\) achieves physical visibility one by the coordinate basis. Splitting each coordinate effect among three copies of its label gives nine positive labels and retains the same scores after identifying copies.

## What the unweighted constant measures

Take \(p,q\) to be probability weights and require \(3q_i\in\mathbb Z_{\ge0}\). For any nonconstant tuple of traceless Hermitians, maximizing \(L(p)\) makes its unweighted ratio smallest. By convex minimax, the optimal denominator is
\[
R=\max_p L(p)=\min_{\operatorname{tr}X=0}\max_i \lambda_{\max}(X-T_i)>0.
\]
The gauge is coercive, so the minimax calculation can use a common compact set of \(X\) containing all these minimizers. At a minimax center \(X_*\), the subgradient condition supplies probability weights \(p_i\) on active labels and density matrices \(\rho_i\) supported on the top eigenspaces of \(X_*-T_i\) with \(\sum_i p_i\rho_i=I/3\). The active labels therefore give a physical contact tuple \(A_i=T_i-X_*+RI\) of common trace \(3R\), with POVM effects \(3p_i\rho_i\). Translation preserves \(L\). Any empirical selection on this physical subtuple has the same score on the original tuple, and the original maximum includes every such selection. Conversely, equal-trace contact tuples are permitted in the unweighted infimum, and their physical denominator equals \(L(p)\). Thus the unweighted constant, for arbitrary tuples and for contact tuples with their physical weights, equals the infimum of the physical score on equal-trace contact tuples of at most nine labels. Normalize the common trace to one. The minimum normalized cost trace is then one, so the archived [nine-contact bound at 0.71](../free-mass-cover/ladder/normalized-polar/Cost-ratios.md) applies. For mixed kernel densities, spectrally refine the contact identity and take a vertex of its weight polytope. This leaves at most nine kernel rays with the same contact identity and cost traces. Their selected slots are available among the original labels. The upper endpoint is attained on the isotropic Hesse fixture by the [sharp isotropic theorem](../global-door/Sharp-qutrit-isotropic.md).

For general traces the exact selection objective at a prescribed visibility \(v\) is
\[
\max_{q}\left[L(q)-\frac v3\sum_i q_i s_i\right].
\]
Nonnegativity is the criterion in [the three-median reformulation](../joint-certificates/qutrit-structure/Three-median.md). Proving it at \(v=3/4\) for every physical tuple remains the unrestricted target.
