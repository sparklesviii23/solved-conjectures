# A two-step positivity test with explicit linear solves

Start with normalized conditional blocks \(Q_{iT}=(1-\eta)P^{\rm polar}_{iT}+\eta I/3\), using \(\eta=3/20\) for the numerical stress test. Only positive-mass triples occur. For each step, determine the traceless Hermitian corrections \(D_{iT}\) from
\[
 \underset{D}{\rm minimize}\quad
 \sum_T m_T\sum_{i\in T}
 \|Q_{iT}^{-1/2}D_{iT}Q_{iT}^{-1/2}\|_F^2
\]
subject to zero sum on each triple and the **exact prescribed label marginals for \(Q+D\)**. The objective is quadratic with positive-definite coefficients. The eight independent Hermitian coordinates of eight independent label potentials give a \(64\times64\) linear system after small inversions within each triple. Existence follows from the connected co-occurrence graph. The scalar correction in the original proposal uses the identity in place of these matrix-dependent coefficients. Here shrinking an eigenvalue that is already small costs more.

Define
\[
 \rho(Q)=\max_{T,i}\lambda_{\max}(-Q_{iT}^{-1/2}D_{iT}Q_{iT}^{-1/2}).
\]
If \(\rho(Q)\le1\), use \(Q+D\). Otherwise take \(Q'=Q+3D/(4\rho(Q))\). The matrix inequalities \(Q'_{iT}\succeq Q_{iT}/4\) hold, as do the trace and triple equalities. Solve the same linear system with the new local coefficients and remaining marginal errors, and apply the test again. Thus a concrete sufficient analytic target for \(3/4\) is
\[
 \rho(Q)\le1\quad\text{or}\quad \rho\!\left(Q+\frac{3D}{4\rho(Q)}\right)\le1
 \quad\text{on every frame.}
\]
It only involves the prescribed frame, polar and matrix square roots, eigenvalues and two linear systems. The singular triples of an exactly degenerate frame carry zero mass. Uniform control as positive triple masses approach zero remains an issue.

## Evidence and its limits

* On the exact full-spark two-pair frame a related single step with \(\eta=1/5\) has a rigorously verified minimum normalized slot eigenvalue greater than \(1/125\). This proof encloses the formula itself. [Certificate](Certificate.md)
* With \(\eta=3/20\), 998 of 1,056 saved scout/descent cases passed on the first step and the other 58 passed on the second. The smallest accepted normalized eigenvalue was approximately \(0.0000877\); among the cases that required the second step it was approximately \(0.00966\). The counts include repeated control geometries. These are floating-point diagnostics. [Evaluation code](damped.py) · [All margins and step sizes](damped-scout.json.gz)
* Eighteen additional descents directly minimized the better of the first- and second-step minimum eigenvalues, starting from the least favorable two-step cases. In 1,458 evaluations the lowest value reached was approximately \(0.006080\), from a first raw step at \(-0.14667\) and a second at \(+0.006080\). Every descent endpoint passed within two steps. These are numerical values on this separate search. [Adversarial generation](attack_damped.py) · [Endpoint frames](two-step-attacks.json.gz)

The one-step quadratic form is the local Hessian of the negative log-determinant, restricted to the feasible affine directions. The proof challenge is to control the largest relative negative eigenvalue of the second correction. The determinant exchange bound controls label communication but alone gives a universal fixed-law visibility only \(13\sqrt3/112\). The displayed two-step inequality remains open.
