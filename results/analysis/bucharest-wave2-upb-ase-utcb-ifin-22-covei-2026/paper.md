# On the plateau of the radial Riccati equation: answers to Conjectures 9.3–9.5 of Covei

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Covei studied the radial Riccati equation $`\varphi'=-r\varphi^2-\frac Nr\varphi+\frac{Q(r)}{\sigma^4r}`$ and proved that its regular solution converges to the plateau $`\lambda^*=\sqrt L/\sigma^2`$, $`L=\lim Q(r)/r^2`$, under a barrier hypothesis. He conjectured that the plateau is universal (Conjecture 9.3), increasing in the diffusion parameter (Conjecture 9.4), and increasing with the barrier (Conjecture 9.5). We prove Conjecture 9.3 in a precise form without the barrier hypothesis: for every continuous $`Q\ge0`$ with $`Q(r)/r^2\to L\in[0,\infty)`$, every nonnegative solution converges to $`\sqrt L/\sigma^2`$. Conjecture 9.4 is false for the Riccati model: $`\partial\lambda^*/\partial\sigma=-2\sqrt L/\sigma^3<0`$. For Conjecture 9.5 we prove a comparison principle and weak monotonicity of the plateau, and show that strict monotonicity fails. All quantities are in the dimensionless model units of the source.

## Setting

Let $`N\ge1`$, $`\sigma>0`$ (the parameter $`\sigma_1`$ of \[1\]), $`c=\sigma^{-4}`$ and $`Q\in C([0,\infty))`$, $`Q\ge0`$:
``` math
\begin{equation}
\label{eq:ric}
\varphi'(r)=-r\varphi^2-\frac Nr\varphi+\frac{cQ(r)}r,\qquad r>0 .
\end{equation}
```
The regular solution is $`\varphi=u'/(ru)`$, where $`u''+\frac{N-1}ru'=cQu`$, $`u(0)=1`$, $`u'(0)=0`$ \[1, (1.1), (1.3)\]. \[1, Corollary 5.4\] proves $`\lim\varphi=\sqrt L/\sigma^2`$ when $`Q(0)=0`$, $`L\in(0,\infty)`$ and a barrier $`g`$ is $`C^1`$, increasing and bounded.

## Conjecture 9.3: universality

<div class="conjecture">

**Conjecture 1** (\[1, Conjecture 9.3\]). For any positive continuous $`Q`$ with well-defined asymptotic growth, the Riccati solution converges to a plateau $`\lambda^*`$ that depends only on the asymptotic ratio $`Q(r)/r^2`$ and on $`\sigma_1`$, independently of the initial condition and of the shape of $`Q`$.

</div>

<div id="thm:univ" class="theorem">

**Theorem 2**. *Let $`Q\ge0`$ be continuous with $`Q(r)/r^2\to L\in[0,\infty)`$ and $`\lambda^*=\sqrt L/\sigma^2`$. (i) The regular solution exists on $`(0,\infty)`$, is nonnegative, and $`\varphi(r)\to\lambda^*`$. (ii) Every solution with $`\varphi(r_0)\ge0`$ at some $`r_0>0`$ is global on $`[r_0,\infty)`$ and $`\varphi(r)\to\lambda^*`$. If $`Q(r)/r^2\to\infty`$, then $`\varphi\to\infty`$.*

</div>

<div class="proof">

*Proof.* For the regular solution, $`(r^{N-1}u')'=cr^{N-1}Qu`$ gives $`u'\ge0`$ and $`u\ge1`$ while $`u>0`$, hence on $`[0,\infty)`$, so $`\varphi\ge0`$; direct differentiation shows that $`\varphi`$ solves <a href="#eq:ric" data-reference-type="eqref" data-reference="eq:ric">[eq:ric]</a>. For (ii), at a point with $`\varphi=0`$ we have $`\varphi'=cQ/r\ge0`$, so $`\varphi\ge0`$ persists. Write $`\varphi'=r(a(r)-\varphi^2)-N\varphi/r`$ with $`a=cQ/r^2\to(\lambda^*)^2`$.

*Upper bound.* Let $`\varepsilon,\eta>0`$, $`M=\sqrt{(\lambda^*)^2+\varepsilon}`$ and $`R`$ with $`a\le M^2`$ on $`[R,\infty)`$. Where $`r\ge R`$ and $`\varphi\ge M+\eta`$: $`\varphi'\le r(M^2-(M+\eta)^2)\le-r\eta^2`$. So $`\varphi`$ enters $`(-\infty,M+\eta)`$ after a finite distance and stays there. Hence $`\varphi`$ is bounded (so global) and $`\limsup\varphi\le\lambda^*`$.

