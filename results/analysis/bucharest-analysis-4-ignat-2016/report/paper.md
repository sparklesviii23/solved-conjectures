# Oleinik bounds for the Ignat–Ignat nonlocal convection model

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/analysis/bucharest-analysis-4-ignat-2016/report) · Proposed proof

## Abstract

For the nonlocal convection equation of Ignat and Ignat, jumps in the solution rule out a general pointwise upper bound on the spatial derivative. Under the stated kernel and data bounds the proposed replacement controls a spatial increment of length $h$ by $C|h|/(1+t)+C\exp(-ct)$. The estimate separates the contribution of the large-scale profile from the part that retains the initial discontinuity.

## Introduction

### The problem

A nonlocal flow can retain jumps, so a pointwise upper bound on the derivative may fail. A bound on differences between nearby values survives. It separates a term proportional to the distance between the points from an exponentially decaying error.

### Method

A bound proportional to the spatial increment alone would imply continuity at each positive time. The linear part of the evolution retains a decaying copy of the initial data. This accounts for a term independent of the increment.

## Quantifiers and result

The [question on p. 3 of Ignat and Ignat](https://arxiv.org/pdf/1609.03800) asks for analogues, local or nonlocal, of the Burgers upper derivative bound. Take equation (1.3) on \(\mathbb R\),
\[
 u_t=K*u-u+N(u),\qquad
 N(u)=G*u^2/4+u(G*u)/2,\qquad u(0)=\phi.
\]
Throughout \(K\in L^1\) is even, nonnegative, of mass one, \(G\) is odd with \(|G|\le C_G K\), and \(\phi\in L^1\cap L^\infty\) with \(m=\|\phi\|_\infty,\ C_Gm<1\). Signs of both the data and the restriction of \(G\) to the positive half-line are arbitrary. No moment or regularity hypotheses are needed for the following answer.

* An exact local Oleinik bound, even with a general finite right hand side depending on the data norms, is false.
* There are constants \(C,c>0\) depending on the kernels and the two norm bounds such that for every \(t\ge0\), \(h\in\mathbb R\),
  \[
  \|u(t,\cdot+h)-u(t,\cdot)\|_\infty
         \le C\frac{|h|}{1+t}+Ce^{-ct}.                              \tag{1}
  \]
  In particular every fixed spatial difference, or convolution against a zero-mass finite signed measure with finite absolute first moment, has an \(O(1/t)\) bound. This includes nonlocal slopes obtained by differentiating a fixed smooth compactly supported mollification.
* If \(B=\int zG(z)\,dz\) is absolutely defined and positive, there is \(T<\infty\) for the given data such that for \(t\ge T,\ h>0\), almost everywhere in \(x\),
  \[
        u(t,x+h)-u(t,x)\le \frac{h}{Bt}+Ce^{-ct}.                      \tag{2}
  \]
  The left side can be reversed for \(B<0\), using \(|B|\). In particular the derivative of a nonnegative smooth compactly supported unit-mass mollification is eventually at most \(1/(Bt)\) for \(B>0\), as shown below. This includes sign-changing kernels and the full smallness range of Theorem 1.1 of the paper. Neither the one-sided tail condition on \(G\) nor the waiting-time threshold from the earlier work is used.

The argument proves a little more about the coefficient in (2). All constants below may change from line to line. Write \(\Delta_z u(x)=u(x+z)-u(x)\).

## Jumps

Use the global existence and norm bounds of [Theorem 1.1](https://arxiv.org/pdf/1609.03800). The equation is an ODE in \(L^1\cap L^\infty\) with a locally Lipschitz polynomial right hand side. In
\[
 u_t=f-au,\qquad f=K*u+G*u^2/4,\quad a=1-G*u/2,
\]
both \(f,a\) are continuous in space by continuity of kernel translations in \(L^1\). The variation of constants formula shows that any initial one-sided jump persists with its initial size times \(\exp(-\int_0^t a(s,x)\,ds)\). For instance take a positive multiple of \(1_{[0,1]}\). The upward jump has size at least \(m e^{-(1+C_Gm/2)t}\). This rules out a distributional upper derivative bound and any increment estimate with right side continuous at \(h=0\) and vanishing there. The phenomenon also rules out a bound uniform over smooth approximations with the same norm bounds, by continuous dependence in \(L^1\) on bounded time intervals. Thus an error independent of \(h\) in (1) is necessary.

## Basic estimates and a frequency split

Put \(D^2=I-K*\) with nonnegative square root \(D\) on \(L^2\), and set \(E_j=\|D^j u\|_2^2,\ U=\|u\|_\infty\). Let \(d(\xi)=1-\widehat K(\xi)\), with Fourier phase \(e^{-ix\xi}\). It is bounded below by \(c\min(\xi^2,1)\). Near zero use the second moment on any bounded interval where it is positive and \(1-\cos s\ge c s^2\) for \(|s|\le1\); away from zero use strict positivity for a probability density and the Riemann–Lebesgue lemma.

Symmetrizing the nonlinear energy gives
\[
 \tfrac12 E_0'=-E_1-\tfrac1{24}\iint G(x-y)(u(x)-u(y))^3\,dx\,dy
               \le -(1-C_Gm/6) E_1 .
\]
Indeed \(\iint K(x-y)(u(x)-u(y))^2=2E_1\) and the cubic identity follows by expanding and using oddness. The frequency interval \(|\xi|<r\le1\) carries at most \(C r\|\phi\|_1^2\) of the squared norm. Outside it \(d\ge c r^2\). Taking \(r\) proportional to \(E_0\) with small proportionality depending on the norm bounds gives \(E_1\ge c E_0^3\), hence
\[
 E_0(t)\le C(1+t)^{-1/2},\qquad
 \int_t^\infty E_1(s)\,ds\le C(1+t)^{-1/2}.                         \tag{3}
\]
Zero data may simply be omitted. Also \(U(t)\to0\), uniformly at fixed norm bounds. Approximate \(K,G\) in \(L^1\) by bounded compactly supported functions. The approximants convolved with \(u,u^2\) tend uniformly to zero by (3) and \(\|u^2\|_2\le m\|u\|_2\). Thus \(\|f\|_\infty\to0\), and \(a\ge1-C_Gm/2>0\) gives the assertion.

Fix a smooth real even frequency cutoff equal to one near zero and supported in \([-2,2]\). Denote its multiplier by \(P\), and \(Q=I-P\). The argument requires
\[
                \|Qe^{-sD^2}\|_{\infty\to\infty}\le C e^{-\nu s}
                  \quad(s\ge0).                                     \tag{4}
\]
Here is a proof compatible with rough kernels. On the support of the symbol of \(Q\), \(d\ge b>0\), with \(b\le1\). Choose a smooth compactly supported real even \(K_0\) with \(\|K-K_0\|_1<b/8\). The factor \(e^{s(K-K_0)*}\) costs at most \(e^{bs/8}\) in operator norm. For the other factor separate \(e^{-s}Q\). The remaining multiplier
\[
   \widehat Q(\xi)\big(e^{s(\widehat K_0(\xi)-1)}-e^{-s}\big)
\]
has \(H^1_\xi\)-norm at most \(C(1+s)e^{-7bs/8}\), by the integral mean value formula, rapid decay of \(\widehat K_0\) and its derivative, and the support gap. Its inverse Fourier transform is in \(L^1\) with the same bound up to a constant by Plancherel and Cauchy–Schwarz. This proves (4). Here \(\widehat Q\) denotes the multiplier symbol.

By the one-dimensional Sobolev inequality,
\[
            \|Pu\|_\infty^2\le C\|u\|_2\|Du\|_2.
\]
Consequently \(\int_R^{2R}\|Pu\|_\infty^2\le C\) for \(R\ge1\) by (3) and Cauchy–Schwarz. On the same interval Duhamel and (4) give
\[
   \|Qu(t)\|_\infty\le C e^{-\nu(t-R)}m+
        C\int_R^t e^{-\nu(t-s)}U(s)^2\,ds .
\]
Take \(L^2\) in time and use Young's inequality. Since \(\sup_{s\ge R}U(s)\to0\), the term involving \(U^2\) is absorbed into the left of the estimate for \(\|U\|_{L^2(R,2R)}\) once \(R\) is large. Thus
\[
                        \int_R^{2R} U^2\le C\qquad(R\ge1).            \tag{5}
\]

## Two levels of spatial energy

Use the notation
\[
        \Gamma(x)=\int K(z)|\Delta_z u(x)|^2\,dz.
\]
Then \(\|\Gamma\|_1=2 E_1\) and
\[
      \iint K(z)K(w)\|\Delta_z\Delta_w u\|_2^2\,dz\,dw=4 E_2
\]
by Plancherel. A useful interpolation estimate is
\[
                         \|\Gamma\|_2\le C U\|D^2u\|_2.              \tag{6}
\]
For its proof write \(\int\Gamma^2=\iint K(z)\Gamma(x)(\Delta_z u(x))^2\,dx\,dz\) and transfer one difference by translation. This gives
\[
  2\int u\Gamma D^2u+
  \iint K(z)u(x)[\Gamma(x-z)-\Gamma(x)]\Delta_z u(x-z)\,dx\,dz .
\]
In the second integral expand the bracket as
\[
     \int K(w)\,[\Delta_wu(x-z)+\Delta_wu(x)]\,
                             \Delta_{-z}\Delta_wu(x)\,dw .
\]
Cauchy–Schwarz in \(x,z,w\) with weights \(K(z)K(w)\) bounds its absolute value by \(CU\|D^2u\|_2\|\Gamma\|_2\). Indeed the square of the remaining factor is bounded after integration by a constant times \(\int\Gamma^2\). For the term at \(x-z\) change variables to \(x-z\), and for the term at \(x\) use evenness of \(K\) and \(\Delta_z u(x-z)=-\Delta_{-z}u(x)\). This proves (6). All quantities are finite for bounded \(L^2\) functions.

Because \(\int G=0\),
\[
   N(u)(x)=\tfrac14\int G(-w)\Delta_wu(x)[u(x+w)+3u(x)]\,dw .
\]
It follows that
\[
       \|N(u)\|_2\le C U\|Du\|_2,\qquad
       \|D N(u)\|_2\le C U\|D^2u\|_2 .                              \tag{7}
\]
For the second inequality apply \(\Delta_z\) to the displayed product. The term with the mixed difference is bounded in \(L^2(dx\,K(z)dz)\) by the mixed identity. The other term uses the product of \(\Delta_wu(x)\) with \(\Delta_z u(x+w)+3\Delta_z u(x)\). Jensen in \(w\) bounds its squared norm by \(C\int\Gamma^2\). For the shifted argument change variables to \(x+w\) and reverse \(w\). Now use (6).

Taking scalar products with \(D^2u,D^4u\), respectively, and using (7) gives
\[
                 E_j'\le - E_{j+1}+ C U^2 E_j,\qquad j=1,2.          \tag{8}
\]
All operators here are bounded on \(L^2\). By (5), \(E_j(t)\le C E_j(s)\) for \(t/2\le s\le t\), \(t\ge2\). Averaging for \(j=1\) using (3) gives \(E_1(t)\le C t^{-3/2}\). Integrating (8) for \(j=1\) then yields \(\int_{t/2}^t E_2\le C t^{-3/2}\) for \(t\ge4\), whence \(E_2(t)\le C t^{-5/2}\). In summary,
\[
                   \|D^j u(t)\|_2\le C(1+t)^{-1/4-j/2},
                                      \qquad j=0,1,2.                \tag{9}
\]
In particular
\[
       \|Pu\|_\infty\le C(1+t)^{-1/2},\qquad
       \|\partial_x Pu\|_\infty\le C(1+t)^{-1}                      \tag{10}
\]
by the low-frequency multiplier bounds and the same Sobolev inequality.

## Recovering increments of the original solution

For \(F(t)=\|Qu(t)\|_\infty\) on \(t\ge T_0\) the bound (4) gives
\[
 F(t)\le C m e^{-\nu(t-T_0)}
       +C\int_{T_0}^t e^{-\nu(t-s)}
                     [(1+s)^{-1}+F(s)^2]\,ds.
\]
Since \(F\to0\), take \(T_0\) so large that the last square times its coefficient is at most \(\nu F/2\). By the scalar convolution Gronwall inequality (multiply by \(e^{\nu t}\) and iterate), the resulting bound has kernel \(e^{-\nu(t-s)/2}\) against \((1+s)^{-1}\). Thus
\[
          \|Qu\|_\infty\le C(1+t)^{-1},\qquad U\le C(1+t)^{-1/2}.
\]
For \(F_h(t)=\|\Delta_h Qu(t)\|_\infty\) use
\(\|\Delta_h N(u)\|_\infty\le C U\|\Delta_h u\|_\infty\), by translation invariance and the quadratic formula. Repeat the argument with \(T_0\) enlarged so that \(C U\le\nu/2\). Now the forcing from \(\Delta_h Pu\) is at most \(C|h|(1+t)^{-3/2}\), and the starting norm is bounded independently of \(h\). This proves
\[
             F_h(t)\le Ce^{-ct}+C|h|(1+t)^{-3/2}.                    \tag{11}
\]
Extending the constants across the initial bounded time interval gives (1) by (10).

## The Burgers coefficient

If \(K\) has infinite second moment then \(d(\xi)/\xi^2\to\infty\) at zero by truncating the second moment. In this case \(\|\partial_x Pu\|_2=o(t^{-3/4})\). Indeed on a sufficiently small neighborhood of zero this norm is bounded by an arbitrarily small multiple of \(\|Du\|_2\), and on the rest of the cutoff support by a fixed multiple of \(\|D^2u\|_2\). The Sobolev estimate therefore gives \(\|\partial_x Pu\|_\infty=o(t^{-1})\), sufficient for (2) by (11).

Now let \(0<A=\int z^2K(z)\,dz/2<\infty\). The following calculation verifies the derivative limit directly, so no additional smallness or positivity near zero from the source's Theorem 1.3 is required. Write \(M=\int\phi\), and for \(\lambda\to\infty\) let
\[
  u_\lambda(t,x)=\lambda u(\lambda^2 t,\lambda x),\qquad
  v_\lambda(t,x)=\lambda(Pu)(\lambda^2 t,\lambda x).
\]
On every compact positive time interval, (9) gives uniform \(H^2_x\) bounds on \(v_\lambda\). The \(L^2_x\) norms of \(\partial_t v_\lambda\) are bounded there since
\(\|u_t\|_2\le\|D^2u\|_2+C U\|Du\|_2=O(t^{-5/4})\) at large times. Also
\[
 \|v_\lambda-u_\lambda\|_\infty=O(\lambda^{-1}),\qquad
 \|v_\lambda-u_\lambda\|_2=O(\lambda^{-2})
\]
uniformly on the interval, by the high-frequency estimates and \(\|Qu\|_2\le C\|D^2u\|_2\). Interpolation between time equicontinuity in \(L^2\) and boundedness in \(H^2\) gives equicontinuity in \(H^s\) for any \(3/2<s<2\). Thus along subsequences \(v_\lambda,\partial_xv_\lambda\) converge uniformly on compact positive space-time sets to \(V,V_x\), and \(u_\lambda\) converges locally in essential supremum norm to \(V\). In addition \(\|V(t)\|_1\le\|\phi\|_1\) and \(\|V(t)\|_\infty\le C t^{-1/2}\).

For completeness the tail and initial-trace details follow. In the pair flux
\[
 \mathcal F_z(a,b)=K(z)(b-a)+G(z)(a+b)^2/4
\]
the second variable is nondecreasing on the range \([-m,m]\), by \(C_Gm<1\). With \(a^+=\max(a,0)\), \(a^-=\min(a,0)\), monotonicity gives
\[
 {\rm sgn}(a)\mathcal F_z(a,b)
      \le\mathcal F_z(a^+,b^+)-\mathcal F_z(a^-,b^-).
\]
At zero the same inequality holds. This is the entropy inequality for \(|u|\) after integration in the partner variable. It follows directly by the chain rule, since an absolutely continuous scalar function has derivative zero almost everywhere on its zero set. The diffusion term becomes \(K*|u|-|u|\). Pairing the convective term against a test function and exchanging the two points produces half the test function difference, by oddness of \(G\). Its absolute contribution is bounded by \(C\|\psi'\|_\infty\int |zG(z)|dz\,\|u\|_2^2\). The diffusion pairing is bounded by \(A\|\psi''\|_\infty\|u\|_1\), by evenness and Taylor's formula. These bounds hold also for the equation itself. Testing with \(\psi(x/\lambda)\), integrating up to \(\lambda^2 t\), and using (3) gives
\[
 \left|\int u_\lambda(t,x)\psi(x)\,dx-\int\phi(y)\psi(y/\lambda)\,dy\right|
          \le C(t\|\psi''\|_\infty+\sqrt t\|\psi'\|_\infty).          \tag{12}
\]
For \(\psi\ge0\) the upper inequality holds for the absolute values of the data and solution. Choosing a cutoff zero on \([-R,R]\) and one off \([-2R,2R]\) gives
\[
 \int_{|x|>2R}|u_\lambda(t,x)|\,dx
    \le \int_{|y|>\lambda R}|\phi(y)|\,dy+C(t/R^2+\sqrt t/R).        \tag{13}
\]
All tests can be taken bounded with bounded derivatives by direct integrability. This proves tightness on compact time intervals, and shows that \(V\) has initial measure \(M\delta_0\) with absolute mass concentrated near zero as \(t\downarrow0\).

Passing to the limit in the weak equation gives
\[
                    V_t=A V_{xx}-(B/2)(V^2)_x .
\]
Indeed the scaled diffusion multiplier on a test is
\(\lambda^2\int K(z)[\psi(x+z/\lambda)-\psi(x)]\,dz\), converging uniformly to \(A\psi''\) for smooth compact tests by evenness and dominated convergence. The convection pairing is
\[
 \tfrac18\int G(z)\int
       \lambda[\psi(x)-\psi(x-z/\lambda)]
       [u_\lambda(t,x)+u_\lambda(t,x-z/\lambda)]^2\,dx\,dz .
\]
For fixed \(z\) use local convergence and for domination use \(|zG(z)|\) times the squared \(L^2\) bound on compact positive time intervals. The limit is \((B/2)\int V^2\psi'\).

For \(B\ne0\) put \(F(t,x)=\int_{-\infty}^x V(t,y)\,dy\). Then \(F_t=A V_x-B V^2/2\) in distributions. The possible additive function of time is zero by averaging on expanding intervals tending to \(-\infty\), using (13) and the spatial \(L^2\) control of \(V_x\) on compact time intervals. Thus \(W=\exp(-BF/(2A))\) solves the heat equation with diffusion \(A\), by the chain rule (the displayed derivatives are locally bounded at positive times). It is bounded above and below by positive constants and its initial trace off zero is the step with values \(1\) and \(e^{-BM/(2A)}\), by (12)–(13) and mass conservation. It equals the heat convolution of that step. This follows by heat uniqueness on each interval starting at time \(\epsilon>0\), followed by bounded convergence as \(\epsilon\downarrow0\). Thus \(V\) is uniquely determined and smooth. For \(B=0\) the same uniqueness follows from heat convolution, although (2) is only stated for nonzero \(B\).

At \(t=1\) convergence of \(\partial_xv_\lambda\) is uniform on the whole line. If a sequence of translated points tending to infinity had derivatives bounded away from zero, the uniform \(H^2\) bounds would yield a further \(C^1\) limit on a fixed translated interval with nonzero derivative. But the translated functions have vanishing local \(L^1\) norm by (13) and their uniform closeness to \(u_\lambda\), a contradiction. Also \(V_x(1,x)\to0\) at infinity by the explicit step formula. Uniqueness removes the subsequences.

Finally, differentiating the heat convolution of the positive step gives
\[
     B V_x(t,x)=-2A(\log W)_{xx}
                  =\frac1t-\frac{{\rm Var}_{t,x}(y)}{2At^2}
                  <\frac1t.
\]
Here the probability law is proportional to the initial step times
\(e^{-(x-y)^2/(4At)}\,dy\), so its variance is strictly positive. Continuity and decay at infinity show \(\sup_x B V_x(1,x)<1\). The uniform convergence just proved says \(t B\,\partial_xPu(t,\sqrt t\,x)\to B V_x(1,x)\) uniformly. There is therefore a fixed positive margin below one at all sufficiently late times. For \(B>0\) integrate the bound on \(\partial_x Pu\) on an interval of length \(h\) and absorb the \(O(h t^{-3/2})\) part of (11) in the margin. This proves (2). For \(B<0\) reverse the sign. For a fixed smooth nonnegative compactly supported unit-mass mollifier \(\rho\), the derivative of \(\rho*Qu\) is \(O(t^{-3/2})+O(e^{-ct})\) by integrating (11) against \(|\rho'|\) and using \(\int\rho'=0\). The same margin absorbs it, proving the claimed nonlocal derivative estimate.

## Verification and limits

A direct replay is to expand the cubic in the first energy, check the change of variables in (6), and then use (7) twice in (8). No division by a kernel, derivative of a kernel, or lower bound for \(K\) on a neighborhood occurs. The two checks most sensitive to rough kernels are the \(L^1\)-approximation in (4) and the high-frequency difference estimate (11), which retains the initial high-frequency term. Dropping that term would contradict the interval-data example. A further test is to take \(G=0\) and a probability kernel supported away from zero. The same proof gives (1) with zero nonlinear forcing. The result concerns the open Oleinik remark, separate from the paper's questions about blow-up outside the comparison regime and extensions to other fluxes.

## References and supporting material

Liviu I. Ignat, Tatiana I. Ignat, *Long-time behavior for a nonlocal convection diffusion equation* (2016), [arXiv:1609.03800](https://arxiv.org/abs/1609.03800).

[Problem statement](../problem.md) · [Earlier material](../proof.md)
