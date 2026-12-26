# Subcritical nonlocal convection need not admit any fixed asymptotic profile

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/analysis/bucharest-analysis-6-ignat-2013/report) · Proposed counterexample

## Abstract

Fix $d\geq1$ and $1<q<1+1/d$. For the equation $u_t=J*u-u+G*u^q-u^q$, the construction uses Gaussian diffusion and initial data, and a smooth symmetric probability density $G$ with finite first moment. Two sequences of scales yield incompatible asymptotic behavior. No single integrable profile approximates the solution in $L^1$ under arbitrary time-dependent invertible affine changes of variables.

## Introduction

### The problem

A spreading solution can look different at different observation scales. The proposed example produces incompatible limiting shapes along two sequences of scales. This rules out a single fixed asymptotic profile under the general subcritical assumptions.

### Method

An affine change of variables can alter the spread of a density while preserving its mass. The construction compares subsequences after allowing this freedom. The obstruction comes from the resulting shapes of the distributions.

## Problem and results

[Ignat, Ignat and Stancu-Dumitru, arXiv:1301.6019v3](https://arxiv.org/pdf/1301.6019), pp. 1, 3–5, (1.1), (H0)–(H3), (1.5)–(1.6), ask about first-term asymptotics below the critical exponent. In the sense of a fixed profile as in (1.6), **no general result of this kind holds**, even allowing anisotropy and changes of frame. In fact for *each* \(d\ge1,\ 1<q<1+1/d\), there exist smooth symmetric probability densities \(J,G,\phi\), with \(J\) and \(\phi\) standard Gaussian and \(\int |z|G(z)\,dz<\infty\), such that for
\[
 u_t=J*u-u+G*u^q-u^q,\qquad u(0)=\phi ,
\]
there are **no** \(f\in L^1\), invertible real matrices \(A_t\) and vectors \(b_t\) with
\[
 \left\|u(t)-|\det A_t|^{-1}f\big(A_t^{-1}(\cdot-b_t)\big)\right\|_1\longrightarrow0 .
\]
This covers any putative mass-preserving self-similar first term, even if its shape is allowed to depend on the entire kernel. It also explains why the local-convection theorem for a derivative of \(u^q\) does not suffice.

## Scaling and estimates

Write \(\beta=2-d(q-1)\in(1,2)\), \(a=1-\beta/2\in(0,1/2)\). Throughout the proof take positive unit mass, so the solution is nonnegative with mass 1 by the source's well-posedness result (or comparison in the integral equation and integration). Let \(v_\lambda(s,x)=\lambda^d u(\lambda^2 s,\lambda x)\). The heat bound gives
\[
 \|v_\lambda(s)\|_2^2\le C s^{-d/2},\qquad
 \|v_\lambda(s)^q\|_1\le C s^{-a}.
\]
For completeness, \(Y=\|u\|_2^2\) has derivative at most \(-2(2\pi)^{-d}\int(1-\widehat J)|\widehat u|^2\) by Hölder and Young on the nonlinear term. Here the transform uses \(e^{-ix\cdot\xi}\). The symbol \(1-\widehat J\) dominates \(c\min(1,|\xi|^2)\), by the Gaussian formula, or for general (H0)–(H3) by the positive definite covariance, strict inequality off zero and the Riemann–Lebesgue lemma. As \(|\widehat u|\le1\), choose the ball of Fourier volume \((2\pi)^d Y/2\) and use the symbol bound outside it. Thus \(Y'\le-cY^{1+2/d}\), with \(c\) depending also on the initial norm. Scaling and interpolation prove the bounds.

Put
\[
 D_\lambda(\xi)=\lambda^2(1-\widehat J(\xi/\lambda)),\quad
 L_\lambda(\xi)=\lambda^\beta(1-\widehat G(\xi/\lambda)).
\]
The exact Fourier variation-of-constants identity is
\[
 \widehat v_\lambda(s,\xi)=e^{-sD_\lambda(\xi)}\widehat\phi(\xi/\lambda)
 -L_\lambda(\xi)\int_0^s e^{-(s-r)D_\lambda(\xi)}
               \widehat{v_\lambda(r)^q}(\xi)\,dr. \tag{1}
\]
The integral is absolutely bounded by \(C s^{1-a}\).

## Alternating scales

Let \(J=\phi\) be the standard Gaussian density, \(e=e_1\), \(R_j=2^{2^j}\), \(w_j=R_j^{-\beta}\) for \(j\ge1\). Take
\[
 G=(1-\sum_j w_j)J+\tfrac12\sum_j w_j
       \big(J(\cdot-R_j e)+J(\cdot+R_j e)\big).
\]
The weights sum to less than 1, and \(\sum w_jR_j<\infty\). Thus (H0)–(H3) all hold and \(G\) has zero drift. It follows that
\[
 L_\lambda(\xi)=\lambda^\beta(1-e^{-|\xi|^2/(2\lambda^2)})
 +e^{-|\xi|^2/(2\lambda^2)}\sum_j(\lambda/R_j)^\beta
                       (1-\cos(R_j\xi_1/\lambda)).
\]
It is nonnegative and at most \(C|\xi|^\beta\) uniformly. Indeed split the sum at \(R_j=\lambda/|\xi|\), using \(1-\cos z\le\min(z^2/2,2)\) and geometric summation. Moreover for each fixed \(\xi\),
\[
 L_{R_n}(\xi)\to1-\cos\xi_1,\qquad
 L_{\sqrt{R_nR_{n+1}}}(\xi)\to0 .
\]
For the first limit the earlier terms cost \(O_\xi((R_{n-1}/R_n)^{2-\beta})\) and the later terms \(O((R_n/R_{n+1})^\beta)\). For the second use the same bounds with nearest scales \(R_n,R_{n+1}\) and intermediate denominator. The Gaussian term vanishes since \(\beta<2\).

Since \(D_\lambda(\xi)\to|\xi|^2/2\), (1) at \(s=1\) proves weak convergence to the standard Gaussian on the intermediate scales. For \(0<s\le1,\ \lambda\ge1\), (1) also gives
\[
 |1-\widehat v_\lambda(s,\xi)|\le C(|\xi|^2+|\xi|^\beta).
\]
This proves uniform tightness. For instance average the real part of \(1-\widehat v\) against a centered normal frequency of covariance \(\epsilon^2 I\), obtaining the integral of \(1-e^{-\epsilon^2|x|^2/2}\) against \(v\), uniformly small as \(\epsilon\downarrow0\). At \(s=1\) any weak limit has an \(L^2\) density by the uniform \(L^2\) bound.

To show the other subsequence cannot have a Gaussian limit, denote the integral in (1) at \(s=1\) by \(I_\lambda(\xi)\). There are constants \(c,\epsilon>0\) with \(\Re I_\lambda(\xi)\ge c\) for every \(|\xi|<\epsilon,\lambda\ge1\). Indeed tightness puts at least half the mass in a common ball, so Hölder gives \(\int v_\lambda(r)^q\ge c_0>0\) for \(1/2\le r\le1\). Thus \(I_\lambda(0)\ge c_0/2\). The portion \(0<r<\delta\) is uniformly \(O(\delta^{1-a})\). On \([\delta,1]\) the \(q\)-th powers are uniformly tight by interpolation of the small \(L^1\) tail with the uniform \(L^2\) bound, since \(q<2\). Their transforms are therefore equicontinuous at zero, and so are the exponentials as \(D_\lambda(\xi)\le|\xi|^2/2\). This proves the claim.

Take any weakly convergent subsequence at \(\lambda=R_n\). Its characteristic function agrees with \(e^{-|\xi|^2/2}\) whenever \(\xi_1\in2\pi\mathbb Z\), but has strictly smaller real part for \(0<|\xi_1|\le|\xi|<\min(\epsilon,2\pi)\), by (1). The limit is symmetric about zero by symmetry and uniqueness of the solution. A centered Gaussian with this agreement must have covariance \(I\). Indeed the plane \(\xi_1=0\) determines the transverse block, and \(\xi_1=2\pi\) determines the first variance and all cross terms. In dimension one the latter point alone determines the variance. The strict inequality excludes that Gaussian.

## Why no change of scale works

If the asserted \(L^1\) approximation held, \(f\) would be a probability density by positivity and mass. In the two subsequences just exhibited the limiting laws of \(v_\lambda(1)\) would be weak limits of affine images of the same law \(f\,dx\) under \(x\mapsto A_{\lambda^2}x/\lambda+b_{\lambda^2}/\lambda\). Each such full-dimensional limit is an invertible affine image of \(f\,dx\). To see this, if the matrices were unbounded in norm, project the tight image measures onto corresponding top left singular vectors. With probability at least \(1/2\) their preimages would lie in slabs with widths tending to zero. This is impossible for a density, uniformly in direction and center, by discarding a small tail outside a ball and using absolute continuity of the integral inside the ball. Bounded matrices and tightness force bounded translations. Extract a convergent subsequence of both. The limiting matrix is invertible since the limiting law has a density. The Gaussian limit therefore forces \(f\) Gaussian, contradicting the non-Gaussian limit. This proves the negative result.

## Exact criterion for the heat term

There is also a sharp positive statement. For general (H0)–(H3), nonnegative bounded integrable data of mass 1 and the same subcritical range, let \(H_t\) have Gaussian covariance \(t\int zz^\top J(z)\,dz\). Then
\[
 \|u(t)-H_t\|_1\to0
 \quad\Longleftrightarrow\quad
 \int zG(z)\,dz=0,\quad
 \int_{|z|>R}G(z)\,dz=o(R^{-\beta}). \tag{2}
\]
For necessity use (1) at \(s=1\). Heat convergence at each rescaled time \(r>0\) gives \(v_\lambda(r)\to H_r\) in \(L^1\), hence in \(L^q\) by the \(L^2\) bound. Thus along any \(\xi_\lambda\to\xi\) the time integral tends to the strictly positive integral with the limiting quadratic symbol and \(\widehat{H_r^q}(\xi)>0\), by dominated convergence. Hence \(L_\lambda\to0\) uniformly on compact sets by sequential compactness, i.e. \(1-\widehat G(\eta)=o(|\eta|^\beta)\). Differentiating at zero gives zero mean. Averaging the real part over \(\eta=\xi/R,\ |\xi|\le1\) proves the stated tail bound, since the average of \(1-\cos(\xi\cdot w)\) is bounded below for \(|w|\ge1\) by continuity, strict positivity and the Riemann–Lebesgue lemma.

For sufficiency let \(S_t=e^{-t}\sum t^nJ^{*n}/n!\) with zeroth power \(\delta_0\). For \(t\ge1\) write \(S_t=P_t+E_t\), nonnegative measures with \(\|E_t\|_{\rm TV}\le C e^{-ct}\), \(\|\nabla^j P_t\|_1\le C t^{-j/2}\) for \(j=1,2\). Here is a verification. The convolution of \(\min(J,1)\) with itself is continuous and positive near zero by symmetry and \(L^2\) translation continuity. Thus a pair of jumps has law dominating a fixed positive multiple of a smooth probability density \(k\) proportional to the square of a compact bump. In the Poisson sum, split pairs independently according to this mixture. Except on an exponentially small event there are at least \(ct\) copies of \(k\) by the Poisson and binomial tail bounds (one can also require at least two by increasing the constant for bounded times). For \(l\) such copies, \(\|\nabla k^{*l}\|_1\le C/\sqrt l\) by differentiating each factor in turn and averaging. The resulting signed measure is the pushforward under summation of the product law weighted by the average of \(l\) independent scores \((\nabla k/k)(X_i)\), centered and square-integrable by the square construction. Splitting into two groups gives the second derivative estimate.

Put \(R=\sqrt t\). Taylor's formula and the zero mean bound the norm of \(P_t*(G-\delta_0)\) by a constant times
\[
 R^{-2}\int_{|z|\le R}|z|^2G(z)\,dz
 +R^{-1}\int_{|z|>R}|z|G(z)\,dz
 =o(R^{-\beta})
\]
by integrating the tail in (2), since \(1<\beta<2\). The exponential remainder is negligible. Duhamel now gives
\[
 \|u(t)-S_t*\phi\|_1\le
 \int_0^t\|S_{t-s}*(G-\delta_0)\|_{\rm TV}\,\|u(s)^q\|_1\,ds=o(1)
\]
by \(s=t\sigma\), with integrable majorant \(C(1-\sigma)^{-\beta/2}\sigma^{-a}\) because \(\beta/2+a=1\). Finally the linearly rescaled \(S_t\) converges weakly to \(H_1\) by its characteristic function. The rescaled densities of \(P_t\) are tight with bounded \(W^{1,1}\) norm, hence precompact in \(L^1\) by translation compactness. This upgrades the convergence to total variation. Convolving with the rescaled initial density preserves convergence by translation continuity of \(H_1\). This proves (2). The corresponding normalized \(L^p\) convergences for finite \(p\) follow by interpolation with (1.5) at any larger finite exponent.

## Verification and limitations

A finite first moment alone does not control the amplified centered term \(\lambda^\beta(1-\widehat G(\xi/\lambda))\). The earlier finite-\(\beta\)-moment argument only supplied sufficiency. The counterexample disproves a fixed-profile answer under the stated hypotheses. It does not classify time-dependent expansions without a single profile, or separately settle the subclass with nonzero drift. A further problem for that subclass is an anisotropic limit with finite second moments in directions transverse to the drift. For a direct check, substitute the displayed Gaussian mixture in (1). No numerical limiting extrapolation is used.

## References and supporting material

Liviu I. Ignat, Tatiana I. Ignat, Denisa Stancu-Dumitru, *A compactness tool for the analysis of nonlocal evolution equations* (2013), [arXiv:1301.6019](https://arxiv.org/abs/1301.6019).

[Problem statement](../problem.md) · [Earlier material](../README.md)
