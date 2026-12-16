# Algebraic convergence in a double-root case of the Abel equation $`y'=y^3-y^2-y+\frac x{x+1}`$

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Covei lists as open the treatment of Abel equations whose asymptotic equilibrium is a double root, as in the literature example $`y'=y^3-y^2-y+x/(x+1)`$, where the limiting polynomial is $`(y-1)^2(y+1)`$. For this example we prove that the solution with $`y(0)=0`$ is global, nondecreasing, tends to $`1`$, and satisfies $`\sqrt{2(x+1)}\,(1-y(x))\to1`$; the convergence is algebraic with rate $`x^{-1/2}`$. The proof uses only a trapping region below the slow branch and an explicit supersolution. The general double-root theory stays open.

## Question

<div class="conjecture">

**Conjecture 1** (\[1, concluding section, open direction 4\]). A complete treatment of the cases where the asymptotic equilibrium is a double root (such as the original Case 3 of the literature, leading to algebraic rather than exponential convergence) remains open.

</div>

The source replaces the example $`a_0(x)=x/(x+1)`$ because its limiting polynomial $`y^3-y^2-y+1=(y-1)^2(y+1)`$ has the double root $`1`$ \[1, Section 7.4\]. We treat this example.

## Result

<div class="theorem">

**Theorem 2**. *Let $`y'=F(x,y):=y^3-y^2-y+\frac x{x+1}`$, $`y(0)=0`$, $`x\ge0`$. Then $`y`$ exists for all $`x\ge0`$, is nondecreasing, $`0\le y<1`$, $`y(x)\to1`$, and
``` math
\lim_{x\to\infty}\sqrt{2(x+1)}\,\big(1-y(x)\big)=1 .
```*

</div>

<div class="proof">

*Proof.* Note $`F(x,y)=p_x(y):=(y-1)^2(y+1)-\frac1{x+1}`$.

*Slow branch.* On $`[0,1)`$, $`p_x'(y)=(y-1)(3y+1)<0`$, $`p_x(0)\ge0`$ and $`p_x(1)<0`$, so $`p_x`$ has a unique zero $`E(x)\in[0,1)`$, with $`p_x>0`$ on $`[0,E)`$ and $`p_x<0`$ on $`(E,1]`$; $`E(0)=0`$ and $`E`$ is increasing. With $`s=1-E`$: $`s^2(2-s)=\frac1{x+1}`$, hence $`s^2\ge\frac1{2(x+1)}`$.

*Trapping.* At $`y=1`$, $`F<0`$, and at $`y=0`$, $`F\ge0`$; so $`0\le y<1`$ and $`y`$ is global. If $`y(x_1)>E(x_1)`$ for some $`x_1`$, let $`x^*=\sup\{x<x_1:y(x)\le E(x)\}`$. On $`(x^*,x_1]`$, $`y>E`$ gives $`y'<0`$, so $`y(x_1)<y(x^*)=E(x^*)\le E(x_1)`$, a contradiction. So $`y\le E`$, $`y'\ge0`$, and $`y\to l\le1`$. If $`l<1`$, then $`F(x,y(x))\to(l-1)^2(l+1)>0`$ and $`y\to\infty`$, a contradiction. So $`y\to1`$.

*Lower bound.* $`v:=1-y\ge1-E\ge\frac1{\sqrt{2(x+1)}}`$.

*Upper bound.* $`v'=G(x,v):=\frac1{x+1}-v^2(2-v)`$, and $`\partial_vG=-v(4-3v)<0`$ for $`0<v<1`$. Let $`c>1/\sqrt2`$ and $`w=c(x+1)^{-1/2}`$. Then $`w'-G(x,w)=-\frac{c}{2}(x+1)^{-3/2}+\frac{2c^2-1}{x+1}-c^3(x+1)^{-3/2}\ge\frac\delta{x+1}`$ for $`x\ge X_c`$, with $`\delta=(2c^2-1)/2`$. After $`X_c`$, $`v`$ cannot cross $`w`$ upward, since at $`v=w`$, $`v'=G(x,w)<w'`$. And $`v\le w`$ somewhere after $`X_c`$: otherwise $`d=v-w>0`$ and $`d'\le G(x,w)-w'\le-\delta/(x+1)`$, so $`d\to-\infty`$. Hence $`\limsup\sqrt{x+1}\,v\le c`$ for every $`c>1/\sqrt2`$. ◻

</div>

<div class="remark">

*Remark 3*. The same sub- and supersolution argument applies to $`y'=P(y)-\varepsilon(x)`$ with a double root $`L`$ of $`P`$, $`P''(L)>0`$, and $`\varepsilon(x)\sim\varepsilon_0/x`$. Numerically (`code/abel.py`, RK4 with two step sizes), $`\sqrt{2(x+1)}(1-y)=1.1403,1.0379,1.0114,1.0036,1.0011`$ at $`x=10,10^2,\dots,10^5`$, and $`x(E(x)-y(x))\to0.125`$; the second-order term is not proved.

</div>

## References

\[1\]  
D.-P. Covei, *Asymptotic plateaus for generalized Abel equations with financial applications*, arXiv:2605.02831.