*Lower bound.* If $`\lambda^*=0`$ use $`\varphi\ge0`$. Otherwise let $`0<\varepsilon<(\lambda^*)^2`$, $`m=\sqrt{(\lambda^*)^2-\varepsilon}`$, $`0<\eta<m`$, and $`R`$ with $`a\ge m^2`$ on $`[R,\infty)`$ and $`R^2\eta\ge2N`$. Where $`r\ge R`$ and $`0\le\varphi\le m-\eta`$: $`\varphi'\ge r(m^2-(m-\eta)^2)-Nm/r\ge rm\eta-Nm/r\ge rm\eta/2>0`$. So $`\varphi>m-\eta`$ eventually, and $`\liminf\varphi\ge\lambda^*`$. For $`L=\infty`$ the lower-bound argument works with every $`m`$. ◻

</div>

<div class="remark">

*Remark 3*. This is the conjecture in the precise form “$`Q(r)/r^2\to L<\infty`$” and “nonnegative initial data”. $`Q(0)>0`$ is allowed; then $`\varphi(0^+)=cQ(0)/N`$. For very negative initial data the solution blows up to $`-\infty`$ at finite $`r`$, since $`\varphi'\le-r\varphi^2+O(1)`$; so independence of the initial condition holds exactly for nonnegative data. The case $`L=0`$ (for example $`Q(r)=r`$) is not covered by \[1, Corollary 5.4\], because by \[1, Proposition 5.5\] the barrier hypothesis then forces $`Q\equiv0`$.

</div>

## Conjecture 9.4: dependence on the volatility

<div class="conjecture">

**Conjecture 4** (\[1, Conjecture 9.4\]). In both the radial Riccati model and structural credit-risk models the plateau is increasing in the effective volatility: $`\partial\lambda^*/\partial\sigma_1>0`$ and $`\partial_{\sigma_2}\lim_{T\to\infty}(R(T)-r)>0`$.

</div>

<div class="proposition">

**Proposition 5**. *For fixed $`Q`$ with $`L>0`$, $`\lambda^*=\sqrt L/\sigma_1^2`$ and $`\partial\lambda^*/\partial\sigma_1=-2\sqrt L/\sigma_1^3<0`$. So the Riccati part of the conjecture is false, and so is the conjecture.*

</div>

For example, with $`N=3`$ and $`Q=r^2`$, $`\lambda^*=1.5625,\,1,\,0.6944,\,0.4444,\,0.25`$ for $`\sigma_1=0.8,\,1,\,1.2,\,1.5,\,2`$; the numerical solution at $`r=30`$ agrees to $`2\cdot10^{-3}`$ (`code/riccati.py`). If $`L`$ is tied to $`\sigma_1`$ as in the calibration $`L=\sigma_1^4`$ of \[1, Section 9.6.2\], then $`\lambda^*\equiv1`$ and the derivative is $`0`$, still not positive. The credit-risk part is not examined here.

## Conjecture 9.5: dependence on the barrier

<div class="conjecture">

**Conjecture 6** (\[1, Conjecture 9.5\]). The monotone barrier $`g`$ induces the same monotonicity as the leverage ratio in the Merton model: increasing $`g`$ increases the plateau height and accelerates the convergence toward it.

</div>

The barrier is $`g(r)=\big(\sqrt{N^2+4r^2Q/\sigma^4}-N\big)/(2r^2)`$ \[1, (5.8)\]; for fixed $`N,\sigma`$ it is strictly increasing in $`Q`$.

<div class="proposition">

**Proposition 7**. *(a) If $`Q_1\le Q_2`$, the regular solutions satisfy $`\varphi_1\le\varphi_2`$ on $`(0,\infty)`$. (b) The plateaus satisfy $`\lambda_1^*\le\lambda_2^*`$, with equality if and only if $`L_1=L_2`$. (c) Increasing $`g`$ does not always increase the plateau: if $`Q_2=Q_1+h`$ with $`h\ge0`$ continuous, not zero, supported in $`[0,1]`$, then $`g_2\ge g_1`$, $`g_2\ne g_1`$, and $`\lambda_2^*=\lambda_1^*`$.*

</div>

<div class="proof">

*Proof.* (a) $`w=\varphi_2-\varphi_1`$ solves $`w'=-\big(r(\varphi_1+\varphi_2)+N/r\big)w+c(Q_2-Q_1)/r`$ with $`w(0^+)=c(Q_2(0)-Q_1(0))/N\ge0`$; by variation of constants $`w\ge0`$. (b), (c) follow from Theorem <a href="#thm:univ" data-reference-type="ref" data-reference="thm:univ">2</a>, since the plateau depends only on $`L`$. ◻

</div>

“Accelerates the convergence” is not defined precisely in \[1\], so that part is not settled.

## References

\[1\]  
D.-P. Covei, *The triality of radial nonlinear dynamics: analysis of Riccati, Schrödinger, and Hamilton–Jacobi–Bellman equations*, arXiv:2603.27772.
