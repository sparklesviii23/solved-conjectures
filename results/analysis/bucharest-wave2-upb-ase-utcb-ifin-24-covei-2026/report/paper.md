# Complete first-order classification at a limiting double root

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/analysis/bucharest-wave2-upb-ase-utcb-ifin-24-covei-2026/report) · Proposed proof

## Abstract

Consider a polynomial Abel equation whose first moving barrier approaches a double root of the limiting polynomial. Under the stated sign and monotonicity hypotheses, a change of time and an equation for the gap give an integral test for the leading asymptotic regime. The calculation determines the amplitude from the coefficients and gives further terms in the cubic case. A stretched exponential example excludes a universal algebraic rate.

## Introduction

### The problem

When two limiting equilibrium roots coincide, a first derivative alone may give little information about convergence. The argument follows the distance from a moving barrier and identifies the leading behavior under the stated assumptions on the coefficients.

### Method

At a double root the linear term in the limiting polynomial vanishes. The accumulated effect of the moving linear coefficient can still dominate the quadratic term. The integral test measures that accumulation together with motion of the barrier.

## Problem and hypotheses

[Covei, arXiv:2605.02831, (2.1), (A1)–(A5), (B1), §7.4 and concluding direction 4](https://arxiv.org/abs/2605.02831) asks about higher-degree Abel equations with a double limiting equilibrium. The argument uses the paper's moving first barrier \(E\), \(E'\ge0,\ F(x,E)=0,\ E\to L>0\), \(F(x,y)>0\) on \(0\le y<E\) uniformly away from \(E\) on each tail, \(a_n\ge m>0\), continuous coefficients and initial value zero. Allow \(F_y(x,E)\le0\), including the pointwise strict (A4), but drop uniform (B2), which would contradict a limiting double root. Take any finite degree \(n\ge2\) and assume the normalized polynomial \(F(x,\cdot)\) has a limiting polynomial \(P\) (coefficientwise) with \(L\) of multiplicity exactly two. This is the sense of “asymptotic equilibrium” in §7.4. No weighted integrability (B3) or rate of coefficient convergence is required.

This paper gives an asymptotic equivalent for every such equation, an explicit integral test for which case holds, a coefficient-only prescription with error control for the amplitude, and a full expansion for the original cubic mentioned in the question. Universal algebraic convergence is false, even at any fixed degree.

## Classification

Use \(t=\int_{x_0}^x a_n(\xi)d\xi\), dots for \(t\)-derivatives and suppress \(x(t)\) in coefficients. Define
\[
 b=P''(L)/2,\quad h=\dot E,\quad a=-F_y(x,E),\quad
 D(t)=\exp\left(-\int_0^t a(s)\,ds\right),\quad
 I=\int_0^\infty \left(D+\frac hD\right)dt .
\]
Then \(b>0\) since \(P\ge0\) just to the left of \(L\). The functions \(a,h\) are nonnegative. Let \(z=E-y\), and assume first \(E(x_0)>0\) as in (A3). The solution exists uniquely for all \(t\), lies below \(E\), increases to \(L\), and satisfies
\[
\begin{array}{ll}
 I=\infty:&
 z(t)\sim \dfrac{v'(t)}{b\,v(t)},\qquad v''+a v'-b h v=0,\quad
                                    v(0)=1,\ v'(0)=b ,\\[4pt]
 I<\infty:& z(t)\sim C D(t),\qquad 0<C<\infty .
\end{array}                                                    \tag{1}
\]
The right sides use \(t\)-derivatives. In both cases an equivalent for \(L-y\) is obtained by adding \(L-E\) to the indicated expression, since both summands are nonnegative. These formulas are in the paper's original \(x\) variable on substituting \(t(x)\). The second integral in \(I\) is exactly (B3) after the change of time.

**Proof.** Zero and \(E\) are barriers. On compact time intervals a uniform Lipschitz bound in \(y\) gives \(\dot z\ge-Kz\) while trapped, so \(z>0\). Boundedness gives global existence and (A5) gives monotone convergence to \(L\), since a smaller limiting value would force a positive lower bound on \(\dot y\) eventually. If \(E(x_0)=0\) as in the degenerate example in Remark 3.2, and the same assumptions hold for \(x>x_0\), the estimate \(\dot z\ge h-Kz\) gives strict positivity at every time with \(E(t)>0\). One may start (1) at any such time. Taylor expansion gives
\[
 \dot z=h-az-B(t)z^2,\qquad
 B(t)=\int_0^1(1-s)F_{yy}(x,E-sz)\,ds\longrightarrow b.
                                                               \tag{2}
\]
The linear initial value problem in (1) has \(v,v'>0\), since \((v'/D)'=bhv/D\) while \(v>0\). Thus \(w=v'/(bv)>0\) obeys \(\dot w=h-aw-bw^2,\ w(0)=1\).

The test \(I<\infty\) is equivalent to \(\int_0^\infty(w+h/w)dt<\infty\). Indeed \(Q=w/D\) satisfies \(Q'=h/D-bD Q^2\). If \(I<\infty\), then
\[
 (1+b\int_0^tD)^{-1}\le Q\le1+\int_0^t h/D ,
\]
so it stays bounded above and away from zero. Conversely, if the latter integral of \(w+h/w\) is finite then \((\log Q)'=h/w-bw\) is absolutely integrable, giving the same comparability and hence \(I<\infty\).

For \(R=z/w\),
\[
             (\log R)'=(R^{-1}-1)h/w+(b-BR)w .                \tag{3}
\]
On a sufficiently late tail \(b/2\le B\le 2b\), so the inward signs for \(R<1/2\) and \(R>2\) keep \(R\) between two finite strictly positive constants. For \(0<\epsilon<1\), on a later tail the right side is at most \(-c_\epsilon(h/w+w)\) for \(R\ge1+\epsilon\), and at least \(c_\epsilon(h/w+w)\) for \(R\le1-\epsilon\). When \(I=\infty\), the closed interval between these thresholds must be reached and is forward invariant, proving \(R\to1\). If \(I<\infty\), then \((\log(z/D))'=h/z-Bz\) is absolutely integrable by the comparability just proved. This gives
\[
 C=z(0)\exp\left(\int_0^\infty (h/z-Bz)\,dt\right)
\]
and proves (1).

## Computing the amplitude and controlling the linear approximation

A prescription avoiding an unknown trajectory in the final expression is as follows. Suppose \(I<\infty\), put \(Z=z/D\), and take \(T\) so large that \(0\le B\le2b\) thereafter. From \(Z'=h/D-BD Z^2\) the argument obtains the two-sided enclosure
\[
 \frac{Z(T)}{1+2b Z(T)\int_T^\infty D}
                  \le C\le Z(T)+\int_T^\infty h/D .          \tag{4}
\]
The width tends to zero. A sufficient check of the coefficient bound on the tail is \(0\le F_{yy}(x,y)\le4b\) for \(x\ge x(T)\), \(y(T)\le y\le L\), which holds eventually by coefficient convergence. Only a **finite-time** value \(Z(T)\) is required in each enclosure. It can be replaced by lower and upper approximants respectively.

Specifically, clip the field's \(y\) argument to \([0,L]\), take bounds \(M,K>0\) on \(|F|,|F_y|\) there, and start the Picard integral iterates from zero. The error of iterate \(j\) on \([0,T]\) is bounded by
\[
                 \frac{M}{K}\sum_{l>j}(KT)^l/l! .
\]
This follows by successive integration of the Lipschitz inequality, starting with \(|y_1-y_0|\le Mt\). Divide the error by \(D(T)\) to enclose \(Z(T)\). Thus \(C\) is the limit of finite coefficient quadratures, e.g. with \(T\) positive integers tending to infinity and \(j\) chosen to make the divided error at most \(1/T\). Formula (4) gives error bounds when tail controls are supplied. Without effective coefficient data no computability claim is made.

More generally if \(|B-b|\le\epsilon b\) for \(t\ge T\), \(0<\epsilon<1\), solve the same linear equation restarted with \(v(T)=1,\ v'(T)=b z(T)\). By (3) the corresponding \(w\) satisfies
\[
            \frac{w}{1+\epsilon}\le z\le\frac{w}{1-\epsilon}
                                \qquad(t\ge T).
\]
Thus comparison with a second-order linear equation is uniformly accurate on the entire tail in either class. The initial slope can likewise be replaced by enclosing finite-time quadratures, using monotonicity of the scalar Riccati flow in its starting value.

## Power laws and their limits

Suppose along \(t\to\infty,\ u\downarrow0\) the expansion
\[
           F(x(t),L-u)=(b+o(1))u^2-(c+o(1))t^{-\alpha},
                                   \qquad c,\alpha>0
\]
holds. Then \(u=L-y\) satisfies
\[
 u\sim
 \begin{cases}
 \sqrt{c/b}\,t^{-\alpha/2},&\alpha<2,\\
 (1+\sqrt{1+4bc})/(2bt),&\alpha=2,\\
 1/(bt),&\alpha>2 .
 \end{cases}
\]
Indeed set \(\nu=\min(\alpha/2,1)\), \(U=t^\nu u\), \(d\tau=t^{-\nu}dt\). Then
\[
 dU/d\tau=\nu t^{\nu-1}U-(b+o(1))U^2+(c+o(1))t^{2\nu-\alpha}.
\]
Time \(\tau\) is unbounded. The negative quadratic drift first brings \(U\) into a bounded positive range. Below the stated limiting positive equilibrium the drift is eventually positive uniformly on closed subintervals away from zeros, and above it negative. If \(\alpha>2\) the additional zero equilibrium is excluded since the drift is at least \(U/2\) for small positive \(U\) at sufficiently large times. The usual inward interval argument proves the formulas.

For constant \(E\), \(h=0\). In the divergent case (1) gives \(z\sim D/(b\int_0^tD)\) by the explicit linear solution. For instance \(a(t)=(1+t)^{-1}\) gives a logarithmic correction. For every \(n\ge2\) a genuinely nonalgebraic example is
\[
 a_n=1,\quad E=1,\quad
 F(t,y)=(1+y)^{n-2}\big((1-y)^2+2^{2-n}(1+t)^{-1/2}(1-y)\big).
\]
This is monic and satisfies (A1)–(A5), (B1), with \(a(t)=(1+t)^{-1/2}\). Thus \(I<\infty\), \(z\sim C\exp(-2(\sqrt{1+t}-1))\). The limiting double root alone cannot force a particular power or even a power law.

## The original cubic in §7.4, to all orders

Here \(t=x,\ y(0)=0,\ F=(1-y)^2(1+y)-(1+x)^{-1}\). At \(x=0\) the first root is zero. For \(x>0\) it increases to one, with negative derivative of \(F\) in \(y\) for \(0\le y<1\). Put \(s=(1+x)^{-1/2}\). Then \(u=1-y\) satisfies \(u_x=s^2-2u^2+u^3\) and \(u\sim s/\sqrt2\) by the preceding calculation (or by replacing \(t\) by \(1+t\)). For each \(m\ge1\),
\[
        u=\sum_{j=1}^m c_j s^j+O(s^{m+1}),\qquad
        c_1=1/\sqrt2,\quad c_2=1/4,\quad c_3=\sqrt2/8 .
\]
With \(U_m=\sum_{j\le m}c_j s^j\), choose \(c_m\), \(m\ge2\), to cancel the coefficient of \(s^{m+1}\) in
\[
              -s^3 U_m'/2-s^2+2U_m^2-U_m^3 .
\]
The coefficient multiplying \(c_m\) is \(4c_1\), so this is unambiguous. The residual is \(O(s^{m+2})\). The exact difference \(e=u-U_m\) obeys \(e_x=-A e+O(s^{m+2})\) with \(A=2(u+U_m)-(u^2+uU_m+U_m^2)\sim4c_1s\). A sufficiently large constant times \(s^{m+1}\) bounds both \(e\) and \(-e\) by scalar comparison on a late tail, since its derivative is \(O(s^{m+3})\) and the damping times this barrier dominates the residual. Increase the constant to cover the initial point of that tail. In particular \(1-E=s/\sqrt2+s^2/8+O(s^3)\) by the algebraic root equation, hence \(E-y\sim1/(8(1+x))\). The branch-tracking error and the error from the limiting root have different orders.

## Verification and scope

Consult the cited source and substitute \(v'/bv\) and the cubic polynomial truncations in (2) and the residual respectively. Uniform-damping comparison cannot handle a double root, and the stretched exponential example precludes universal algebraic behavior. No extension to absent limiting polynomials, higher multiplicities or trajectories outside the source's restoring branch is asserted. Higher multiplicity is a separate next direction.

## References and supporting material

Dragos-Patru Covei, *Asymptotic Plateaus for Generalized Abel Equations with Financial Applications* (2026), [arXiv:2605.02831](https://arxiv.org/abs/2605.02831).

[Problem statement](../problem.md) · [Earlier material](../paper.pdf)
