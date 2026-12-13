# A covariance constraint at the unrestricted qutrit threshold

**Exact analytic result.** At a universal endpoint, every complementary tuple supporting the simulated measurement must satisfy a quartic matrix inequality. The test allows arbitrary effect ranks, prices and number of labels. It is necessary, and the examples below rule out sufficiency of this test combined with the indicated binary and pair inequalities.

Let $E_i$ be a qutrit POVM, $A_i\succeq0$, $A_iE_i=0$, $s_i=\operatorname{tr}A_i$, $0<v<1$ and $\alpha=(1-v)/3$. Write
\[
 G_i=A_i-\alpha s_i I,\qquad Y_i=vE_i+\alpha\operatorname{tr}(E_i)I .
\]
Assume that all labelled basis scores for $G$ are nonnegative and that $Y$ is projective-simulable. These are simultaneous hypotheses at a [putative first failure](../qutrit-active-count-curvature/Result.md). One must not assume feasibility at an arbitrary visibility above the unknown threshold.

Form the matrices
\[
 L=\sum_i G_iY_i,\qquad
 M=\sum_i G_iY_i G_i-L^2.
\]
Then
\[
 \boxed{2\operatorname{tr}(M^2)\le (\operatorname{tr}M)^2.}
\]
Equivalently the square roots of the three eigenvalues of $M$ satisfy the triangle inequalities, by the factored formula for the squared area of a triangle. The inequality is homogeneous in the costs.

## Proof

Draw a basis and assignment from any simulation of $Y$. Let $R_i$ sum the basis projections assigned to $i$. They are mutually orthogonal projections with mean $Y_i$. The random score has mean zero since $\operatorname{tr}(G_iY_i)=0$ for every label. Nonnegativity makes the score zero almost surely.

For any such minimizing basis put $H=\sum_i G_iR_i$. Its trace is zero. Simultaneously rotating the projections by $\exp(tK)$ for anti-Hermitian $K$ gives derivative $\operatorname{tr}(K(H^*-H))=0$. Choosing $K=H^*-H$ shows $H=H^*$. Hence
\[
 \mathbb E H=L,\qquad H^2=HH^*=\sum_i G_i R_i G_i,\qquad
 M=\mathbb E (H-L)^2\succeq0.
\]
In particular no joint probabilities of label pairs are needed. For any traceless Hermitian matrix $Z$ of size three, substituting eigenvalues $x,y,-x-y$ gives $2\operatorname{tr}(Z^4)=(\operatorname{tr} Z^2)^2$. Apply the Frobenius triangle inequality to $Z=H-L$ to get
$\sqrt2\|M\|_F\le\mathbb E\sqrt2\|Z^2\|_F=\operatorname{tr}M$.

The cone used here is exact for a centered random traceless Hermitian matrix without the column constraints. Indeed if the square roots satisfy the triangle inequalities, choose planar vectors of those lengths summing to zero. In the eigenbasis of $M$, take the two diagonal matrices with diagonal entries the respective coordinates of these vectors. They are traceless and their squares sum to $M$. Sample either with equal probability, multiply by $\sqrt2$, and give it an independent fair sign. This converse does not enforce $(H-L)R_i=(G_i-L)R_i$.

If $M\ne0$, equality requires every nonzero $Z^2$ to be proportional to $M$ almost surely by strict convexity of the Frobenius unit ball. If also $M$ is invertible, its largest eigenvalue is simple and the other two square roots sum to the largest. Since $Z$ commutes with $Z^2$, its eigenvalues must take the same sign on the two smaller eigenspaces and the opposite sign on the largest, up to simultaneous reversal. Thus $H-L$ lies on one fixed real line even if the two smaller eigenvalues coincide.

## Exact comparison with older tests

Use six projectors $P_i$ on cyclic shifts of $(0,1,1)$ and $(0,-1,1)$ with weights $1/2$. Start with $A_i=(I-P_i)/2$. For the biased example change only the first cost to
\[
 A_0=(11/50)(P_3+9[e_0]),
\]
where $P_3$ is the projector on $(0,-1,1)$ and $[e_0]$ projects on the first coordinate.

Over the entire interval $[.763,.79313]$ both examples pass every binary inequality $G_j-G_i+v s_i I\succeq0$ and [inequalities (1) and (2)](../qutrit-active-pairs/Result.md). The latter follow from the same two-column calculation throughout this interval, using only the simultaneous hypotheses above. The comparison tests those algebraic inequalities in isolation.

* For the biased example $2\operatorname{tr}(M^2)-(\operatorname{tr}M)^2>0.0024$, excluding it as an endpoint tuple.
* For the uniform example the difference is negative. Yet the cyclic shifts of $(-1,2,2)/3$ form a winning basis for the three positive rays. Each cost before shifting is $1/18<\alpha$. Thus the combined tests miss a strict win.

These examples compare necessary conditions. Neither gives a counterexample to N22. At Hesse with uniform costs and weights, $L=0$ and $M$ is scalar, since each $G_iY_iG_i$ is the same linear combination of $I$ and $P_i$. The test has slack there. No unrestricted visibility improvement follows.

## Verification

Run `python3 -IS verify.py` and compare with [proof.log](proof.log). The checker uses rational arithmetic and Sylvester's criterion. Each entry of $L$ has degree at most two in visibility, each entry of $M$ at most four, and the gap has degree at most eight. Every other polynomial tested has degree at most three. Exact interpolation at nine points followed by the Bernstein convex hull bound verifies signs on the full interval. The matrix proof is analytic.

The optional NumPy discovery scripts are floating point. Run `python3 search.py` and `python3 model.py` for the initial random and simplified searches. The [simplified search](discovery.log) stops at price 2. The exact test uses price 2.2.
