# The free log-Sobolev inequality LSI$`(1/2)`$ on the circle fails: a counterexample to Conjecture 2 of Popescu

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Popescu proved the free log-Sobolev inequality LSI$`(1/4)`$ on the circle for the potential $`Q\equiv0`$ and conjectured that LSI$`(1/2)`$ holds. We show that LSI$`(1/2)`$ is false. For the densities $`2\pi f=1+a\cos x+c\cos2x`$ we compute the free entropy and the free Fisher information in closed form; LSI$`(1/2)`$ fails whenever $`-a^2<c<0`$. The failure occurs arbitrarily close to the uniform measure, at fourth order. A numerical search gives the bound $`\rho^*\le0.462`$ for the best constant. The companion transportation conjecture T$`(1/2)`$ is not affected.

## Statement

Let $`\mathbb T`$ be the unit circle and $`\alpha`$ the normalized Haar measure. For $`Q\equiv0`$ and a smooth probability measure $`\mu`$ on $`\mathbb T`$, \[1, Section 8.2\] uses
``` math
E(\mu)=-\iint\log|z-w|\,\mu(dz)\mu(dw),\qquad I(\mu)=\int (H\mu)^2\,d\mu,\qquad H\mu(x)=\mathrm{p.v.}\!\int\cot\frac{x-y}{2}\,\mu(dy).
```
Then $`E(\alpha)=0`$ and $`E(\mu)\ge0`$. LSI$`(\rho)`$ is the inequality $`E(\mu)-E(\alpha)\le \frac{1}{4\rho}I(\mu)`$ for all smooth $`\mu`$ \[1, (8.9)\]. Popescu proves LSI$`(1/4)`$ for $`Q\equiv0`$ \[1, Theorem 7\] and LSI$`((1+\delta)/4)`$ for some $`\delta>0`$ \[1, Proposition 7\].

<div class="conjecture">

**Conjecture 1** (\[1, Conjecture 2\]). For $`Q\equiv0`$, LSI$`(1/2)`$ holds, that is, $`I(\mu)\ge2E(\mu)`$ for every smooth probability measure $`\mu`$.

</div>

## A two-mode family

<div id="prop:fam" class="proposition">

**Proposition 2**. *Let $`\mu`$ have density $`f`$ with $`2\pi f(x)=1+a\cos x+c\cos2x>0`$. Then
``` math
E(\mu)=\frac{a^2}{4}+\frac{c^2}{8},\qquad I(\mu)=\frac{a^2+c^2}{2}+\frac{a^2c}{4},\qquad I(\mu)-2E(\mu)=\frac{c\,(c+a^2)}{4}.
```*

</div>

<div class="proof">

*Proof.* With $`\hat\mu(n)=\int e^{-inx}\mu(dx)`$ we have $`\hat\mu(\pm1)=a/2`$, $`\hat\mu(\pm2)=c/2`$, and $`\hat\mu(n)=0`$ for $`|n|\ge3`$. Since $`-\log|1-e^{it}|=\sum_{n\ge1}\cos(nt)/n`$, we get $`E(\mu)=\sum_{n\ge1}|\hat\mu(n)|^2/n=a^2/4+c^2/8`$. Since $`\frac1{2\pi}\mathrm{p.v.}\!\int\cot\frac{x-y}{2}\cos(ny)\,dy=\sin(nx)`$ and the constant has zero conjugate, $`H\mu(x)=a\sin x+c\sin2x`$. Write $`\langle g\rangle=\frac1{2\pi}\int_0^{2\pi}g`$. Then $`I(\mu)=\langle (a\sin x+c\sin2x)^2(1+a\cos x+c\cos2x)\rangle`$. The elementary averages $`\langle\sin^2x\rangle=\langle\sin^22x\rangle=\frac12`$, $`\langle\sin x\sin2x\cos x\rangle=\frac14`$, $`\langle\sin^2x\cos2x\rangle=-\frac14`$, and the vanishing of the other products give $`I=\frac{a^2+c^2}{2}+2ac\cdot a\cdot\frac14+c\cdot a^2\cdot(-\frac14)=\frac{a^2+c^2}{2}+\frac{a^2c}{4}`$. ◻

</div>

<div class="theorem">

**Theorem 3**. *Conjecture 2 of \[1\] is false. For example, $`a=\frac7{10}`$, $`c=-\frac14`$ gives a smooth density with $`2\pi f\ge\frac1{20}`$ and $`E=\frac{417}{3200}`$, $`I=\frac{393}{1600}`$, so $`I/E=\frac{262}{139}<2`$.*

</div>

<div class="proof">

*Proof.* By Proposition <a href="#prop:fam" data-reference-type="ref" data-reference="prop:fam">2</a>, $`I-2E<0`$ when $`-a^2<c<0`$. For the example, with $`t=\cos x\in[-1,1]`$, $`2\pi f=\frac54+\frac7{10}t-\frac12t^2\ge\frac54-\frac7{10}-\frac12=\frac1{20}`$. ◻

</div>

<div class="remark">

*Remark 4*. For $`c=0`$ one has $`I=2E`$, so LSI$`(1/2)`$ is sharp at second order around $`\alpha`$, as the source expects. The family $`2\pi f=1+\varepsilon\cos x-\frac{\varepsilon^2}{2}\cos2x`$ ($`0<\varepsilon<\sqrt3-1`$) gives $`I=\frac{\varepsilon^2}{2}<\frac{\varepsilon^2}{2}+\frac{\varepsilon^4}{16}=2E`$: the inequality fails arbitrarily close to $`\alpha`$, and the cubic term of $`I`$ decides.

</div>

## Numerical bound on the best constant

A random search over trigonometric densities of degree $`6`$ (`code/lsi_search.c`) finds a density, certified positive, with $`I/E=1.84724`$ by exact quadrature of the Fourier formulas (`code/verify.py`); an independent principal-value quadrature (`code/direct.py`) agrees within discretisation error. So the best constant $`\rho^*`$ in LSI$`(\rho)`$ for $`Q\equiv0`$ satisfies $`\frac14<\rho^*\le\frac{1.84724}{4}<0.462`$. The exact example of the theorem is checked in rational arithmetic by `code/simple.py`.

<div class="remark">

*Remark 5*. LSI$`(\rho)`$ implies the transportation inequality T$`(\rho)`$ \[1, Theorem 10\], not conversely. So the conjecture T$`(1/2)`$ \[1, Conjecture 1\] is not affected by this counterexample.

</div>

## References

\[1\]  
I. Popescu, *Free functional inequalities on the circle*, arXiv:1511.05274.
