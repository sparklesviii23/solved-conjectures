# Sharp remainder in the magnetic Hardy inequality

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/analysis/bucharest-analysis-19-cazacu-2022/report) · Proposed proof

## Abstract

Let $A$ be a smooth magnetic potential on $\mathbb R^d$, with $1<p<d$. The optimal coefficient in the magnetic Hardy remainder is zero for $p<2$ and one for $p=2$. For $p>2$ the proposed expression is the minimum of $((\rho-1)^p-1+p\rho)/\rho^p$ over $\rho\geq2$. The proof separates a pointwise convexity estimate from the construction of functions approaching its optimal value.

## Introduction

### The problem

Magnetic Hardy inequalities compare the energy of a function with its concentration near a singularity. The best possible remainder changes at exponent two. It vanishes below two, equals one at two and reduces to a minimization in one real variable above two.

### Method

A pointwise vector inequality gives an admissible coefficient. Sharpness requires a family of functions whose energy quotient approaches that coefficient. This explains why the same scalar optimization works for different fields.

## Answer to Remark 1.1

For every $d\ge2$, $1<p<d$ and smooth magnetic potential $A$ on $\mathbb R^d$, the optimal coefficient on the right of (1.11) is
\[
 c_*=\begin{cases}
 0&1<p<2,\\
 1&p=2,\\
 \displaystyle\min_{\rho\ge2}\frac{(\rho-1)^p-1+p\rho}{\rho^p}&2<p<d .
 \end{cases}
\]
In particular (1.12) is already sharp for every field in Theorem 1.2. No support or flux restriction is needed in the negative result below two. This extends the earlier release, which addressed only a restricted class of fields below two.

## Proof

Write $\gamma=(d-p)/p>0$. Denote by $Q_A(u)$ the quotient of the left side of (1.11) by the integral multiplying $c(p)$ on its right. The arguments only need upper test functions in $C_c^\infty(\mathbb R^d\setminus\{0\})$ because the lower bounds are supplied by Theorem 1.2 and, below two, the diamagnetic and ordinary Hardy inequalities.

**Scaling.** For any fixed such test, let $u_\delta(x)=\delta^{-\gamma}u(x/\delta)$. Changing variables, the Hardy integral is unchanged and the two gradient integrals become exactly their values for $u$ with potential $\delta A(\delta\,\cdot)$. On the fixed compact support this potential converges uniformly to zero. Consequently $\inf Q_A\le Q_0(u)$ whenever the denominator is nonzero. This works for every fixed smooth gauge, so the argument also bounds any coefficient required to work for all gauges.

**Two different slopes.** Set $u(x)=r^{-\gamma}v(\log r)$, $r=|x|$. Polar integration gives
\[
 Q_0(u)=\frac{\int_{\mathbb R} (|v'-\gamma v|^p-\gamma^p|v|^p)\,dt}{\int_{\mathbb R}|v'|^p\,dt}.
\]
The right side is continuous in $W^{1,p}(\mathbb R)$ at any $v$ with nonzero derivative norm. Thus compact smooth approximation permits tests in that space. For positive $\rho,\epsilon$ use
\[
 v(t)=\begin{cases} e^{\gamma\rho t}&t\le0,\\ e^{-\gamma\epsilon t}&t\ge0.\end{cases}
\]
Integrating on each half-line and cancelling the common factor $\gamma^{p-1}/p$ gives
\[
 \frac{(|1-\rho|^p-1)/\rho+((1+\epsilon)^p-1)/\epsilon}
 {\rho^{p-1}+\epsilon^{p-1}}
 \longrightarrow
 f_p(\rho)=\frac{|1-\rho|^p-1+p\rho}{\rho^p}.
\]
The order of limits is important. For fixed slopes choose a compact smooth approximation, send the physical dilation to zero, then pass to the profile limit and finally let $\epsilon\downarrow0$. This proves $\inf Q_A\le f_p(\rho)$ for **every** $\rho>0$. For $1<p<2$, $f_p(\rho)\sim p(p-1)\rho^{2-p}/2$ at zero, proving the first case. For $p=2$ the function is one.

**Matching (1.12).** For $p>2$ fix $\rho=(s^2+t^2)^{1/2}>0$. Minimize $(1+\rho^2+2s)^{p/2}-1-ps$ over $|s|\le \rho$. The derivative is $p[(1+\rho^2+2s)^{(p-2)/2}-1]$, so the minimum lies at $s=-\rho^2/2$ for $\rho\le2$, and at $s=-\rho$ for $\rho\ge2$. After division by $\rho^p$ the first branch is $(p/2)\rho^{2-p}$, minimized at two with value $f_p(2)$. The second is $f_p(\rho)$. Its minimum is attained since $f_p'(2)<0$ and $f_p(\rho)\to1$ (equivalently the derivative has sign $(\rho-1)^{p-1}+1-(p-1)\rho$, strictly increasing above two and negative at two). The lower bound from (1.12) therefore agrees with the upper tests. For example $p=4$ gives $\rho=3$ and $c_*=1/3$.

## Relation to earlier work

See [the source](https://arxiv.org/abs/2201.02482), [the prior entry](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/analysis/bucharest-analysis-19-cazacu-2022) and ledger row 409. Review the derivation against the indicated source statements. See [the source text](https://arxiv.org/pdf/2201.02482).

## References and supporting material

Cristian Cazacu, David Krejčiřík, Nguyen Lam, Ari Laptev, *Hardy inequalities for magnetic p-Laplacians* (2022), [arXiv:2201.02482](https://arxiv.org/abs/2201.02482).

[Problem statement](../problem.md) · [Earlier material](../paper.pdf)
