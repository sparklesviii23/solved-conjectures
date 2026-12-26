# The maximal Lorentz sequence norm constant by a scalar root with certified relative error

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/analysis/bucharest-wave2-upb-ase-utcb-ifin-9-barza-2026/report) · Proposed proof

## Abstract

For $1<p,s<\infty$ let $A_{p,s}$ be the optimal constant in the stated maximal Lorentz sequence inequality. The proposed characterization gives a threshold $1<s_c(p)<p$ such that $A_{p,s}=p/(p-1)$ exactly for $s\geq s_c(p)$. Below the threshold a scalar recursion and a root test determine the norm to prescribed relative error. The proof accounts for the decreasing rearrangement constraint.

## Introduction

### The problem

Averaging the first few entries of a sequence changes its weighted size. The question asks for the largest possible amplification. In one range the answer is the usual conjugate exponent. In the remaining range a scalar equation gives the constant with a controlled relative error.

### Method

A finite truncation reduces the extremal problem to a scalar boundary condition. The tail has to be controlled uniformly over the decreasing sequences in the original inequality. This gives an error bound for the norm itself.

## Answer

[Barza et al., arXiv:2603.25856, Remark 3.11](https://arxiv.org/abs/2603.25856) ask for the best constant for \(1<p,s<\infty\). With \(x\) denoting the nonnegative decreasing rearrangement, \(S_n=\sum_{i\le n}x_i,\ H_n=S_n/n,\ \alpha=s/p,\ \beta=1-1/p,\ P=1/\beta\), the quantity is
\[
 A_{p,s}^s=\sup_{x\ne0}
       \frac{\sum_{n\ge1} v_n S_n^s}{\sum_{n\ge1}w_n x_n^s},
 \qquad w_n=n^{\alpha-1},\quad v_n=n^{-1-s\beta}.
\]
It equals \(P^s\) for \(s\ge p\) and on a further nonempty interval below \(p\). For each fixed \(p\) there is a threshold \(1<s_c(p)<p\). The norm \(A_{p,s}\) equals \(P\) precisely for \(s\ge s_c(p)\), and is strictly decreasing in \(s\) below it.

For **all** \(1<s<p\) the following is an exact scalar-root formula, with relative error \(O_p(1/N)\) at truncation \(N\), no multidimensional optimization, and \(O(N)\) real arithmetic and power evaluations per sign test. A closed elementary form is not asserted. A certified example is
\[
                     1.36041<A_{4,2}<1.36043 ,
\]
strictly greater than \(4/3\).

For an integer \(N\ge2\) take \(0<\gamma\le\beta\) and write
\[
 L_\gamma=\frac{1}{s\beta-(s-1)\gamma},\qquad
 \mu_\gamma=L_\gamma\,\gamma^{1-s},\qquad
 V_j=v_j\ (j<N),\quad V_N=v_N(1+NL_\gamma).
\]
Perform the scalar test starting at \(r_1=1\):
\[
 t_j=r_j-\frac{V_j}{\mu_\gamma},\qquad
 r_{j+1}=\left(t_j^{-1/(s-1)}+w_{j+1}^{-1/(s-1)}\right)^{1-s}
                                                    \quad(j<N).
                                                               \tag{1}
\]
If any \(t_j\le0\) before \(N\) the test fails. Otherwise it passes exactly when \(t_N\ge0\). Let \(\gamma_N\) be the largest passing value. Either \(\beta\) passes or \(\gamma_N\) is the unique zero \(t_N=0\) with all earlier \(t_j>0\). Then
\[
 \boxed{
 \max\!\left(P^s,\left(1-\frac{1}{N L_{\gamma_N}}\right)\mu_{\gamma_N}\right)
 \le A_{p,s}^s
 \le (1+1/N)^{1-\alpha}\,\mu_{\gamma_N},\qquad
 A_{p,s}=\lim_{N\to\infty}\mu_{\gamma_N}^{1/s}.
 }                                                             \tag{2}
\]
In particular the worst-case ratio of upper to lower bounds on the \(s\)-th power is at most \((1+1/N)^{1-\alpha}/(1-s\beta/N)\) when \(N>s\beta\). Bracketing the root suffices, using the lower endpoint of the bracket for the upper estimate, the upper endpoint for the lower estimate of \(\mu\), and the lower endpoint for the lower estimate of \(L\). The proof below also explains how to work with strict tests alone.

## Lower bound and a comparison device

Testing \(x_j=j^{-1/p}\) up to \(M\), zero afterward, gives \(A_{p,s}\ge P\), since the denominator is the harmonic sum and \(j^{1/p}H_j\to P\) on the untruncated prefix by integral comparison.

For any positive sequence \(u_j\), write \(U_j=\sum_{i\le j}u_i\). If
\[
                  \sum_{n\ge j}v_n U_n^{s-1}
                     \le \lambda\, w_j u_j^{s-1}
                                                               \tag{3}
\]
for each \(j\), then the norm to power \(s\) is at most \(\lambda\), even without decreasing order. This follows by summing
\(S_n^s\le U_n^{s-1}\sum_{i\le n}x_i^s u_i^{1-s}\)
with weights \(v_n\). The same comparison works for positive finite weights on a finite interval.

For \(s\ge p\) take \(U_j=j^\beta\). By midpoint convexity on unit intervals,
\[
 \sum_{n\ge j}n^{-1-\beta}\le P(j-\tfrac12)^{-\beta},\qquad
 u_j=\int_{j-1}^j\beta t^{-1/p}\,dt\ge\beta(j-\tfrac12)^{-1/p}.
\]
Consequently the left side in (3) divided by \(u_j^{s-1}\) is at most
\(P^s(j-\tfrac12)^{\alpha-1}\le P^s w_j\), proving equality in this range.

## Why the decreasing constraint causes no loss

For \(1<s<p\), first truncate both sums at \(N\), with the original \(v_j\). On the simplex of nonnegative decreasing vectors of sum one consider the positive map
\[
  x\longmapsto
  \left(w_j^{-1}\sum_{n=j}^N n^{\alpha-2}H_n(x)^{s-1}\right)^{1/(s-1)}
                      \quad(1\le j\le N)
\]
normalized to have sum one. It preserves decreasing order. Indeed with \(\delta=1-\alpha>0\), \(j^\delta\sum_{n=j}^M n^{-1-\delta}\) decreases with \(j\) for every \(M\). For the infinite sum use
\[
 j^\delta\sum_{n\ge j}n^{-1-\delta}
 =\frac{1}{\Gamma(1+\delta)}
   \int_0^\infty e^{-u}u^{\delta-1}
             \frac{u/j}{1-e^{-u/j}}\,du .
\]
This follows by the gamma integral and a geometric sum, and the last fraction decreases as \(j\) increases. Subtract the omitted tail multiplied by \(j^\delta\), an increasing term. Finally any decreasing nonnegative factor \(H_n^{s-1}\) is a positive combination of initial-segment indicators.

By Brouwer the normalized map has a fixed point \(u>0\). The fixed point equation gives equality in the finite version of (3) for some \(\lambda\), so the unrestricted finite norm is attained by this decreasing vector by Hölder with equality. Extending by zero and taking increasing truncations proves equality of the restricted and unrestricted infinite norms. Finiteness also follows from the interpolation below, or the upper estimate in (2). In particular one may use **arbitrary nonnegative** test sequences for lower bounds while using decreasing inputs to prove upper bounds.

## Finite root test

Let \(M_N(\gamma)\) denote the unrestricted optimal quotient in the first display with sums stopped at \(N\) and output weights \(V_j\). By the same fixed point argument on the full simplex, without any monotonicity requirement, a positive optimizer \(u\) satisfies
\[
   \sum_{n=j}^N V_n U_n^{s-1}=M_N(\gamma)w_j u_j^{s-1}.
\]
The map here has a well-defined normalization even on the full simplex, since its last sum contains \(V_N U_N^{s-1}>0\). Subtract successive equations. With \(r_j=w_j(u_j/U_j)^{s-1}\) this gives exactly (1) with \(M_N(\gamma)\) replacing \(\mu_\gamma\) and \(t_N=0\). At any larger trial value for the denominator all the \(t_j\)'s increase strictly while defined, by induction, and at any smaller value they decrease. Thus (1) passes precisely for \(M_N(\gamma)\le\mu_\gamma\). The continuous \(M_N\) is strictly increasing in \(\gamma\) by the last weight and the positive final sum. Meanwhile \(\mu_\gamma\) decreases strictly from infinity to \(P^s\), as differentiation shows. This proves existence and the asserted root description. For real data supplied with approximations, one may bracket by enumerating strict passing and failing rational probes on the interior, allowing \(\beta\) itself as an unconditional upper endpoint of a bracket. Strict passing probes arbitrarily near the only crossing always exist below it. This avoids an exact equality test on transcendental data.

## Tail estimate, matching lower bound and proof of (2)

Use the piecewise constant interpolation \(f(t)=x_j\) on \((j-1,j]\), put \(U(t)=\int_0^t f\), and \(H(t)=U(t)/t\). On \((N,T)\) set
\[
 I=\int_N^T t^{\alpha-1}H^s,\quad J=\int_N^T t^{\alpha-1}f^s,\qquad
 B=N^{-s\beta}S_N^s .
\]
Differentiating \(t^\alpha H^s\), dropping the nonnegative terminal value and applying Hölder gives
\[
 s\beta I\le B+s I^{1-1/s}J^{1/s}
          \le B+(s-1)\gamma I+\gamma^{1-s}J .
\]
Thus \(I\le L_\gamma B+\mu_\gamma J\). For decreasing inputs \(H\) decreases and \(\alpha<1\), so the discrete output beyond \(N\) is at most \(I\) as \(T\to\infty\). The input integral \(J\) is at most
\((1+1/N)^{1-\alpha}\sum_{j>N}w_jx_j^s\)
by bounding each interval's weight by its left endpoint. The original prefix output plus \(L_\gamma B\) is precisely the modified prefix output. At \(\gamma_N\) this proves the upper bound in (2).

If \(\gamma_N=\beta\) the lower bound is automatic. Otherwise take a maximizing prefix for \(M_N(\gamma_N)=\mu_\gamma\), where \(\gamma=\gamma_N<\beta\). Extend the sums by \(S_j=S_N(j/N)^\gamma\) for \(j>N\), taking \(x_j=S_j-S_{j-1}\). This need not be decreasing, hence the earlier unrestricted-norm argument. Put \(d=s(\beta-\gamma)>0\). Both tails are finite and
\[
 \sum_{j>N}v_j S_j^s\ \ge\ \frac{B}{d}(1+1/N)^{-d},\qquad
 \sum_{j>N}w_j x_j^s\ \le\ \frac{B\gamma^s}{d}.
\]
For the first sum use \(\sum_{j>N}j^{-1-d}\ge\int_{N+1}^\infty t^{-1-d}\,dt\). For the second, each increment is the integral over the unit interval of the derivative of \(S_N(t/N)^\gamma\). Apply Jensen and \(w_j\le t^{\alpha-1}\) there. Subtract \(\mu_\gamma\) times the second bound from the first and use \((1+1/N)^{-d}\ge1-d/N\). Since \((1-\mu_\gamma\gamma^s)/d=L_\gamma\), the tail output minus \(\mu_\gamma\) times the tail input is at least \((L_\gamma-1/N)B\). The same difference on the unmodified prefix equals \(-L_\gamma B\). The combined deficit is at most \(B/N\), and \(L_\gamma B\le\mu_\gamma\) times the prefix input. This proves the matching lower bound and the limit in (2).

## Location of the threshold

Setting \(y_j=j^{1/p}x_j\) gives the same positive operator
\[
             (Ty)_n=n^{-\beta}\sum_{j\le n} j^{-1/p}y_j
\]
on \(\ell^s\) with mass \(1/n\) at \(n\), now without an order restriction. Its norm is log-convex in \(1/s\) by Hölder interpolation (or Riesz–Thorin). It is finite at \(s=1\) by the preceding gamma-integral estimate for the weighted column sums \(j^\beta\sum_{n\ge j}n^{-1-\beta}\), whose maximum is \(\zeta(1+\beta)\). It is finite for \(s\ge p\) as proved above. The single coordinate test gives \(A_{p,s}^s\ge\zeta(1+s\beta)\). Since \(\zeta(1+\beta)>\int_1^\infty t^{-1-\beta}dt=P\), strict inequality \(A_{p,s}>P\) holds near \(s=1\).

To show that equality also extends **strictly below** \(p\), use \(U_j=j^\beta-a,\ U_0=0\) in (3), with a small fixed \(0<a<1\). At \(s=p,j=1\) the earlier midpoint estimate had strict slack by strict convexity. Hence (3) at \(j=1,\lambda=P^s\) still holds for small \(a>0\) and \(s\) near \(p\) by dominated convergence. For \(j\ge2\), the increments \(u_j\) are unchanged. Uniformly for \(s\) in a fixed small neighborhood of \(p>1\), the decrease in the left side of (3) is at least
\[
 c_p a\sum_{n\ge j} n^{-1-2\beta}\ \ge\ c'_p a\,j^{-2\beta}
\]
by \(1-(1-z)^{s-1}\ge c_p z\) on \(0\le z\le a\). Meanwhile the excess of the old midpoint upper bound \(P(j-1/2)^{-\beta}\) over the lower estimate \(Pj^{-\beta}(1-1/(2j))^{-(s-1)/p}\) for \(P^s w_j u_j^{s-1}\) is at most \(C_p(1-\alpha) j^{-1-\beta}\) when \(s\le p\), by the mean value theorem in the exponent. Since \(\beta<1\), the decrease dominates uniformly for \(s\) sufficiently close to \(p\) from below. This proves the further equality interval. Convexity, continuity and the global lower bound \(P\) now imply the stated threshold and strict monotonicity on its other side. An equivalent exact test for \(s<s_c(p)\) is failure at a finite index of (1) with **unmodified** weights and trial value \(P^s\), by unrestricted finite-section convergence.

## Verification and scope

    # In the directory containing the source files
    python3 -I verify.py

[verify.py](verify.py) uses integers and rational arithmetic for \(p=4,s=2,N=100000\). It brackets \(\gamma_N\) between \(601073/10^6\) and \(601075/10^6\) by one-sided rounding in (1). Here \(w_j=j^{-1/2}\), \(v_j=w_j/j^2\), and the update is \(t_jw_{j+1}/(t_j+w_{j+1})\), increasing in both arguments. The exact sign checks and final interval are in [check.log](check.log). The midpoint argument without the subtractive correction fails for \(\alpha<1\) because the last comparison reverses. Formula (2) determines every remaining constant by finite scalar tests with a prescribed error. A closed form for the transition point as a function of \(p\) would be a separate refinement.

## References and supporting material

Sorina Barza, Anca-Nicoleta Marcoci, Liviu-Gabriel Marcoci, *Discrete reversed Hardy inequalities and Hölder estimates in Lorentz sequence spaces* (2026), [arXiv:2603.25856](https://arxiv.org/abs/2603.25856).

[Problem statement](../problem.md) · [Earlier material](../paper.pdf)

[check.log](check.log) · [verify.py](verify.py)
