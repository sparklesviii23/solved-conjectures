# A finite formulation with the correct basis quantifier

For fixed rational \(0<v<1\), there is an exact counterexample formulation involving two convex sets and **one bilinear inequality**. It applies to arbitrary qutrit POVMs. It introduces no basis variables. It uses the known qutrit characterization of three trace-one effects as mixtures of bases, proved in the [Hall report](../track4/Gurvits-Hall.md). The reduction below suggests a different place to use a matrix-moment hierarchy. [Oszmaniec et al.](https://arxiv.org/abs/1609.06139)

1. The first convex set consists of \(E_i\succeq0,\ \sum_i E_i=I\).
2. For the second, take \(A_i\succeq0,\ s_i=\operatorname{tr}A_i,\ \sum_i s_i=1,\ B_i=(1-v)s_iI/3-A_i\). Introduce \(\delta\ge0\). Require every possible labeled projective measurement to score at most \(-\delta\) on \(B\).
3. A counterexample exists exactly when some pair of points of these sets satisfies
\[
                     v\sum_i\operatorname{tr}(A_i E_i)<\delta .
\]

**Proof.** The \(B\)-score of the depolarized POVM is exactly \(-v\sum_i\operatorname{tr}(A_i E_i)\) by direct substitution. This proves sufficiency. Conversely, separate a non-simulable POVM from the compact convex set of simulable measurements by Hermitian witnesses \(W_i\). Maximize its noisy score over POVMs and choose an optimizer. In the dual POVM SDP let \(Y\) minimize \(\operatorname{tr}Y\) subject to \(Y\succeq vW_i+(1-v)\operatorname{tr}(W_i)I/3\). Put \(A_i=Y-vW_i-(1-v)\operatorname{tr}(W_i)I/3\). Then \(\sum_i\operatorname{tr}(A_iE_i)=0\). The new witnesses \(B_i\) equal \(vW_i\) plus a common matrix, so strict separation persists. Their total trace normalization can be achieved by common positive rescaling. The case of all \(A_i=0\) cannot separate. The optimizer can be chosen extreme; supported perturbations give \(\sum_i\operatorname{rank}(E_i)^2\le9\). In particular there are at most nine nonzero labels. Deleting unused labels preserves strict separation, and duplicating costs with zero effects pads smaller instances to nine.

**The second set is a spectrahedron.** For nine identical-label assignments require \(v s_i\ge\delta\). For the 72 ordered patterns with label \(i\) twice and \(j\) once require
\[
               v s_i I+B_i-B_j\succeq\delta I.
\]
This follows by giving the singleton slot to a maximal eigenvector of \(B_j-B_i\). For each of the 84 distinct triples \(T\), introduce one Hermitian \(H_T\) and three real shifts with \(\sum_{i\in T}d_{Ti}=0\). Require
\[
 H_T+d_{Ti}I\succeq B_i\quad(i\in T),\qquad
 \operatorname{tr}H_T\le-\delta.
\]
These are exactly the dual constraints for maximizing \(\sum_{i\in T}\operatorname{tr}(B_iQ_i)\) subject to \(Q_i\succeq0,\ \operatorname{tr}Q_i=1,\ \sum Q_i=I\). Strict feasibility at \(Q_i=I/3\) gives dual attainment. A common shift of all \(d_{Ti}\) fixes the zero-sum gauge. In total, beyond basic domain constraints there are 93 scalar and 324 three-by-three matrix inequalities. The included evaluator constructs all of them. Averaging one chosen basis over label permutations does not impose this family.

The variables are bounded. Since \(B_i\succeq-I\) and some \(d_{Ti}\le0\), \(H_T\succeq-I\). Its nonpositive trace gives \(H_T\preceq2I\). Taking traces gives \(d_{Ti}\ge-1/3\), and their zero sum bounds them by \(2/3\) above. This supplies explicit compact domains for a bilinear or polynomial relaxation. If desired, complementarity can replace the strict bilinear inequality by \(\sum_i\operatorname{tr}(A_iE_i)=0,\ \delta>0\), by the optimizer construction above.

**What remains to prove at \(3/4\).** On this product of spectrahedra, prove \(v\sum_i\operatorname{tr}(A_iE_i)-\delta\ge0\). The payoff has degree two. Treating it as a linear objective in jointly lifted moments requires constraints that enforce compatibility with both matrix cones. The degree and exact compactness do not imply a low-level certificate. At the rank-one Hesse test the cyclic coordinate assignment on three distinct labels has positive score at \(3/4\), which rules out its roof analytically. All the passing bases in the [benchmark table](Matrix-NPA.md) similarly obstruct strict roofs for their own fixed cost tuples at both targets.

As a check, if the physical \(A_i\) all commute, a common eigenbasis suffices through \(v=1\). For each coordinate \(r\), completeness forces \((E_i)_{rr}>0\) for some \(i\). Complementarity and the nonnegative diagonal costs then give \((A_i)_{rr}=0\). Assign that label to \(r\). The score is nonnegative on every slot. The unresolved bilinear inequality already incorporates the change of eigenbasis across different costs.
