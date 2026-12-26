# A finite-limit theorem for continuous nonlinearities and the constrained control problem

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/analysis/bucharest-wave2-upb-ase-utcb-ifin-2-covei-2018/report) · Proposed proof

## Abstract

For $N\geq3$, consider positive entire solutions of $\Delta u=a h(u)+b g(u)$ with a prescribed finite limit at infinity. Suitable radial coefficient classes permit an existence and uniqueness argument with continuous nonlinearities. A translation in the radial variable gives the comparison needed when the negative slope of $g$ is uncontrolled. The application to the constrained control problem is treated separately from the boundary value problem.

## Introduction

### The problem

A radial construction gives conditions under which a positive solution on all of space approaches a finite value at infinity. This paper tracks how the sign of the nonlinear term affects the argument and which additional constraints are needed for the production-planning application.

### Method

The coefficients can be supported in separate radial regions. The solution entering the outer annulus already carries the flux created in the inner region. Translating one radial solution gives a comparison that avoids a derivative of the nonlinearity.

## Problem and results

[Covei, arXiv:1801.02425, pp. 1, 6–9, open problem at the end of §3](https://arxiv.org/pdf/1801.02425) asks for *suitable conditions* on the coefficients, not for all nonnegative coefficients. For every \(N\ge3\), take the stated hypotheses h1), g1). Thus \(h\) is continuous and nondecreasing, vanishes at zero and is positive above zero. The continuous \(g\) vanishes at \(s_0>0\), is negative below and positive and nondecreasing above, and \(g(0+)=0\). No slope bound is imposed on \(g\).

Here are sufficient conditions with **both coefficients nontrivial**. Let \(a\ge0\) be a continuous radial function supported in \(r<1\), not identically zero. Let \(b_0\ge0\) be a nonzero \(C^1\) radial function supported in \(3<r<4\), and set \(b=\delta b_0\). Define
\[
 P_c(r)=\int_r^\infty t^{1-N}\int_0^t s^{N-1} c(s)\,ds\,dt.
\]
Assume \(h(s_0)P_a(0)<s_0/2\), possible by scaling \(a\). Then for **every sufficiently small** \(\delta>0\) there is exactly one positive entire \(C^2\) solution with prescribed limit \(\ell=s_0\) of
\[
                         \Delta u=a h(u)+b g(u).
\]
It is radial, and uniqueness includes nonradial competitors. This answers the existence-of-a-limit question, without asserting that no other prescribed limits can be solved. The candidate with the positive-part projection written in the paper is admissible and yields a unique strong state process, bounded logarithmic value and transversality. The unconstrained expression in the paper cannot in general be nonnegative or optimal for (3.3). Below the arguments also solve the actual model equation and give the optimal control for the constrained problem.

## Existence and bounds

For radial continuous compactly supported \(c\), \(-\Delta P_c=c\) with limit zero, including the origin by differentiating the integral. Clip the argument of both nonlinearities to \([s_0/2,s_0]\) by \(\pi\). On \(C[0,5]\) the map
\[
 v\longmapsto s_0-P_{a h(\pi v)+b g(\pi v)}
\]
is continuous with uniformly bounded equicontinuous image, since its derivative is bounded by \(Cr\) near zero and uniformly bounded elsewhere. Schauder on a sufficiently large ball gives a fixed point. Extend by the same formula outside this interval. On \(\{u>s_0\}\) the clipped equation has nonnegative right side. The maximum principle and limit \(s_0\) give \(u\le s_0\). The right side is now bounded above by \(a h(s_0)\), so
\[
                 s_0\ge u\ge s_0-h(s_0)P_a>s_0/2 .
\]
Clipping is inactive and the solution is classical. The identical bounds hold for any positive solution \(v\) tending to \(s_0\), by the maximum principle applied first above \(s_0\) and then to \(v-s_0+h(s_0)P_a\).

Write \(M=\max_{[s_0/2,s_0]}|g|\). On \(\{v>u\}\), \(\Delta(v-u)\ge-2M\delta b_0\) by monotonicity of \(h\). Apply the maximum principle to \(v-u-2M\delta P_{b_0}\) on this set and interchange \(v,u\). Hence
\[
                   \|v-u\|_\infty\le 2M\delta P_{b_0}(0).        \tag{1}
\]
The right side need not be zero. A separate argument is needed since \(g\) may have no finite lower one-sided Lipschitz bound.

## Uniqueness by shifting the radial variable in the annulus

Set \(t=r^{2-N}\) and write \(U(t)=u(r)\). Then
\[
 \Delta u=(N-2)^2r^{2-2N} U''(t),\qquad
 -U'(t)=\frac{1}{N-2}\int_0^r s^{N-1}\{a(s)h(u(s))+\delta b_0(s)g(u(s))\}\,ds .
\]
Thus on \(0<t<1\), \(U''=\delta B(t)g(U)\), where \(B(t)=r^{2N-2}b_0(r)/(N-2)^2\) is \(C^1\) supported strictly between 0 and 1. Uniformly for small enough \(\delta\),
\[
                       0<c\le -U'(t)\le C\quad (0<t<1)        \tag{2}
\]
by the positive lower bound \(h(s_0/2)\int_0^1 s^{N-1}a(s)\,ds\) on the first flux integral. Choose \(0<L<R<T<1\) with \({\rm supp}\,B\subset(L,R)\). Use
\[
             \varphi(t)=1+\int_0^t(T-s)_+^2 ds .
\]
It is positive, bounded, concave, constant above \(T\), and \(-\varphi''\) is bounded away from zero on \([L,R]\). Let \(c_L=-U'(L),c_R=-U'(R)\). For signed \(|\tau|\le\tau_0\) define
\[
 W_\tau(t)=
 \begin{cases}
 U(t)+\tau c_L\varphi(t),&0<t<L,\\
 U(t-\tau\varphi(t)),&L\le t\le R,\\
 U(t)+\tau c_R\varphi(t),&t>R .
 \end{cases}
\]
Choose \(\tau_0>0\) independently of small \(\delta\) so the argument stays in \((0,1)\) on the middle interval, and near \(L,R\) stays in the corresponding affine portions of \(U\), as \(B\) vanishes on fixed collars. The pieces agree smoothly there. The function \(w_\tau(x)=W_\tau(|x|^{2-N})\) extends \(C^2\) through zero since the shift is constant there. It stays positive by reducing \(\tau_0\), and \(\partial_\tau W_\tau\ge c\) uniformly by (2).

On the middle interval put \(\psi=t-\tau\varphi(t)\). Then
\[
 W_\tau''-\delta B(t)g(W_\tau)=
 \delta\big((1-\tau\varphi')^2B(\psi)-B(t)\big)g(U(\psi))
                 -\tau\varphi'' U'(\psi).
\]
The first term is at most \(C_1\delta|\tau|\) in absolute value by the \(C^1\) bound on \(B\). The second has the sign of \(-\tau\), of magnitude at least \(c|\tau|\min_{[L,R]}(-\varphi'')\). Therefore the residual \(\Delta w_\tau-a h(w_\tau)-b g(w_\tau)\) is strictly negative for positive \(\tau\) and strictly positive for negative \(\tau\) there. The same strict signs hold on the remaining region \(0<t<T\) because both coefficients vanish off the middle interval there and \(\varphi''<0\).

By (1) and the uniform positive shift speed, \(w_{-\tau_0}<v<w_{\tau_0}\) for sufficiently small \(\delta\). Slide the upper barrier down to \(\tau=0\). A first contact at a positive parameter must occur at a finite point since its limit at infinity is \(s_0+\tau c_L\). For \(0<t<T\), the strict residual at equality contradicts the Laplacian inequality at a contact minimum of \(w_\tau-v\). On the inner region \(t\ge T\), including the origin, \(v-u\) would attain its positive maximum \(\tau c_R\varphi(T)\) in the larger open ball \(t>R\) (including zero in spatial coordinates). On the positive set in this ball it is subharmonic by monotonicity of \(h\) and absence of \(b\). The strong maximum principle propagates that maximum throughout the connected ball, impossible at \(R<t<T\) where the upper shift is smaller. The lower barrier is identical with the signs reversed and \(u-v\) in place of \(v-u\). This proves \(v=u\).

## Admissibility and the exact production equation

Write \(S=|\sigma|^2>0\) in the source's change of variable \(z=-2S\log u\), with \(U_{\rm val}=-z\). The constructed \(u\) is bounded away from zero and harmonic outside a ball with explicit radial tail \(s_0-Cr^{2-N}\). Thus \(z,\nabla z,D^2z\) are bounded globally. The componentwise candidate \(p^*=(-\nabla z/2)_+\) is bounded, nonnegative and globally Lipschitz. Equation (3.2) with this drift has a unique strong solution by the Lipschitz SDE theorem. Its second moment is \(O(1+t^2)\) by bounded drift and Brownian variance, so (3.1) is finite. It follows that the requested bounded value and derivative estimates, and (3.4) follows immediately from \(\|U_{\rm val}\|_\infty<\infty\). Admissibility alone does not assert optimality for a cost not used in specifying \(a,b,h,g\).

For the *specific* transformed production PDE in §3, put \(A=S^{-2},\,B_*=2\alpha/S\), and let \(k>0\) solve \(4k^2+B_*k=A\). The unique positive finite-limit solution of
\[
               \Delta u=A|x|^2u+B_*u\log u
\]
is \(u_*(x)=\exp(-k|x|^2-2Nk/B_*)\), by substitution and the following uniqueness argument. A positive limit would give \(\Delta u\ge c|x|^2\) outside a ball, contradicting boundedness on integrating twice the equation for spherical averages. Thus the limit is zero. Put \(V=\Delta u_*/u_*+B_*\). Convexity of \(s\log s\) gives \((-\Delta+V)(u-u_*)\le0\). For small \(\epsilon>0\), \((-\Delta+V)(u_*+\epsilon)=B_*u_*+\epsilon V>0\) everywhere since \(V<0\) only in a bounded set. A positive maximum of \((u-u_*)/(u_*+\epsilon)\), which tends to zero at infinity, contradicts the product rule and these inequalities. Thus \(w=u/u_*\in(0,1]\). It solves
\[
             {\rm div}(u_*^2\nabla w)=B_*u_*^2w\log w.
\]
Test against \((w-1)\eta_R^2\) with the usual cutoff equal to one on the radius-\(R\) ball, zero beyond \(2R\), \(|\nabla\eta_R|\le C/R\). Integration by parts and \((w-1)w\log w\ge0\) give
\[
             \int u_*^2\eta_R^2|\nabla w|^2
             \le4\int u_*^2(w-1)^2|\nabla\eta_R|^2\to0 .
\]
Thus \(w\) is constant and equals one.

Here \(z_*=2Sk|x|^2+4SNk/B_*\). Its unprojected feedback \(-2Skx\) violates (3.3) on positive inventory coordinates. No nonconstant radial \(z\) on all of \(\mathbb R^N\) can have all partial derivatives nonpositive, by reflection. The projected feedback \((-2Skx)_+\) is globally Lipschitz and \(x\cdot p^*(x)\le0\). Itô's formula bounds the second moment by \(|x|^2+St\). Thus the projected candidate is admissible and the quadratic bound yields (3.4). The paper's reduction of (3.5) to a full squared gradient is invalid on the whole state space with (3.3). The minimized Hamiltonian is \(-|(-\nabla z)_+|^2/4\). Moreover the generator of the displayed diagonal-noise SDE uses \(\frac12\sum\sigma_i^2\partial_{ii}\).

## Optimal feedback for (3.1)–(3.3) as written

For completeness the constrained problem itself admits a direct solution independent of the invalid reduction. Let \(\mathcal H\) be the Hilbert space of progressively measurable processes with squared norm \(\mathbb E\int_0^\infty e^{-\alpha t}|p(t)|^2dt\), and \(K\) its closed convex cone of componentwise nonnegative processes. These include all candidates of finite cost in the source's completed Brownian filtration up to equality almost everywhere. Write \(Tp(t)=\int_0^t p(s)\,ds\), \(D_t=(\sigma_i W_i(t))_i\). By Young's inequality after weighting by \(e^{-\alpha t/2}\), \(\|T\|\le2/\alpha\). For every initial \(x\), minimize
\[
        J_x(p)=\|p\|^2+\|x+D+Tp\|^2,\qquad p\in K .
\]
There is a unique minimizer \(p_x\) by coercivity, weak lower semicontinuity and strict convexity. This is also a constructive characterization: it is the fixed point of projection onto \(K\) after a gradient step for \(J_x/2\) of size \(1/(1+4/\alpha^2)\). The linear part before projection is a contraction by \(I\le I+T^*T\le(1+4/\alpha^2)I\). The variational inequalities at \(x,x'\), tested against each other's minimizers, yield
\[
 \|p_x-p_{x'}\|^2+\|T(p_x-p_{x'})\|^2
       \le \|x-x'\|_{\mathcal H}\,\|T(p_x-p_{x'})\|.
\]
Thus \(x\mapsto p_x\) is Lipschitz in \(\mathcal H\). With \(Y^x=x+D+Tp_x\), the value \(V(x)=J_x(p_x)\) satisfies
\[
                \nabla V(x)=2\mathbb E\int_0^\infty e^{-\alpha t}Y^x_t\,dt .
\]
Indeed bound the value increment from above and below by using the old and new optimizers in the respective costs, then apply the Lipschitz estimate. In particular \(\nabla V\) is globally Lipschitz. The variational inequality in \(\mathcal H\) gives
\[
 p_x(t)=\left[-\mathbb E\left(\left.
      \int_t^\infty e^{-\alpha(s-t)}Y^x_s ds\right|\mathcal F_t\right)\right]_+
                                                        \tag{7}
\]
almost everywhere, since the conditional integral is \(T^*Y^x\) by Fubini.

For a fixed deterministic \(t\), condition on the past Brownian path and use the independent future increments. For almost every past the remaining control is a progressive control of finite weighted norm for initial state \(Y^x_t\). Its conditional cost is at least \(V(Y^x_t)\), with equality only at that state's unique optimum. Equality must hold. To see the required measurable replacement directly, round \(Y^x_t\) to a lattice of mesh \(1/j\), and for each of the countable rounded values use its optimizer on the new increments. The dependence of the optimizer in \(\mathcal H\) is Lipschitz, so these replacements have conditional control norm error \(O(1/j)\) from the respective optimal norms in process space and their expected remaining costs converge to \(\mathbb E V(Y^x_t)\) by Cauchy–Schwarz. Here \(\mathbb E|Y^x_t|^2<\infty\) follows from the local \(L^2\) norm. This conditioning argument can be performed on the canonical Brownian path space, since adapted processes in the completed natural filtration have such representatives by approximation by simple adapted processes. Strict improvement would contradict optimality by splicing at \(t\). Hence the conditional expectation in (7) equals \(\nabla V(Y^x_t)/2\) for almost every \(t\). The feedback
\[
                         p(y)=(-\nabla V(y)/2)_+
\]
therefore gives the optimal process. Its global Lipschitz bound gives a unique strong solution. Finally \(0\le V(y)\le C(1+|y|^2)\) by the zero control. For any finite-cost control \(e^{-\alpha t}\mathbb E|Y_t|^2\to0\). Indeed \(e^{-\alpha t/2}\|\int_0^t p(s)ds\|_{L^2(\Omega)}\) is bounded by convolution of \(e^{-\alpha t/2}1_{t\ge0}\) with the \(L^2\) function \(e^{-\alpha s/2}\|p(s)\|_{L^2(\Omega)}\), tending to zero by splitting off a small \(L^2\) tail. The Brownian contribution also tends to zero. This proves transversality for the true value.

In fact the projected Gaussian candidate generally differs from the optimum. For \(\sigma_i\ne0\) and initial state zero the optimal \(i\)-th control is not identically zero. Otherwise the variation by \(1_{[0,1]}(-\sigma_i W_i)_+\) in that coordinate has strictly negative first derivative by (7)'s adjoint formula with \(Y_i=\sigma_iW_i\). Hence \(\partial_i V(0)>0\) by the displayed gradient representation and \(\mathbb E Y^0_i(t)=\int_0^t\mathbb E p_{0,i}(s)ds\). By continuity the optimal feedback is zero in this coordinate near zero, unlike the projected Gaussian on negative coordinates there. Starting in that open region the difference persists for positive time by path continuity and uniqueness of the optimizer.

## Verification and scope

Check the annular residual by differentiating \(U(t-\tau\varphi(t))\) twice. A direct difference maximum principle fails when \(g\) has arbitrarily steep negative slopes. The horizontal shift avoids differentiating \(g\). The result gives explicit sufficient classes as requested, not uniqueness for arbitrary overlapping coefficients. A next extension would allow overlap of the two supports under a controlled flux condition.

## References and supporting material

Dragos-Patru Covei, *Symmetric solutions for a partial differential elliptic equation that arises in stochastic production planning with production constraints* (2018), [arXiv:1801.02425](https://arxiv.org/abs/1801.02425).

[Problem statement](../problem.md) · [Earlier material](../README.md)
