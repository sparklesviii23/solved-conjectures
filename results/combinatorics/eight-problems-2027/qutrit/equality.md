# Equality in the four-outcome bound

**Theorem.** Up to simultaneous unitary conjugation and outcome permutation, the only qutrit POVM with at most four outcomes and projective simulation visibility exactly $V_*$ is
$$
E_f=F+(1-b_*)H,\qquad E_j=\tfrac13 P((1,\sqrt{b_*}\,\omega^j,0)^T),\quad j=0,1,2.
$$
Here $P(x)=xx^*$, $F,H$ are the third and second coordinate projectors, $\omega=\exp(2\pi i/3)$ and $b_*$ is the root from [the family proof](four.md). This argument uses the strict margins in the proof of [the universal four-outcome bound](angular.md).

## Supporting costs

At most three nonzero effects give visibility at least $.844$. Otherwise separation at $.844$ would give an extreme optimizing measurement with no rank-three effect, and at most one effect of rank two. Its total rank is at most four, so splitting the effects contradicts [the four-ray lemma](rays.md). Adding or deleting zero labels does not change simulability, since a positive-probability projective experiment cannot use a label whose average effect is zero.

Take a four-outcome measurement $E$ at equality. In the affine space of Hermitian tuples summing to identity the convex hull of labelled bases has nonempty interior. Indeed it contains every depolarized POVM at $V_*>0$ and this linear depolarization is invertible. The point $D_{V_*}(E)$ is on its boundary by continuity and the definition of visibility. Take a nonconstant supporting functional, minimized there. Let its coefficient matrices be $C_i$. The same point minimizes that functional over all depolarized measurements at $V_*$.

By semidefinite duality, minimizing $\sum_i\operatorname{tr}(D_{V_*}(C_i) E_i)$ on POVMs gives a common shift $Y$ with
$$
A_i=D_{V_*}(C_i)-Y\succeq0,\qquad A_i E_i=0.
$$
Strict primal feasibility holds at four equal effects. Writing $\alpha=(1-V_*)/3$, the shifted matrices $A_i-\alpha\operatorname{tr}(A_i)I$ are $V_* C_i$ up to a common matrix, so shifted loss is nonnegative on every labelled basis and zero at $D_{V_*}(E)$. All costs have positive trace. Indeed if one were zero, using that label twice and a kernel column of any other nonzero cost once would give strictly negative loss. The kernels are nontrivial since all effects are active, and all costs cannot vanish by nonconstancy.

Choose an extreme POVM $X$ in the minimizing face. It is extreme among all POVMs. As above, total rank at most four would give strictly negative loss since $.844>V_*$ and every cost has positive trace. Thus the ranks are $(2,1,1,1)$, with rank two at $f$. Normalize $A_f$ to the projector onto the first coordinate, just as in [the reduction](reduction.md). Every ordinary ray has nonzero first coordinate. Otherwise it lies in the support of $X_f$ and a small two-sided transfer contradicts extremality. Hence no perturbation or limiting argument is needed in applying the pair tests.

## Strictness away from the trine

All binary exclusions at radius at most $.658$ are strict because the checks use a smaller noise coefficient than $\alpha$. So is the spectral exclusion at $\lambda_{\min}(T)\ge.381$. In the full-rank transverse case all noncentral certificates use a smaller coefficient as well. In the central lift $v>0$ since $k<1$. The strict flag improvement then gives strictly negative loss. This rules out the full-rank case.

For singular $T$ the three ordinary rays lie in a common plane containing the first axis. In the notation of [the planar proof](planar.md), each cost after dephasing the spare line has **positive** price $d_i$ on its planar complement. If it vanished, taking the first coordinate at that label and assigning both remaining columns to $f$ would contradict nonnegative loss. Dephasing preserves nonnegativity because applying the common sign flip to any basis yields another basis.

Apply the planar selection argument. Every noncentral test has strict loss improvement, so the first two labels in decreasing order of $p_i r_i$ must use the critical patch. To be precise, if the last row of the planar table is used instead, that row has no critical patch and is already strict. The positive definite Hessian and zero gradient in the critical patch force $h=k'=0$, where $k'$ is the half-difference of the two radii. Otherwise $J>0$ gives strict flag improvement. Thus both radii equal $R=\sqrt{b_*}$. Their negative cosine must be exactly $1/2$. For a larger angle the coherence strictly exceeds its value at $\phi=\pi/3$ by the strict comparison of arc endpoints in the curvature check and the chord bound. This gives strict improvement at the positive planar prices.

Now $1\le z\le 2d=1$ gives $z=t=1$. The three transverse phases are equally spaced and all $p_i r_i$ coincide. The third radius satisfies
$$
r_3-1/r_3\le2(1/R-R)<1.9-1/1.9,
$$
using $.7237<R<.7238$. Hence $Rr_3<1.58$ and $R<.92$. The first row of the planar table applies to labels one and three. The same strictness argument forces $r_3=R$. Thus $p_i=1/3$ and $X$ is exactly the claimed measurement in appropriate coordinates.

## Uniqueness in the supporting face

It remains to show that the original $E$ cannot be a different point in this face. Use the attaining simulation of $D_{V_*}(X)$ in the family proof. Each positive-mass experiment in it has zero shifted loss, since all losses are nonnegative. For each ordinary label $i$ there is a binary experiment at that label with unit column $b$ in the ordinary plane, and the other two labels both $f$. In aligned real coordinates write $b=(\cos\theta,\sin\theta,0)$ and the contact at angle $\lambda=\arctan R$. The family formulas give $0<\theta<\lambda<\pi/2$ by positivity of the binary squares and $z/y<b_*$ in that proof. The latter follows directly from the isolating box.

The binary loss is stationary under every variation of $b$. Varying toward the spare line with either real or imaginary amplitude shows that $A_i$ has no coupling between that line and $b$, since $A_f$ has none. It already annihilates the contact, independent of $b$. Thus it is block diagonal, with entries $d_i$ on the planar complement and $h_i$ on the spare line. Its binary loss as a function of angle $s$ is
$$
\sin^2 s+d_i\sin^2(\lambda-s)-\alpha(2+d_i+h_i).
$$
Stationarity at $\theta$ determines $d_i$ uniquely since $\sin(2(\lambda-\theta))>0$. Zero loss then determines $h_i$ uniquely. The matching witness of the family proof satisfies the same equations with the same flag normalization and has both prices strictly positive. Consequently each ordinary kernel is exactly the contact ray.

By $A_i E_i=0$ the ordinary effects of $E$ have these same directions, and its flag effect annihilates the first coordinate. The first row of the identity resolution forces the three real weights to sum to one and their weighted phase sum to vanish. For the trine the unique solution is $1/3$ each. The flag effect is determined by subtraction, giving $E=X$. Conversely the matching witness attains the claimed value.
