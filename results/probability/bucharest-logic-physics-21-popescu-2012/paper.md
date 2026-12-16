# The free $`L^{3/2}`$ transport-entropy inequality on $`[-2,2]`$: an answer to Open Problems 1 and 2 of Popescu

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Popescu asked whether there is $`C>0`$ with $`C\,H(\mu,\nu)\le\big(\int|H\mu-H\nu|^{3/2}d\alpha\big)^{4/3}`$ for probability measures on $`[-2,2]`$ (Open Problem 1), and what the smallest exponent $`p`$ is for which the corresponding $`L^p`$ inequality holds (Open Problem 2); he showed that $`p<3/2`$ is impossible. We prove the inequality for $`p=3/2`$ in the equivalent trigonometric form given in the source. Hence the smallest exponent is $`p=3/2`$. The proof bounds the coefficient sum by a positive kernel and proves an $`L^{3/2}`$ bilinear estimate for that kernel by a dyadic decomposition near the endpoints.

## Statement

For $`p\ge1`$, \[1, (6.1)\] asks for $`C_p>0`$ with $`C_pH(\mu,\nu)\le\big(\int|H\mu-H\nu|^pd\alpha\big)^{2/p}`$ for all probability measures $`\mu,\nu`$ on $`[-2,2]`$, where $`\alpha`$ is the semicircle law.

<div class="conjecture">

**Conjecture 1** (\[1, Open Problems 1 and 2\]). (1) The inequality holds for $`p=3/2`$. (2) Is there $`3/2<p<2`$ for which it holds, and what is the smallest such $`p`$?

</div>

By approximation with measures $`\varphi\,d\beta`$, $`\psi\,d\beta`$ ($`\beta`$ the arcsine law), the source states that (6.1) is equivalent to the following \[1, (6.2)\]: for all $`n\ge1`$ and $`a_1,\dots,a_n\in\mathbb R`$,
``` math
\begin{equation}
\label{eq:62}
C_p\sum_{k=1}^n\frac{a_k^2}k\le\Big(\int_0^\pi\Big|\sum_{k=1}^na_k\sin(kt)\Big|^p\sin^{2-p}(t)\,dt\Big)^{2/p}.
\end{equation}
```
Directly: with $`x=2\cos t`$ and $`\mu-\nu=\varphi\,d\beta`$, $`\varphi=\sum c_nT_n(x/2)`$ with $`\sum|c_n|<\infty`$, one has $`H(\mu,\nu)=\sum c_n^2/(2n)`$ and $`H(\mu-\nu)(x)=-S(t)/\sin t`$, $`S=\sum c_n\sin(nt)`$, so <a href="#eq:62" data-reference-type="eqref" data-reference="eq:62">[eq:62]</a> gives (6.1) for such measures without approximation.

## The inequality for $`p=3/2`$

<div id="thm" class="theorem">

**Theorem 2**. *There is an absolute constant $`C`$ such that for all real $`c_1,\dots,c_N`$ and $`S(t)=\sum c_n\sin(nt)`$,
``` math
\sum_n\frac{c_n^2}n\le C\Big(\int_0^\pi|S(t)|^{3/2}\sin^{1/2}(t)\,dt\Big)^{4/3}.
```*

</div>

<div class="proof">

*Proof.* *Step 1 (positive kernel).* $`c_n=\frac2\pi\int_0^\pi S\sin(nt)\,dt`$. For $`0<r<1`$, $`\sum_nr^{2n}\frac{c_n^2}n=\frac4{\pi^2}\iint S(t)S(u)K_r(t,u)\,dt\,du`$ with $`K_r=\sum_n\frac{r^{2n}}n\sin(nt)\sin(nu)=\frac14\log\Big(1+\frac{4r^2\sin t\sin u}{|1-r^2e^{i(t-u)}|^2}\Big)`$, from $`\sum_nr^{2n}\cos(n\theta)/n=-\log|1-r^2e^{i\theta}|`$ and $`|1-r^2e^{i(t+u)}|^2-|1-r^2e^{i(t-u)}|^2=4r^2\sin t\sin u`$. Since $`|1-r^2e^{i\theta}|^2-r^2|1-e^{i\theta}|^2=(1-r^2)^2\ge0`$, we get $`0\le K_r\le K:=\frac14\log(1+q)`$, $`q=\frac{\sin t\sin u}{\sin^2((t-u)/2)}`$, and $`K_r\to K`$. $`S`$ is bounded and $`K\in L^1`$; monotone convergence on the left and dominated convergence on the right give $`\sum_n\frac{c_n^2}n\le\frac4{\pi^2}\iint|S(t)||S(u)|K(t,u)`$.

*Step 2.* Put $`F=|S|\sin^{1/3}`$ and $`k=K(\sin t\sin u)^{-1/3}`$. Then the right side is $`\frac4{\pi^2}\iint k\,F\otimes F`$ and $`\|F\|_{3/2}^{3/2}=\int|S|^{3/2}\sin^{1/2}`$. So it suffices to prove the lemma below. ◻

</div>

<div class="lemma">

**Lemma 3**. *For $`f,g\ge0`$ on $`(0,\pi)`$, $`B(f,g)=\iint k(t,u)f(t)g(u)\,dt\,du\le C\|f\|_{3/2}\|g\|_{3/2}`$.*

</div>

<div class="proof">

*Proof.* Let $`\delta(t)=\min(t,\pi-t)`$. Then $`\frac2\pi\delta\le\sin\le\delta`$ and $`|\sin\frac{t-u}2|\ge\frac{|t-u|}\pi`$, so $`q\le Q:=\pi^2\delta(t)\delta(u)/|t-u|^2`$ and $`(\sin t\sin u)^{-1/3}\le C(\delta(t)\delta(u))^{-1/3}`$. We use $`\log(1+q)\le q`$ and $`\log(1+q)\le4q^{1/4}`$. Let $`L_j=\{t:2^{-j-1}\frac\pi2<\delta(t)\le2^{-j}\frac\pi2\}`$, $`j\ge0`$ (total length $`2^{-j-1}\pi`$), $`x_j=\|f1_{L_j}\|_{3/2}`$, $`y_j=\|g1_{L_j}\|_{3/2}`$. By Hölder, $`\|f1_{L_j}\|_1\le C2^{-j/3}x_j`$.

\(i\) $`t\in L_i`$, $`u\in L_j`$, $`i\ge j+2`$: $`|t-u|\ge\delta(u)-\delta(t)\ge\delta(u)/2`$, so $`Q\le4\pi^2\delta(t)/\delta(u)\le C2^{-(i-j)}`$ and $`k\le C2^{-|i-j|}2^{(i+j)/3}`$. The block is at most $`C2^{-|i-j|}x_iy_j`$.

\(ii\) $`|i-j|\le1`$: $`k\le C2^{2i/3}Q^{1/4}\le C2^{i/6}|t-u|^{-1/2}`$. For $`i\ge3`$, pairs on opposite sides of $`\pi/2`$ have $`|t-u|\ge\pi/2`$, and their block is at most $`C2^{i/6}2^{-2i/3}x_iy_j`$. The other pairs lie in an interval $`J`$ with $`|J|\le C2^{-i}`$; Young’s inequality with exponents $`\frac23+\frac23+\frac23=2`$ gives $`\iint_{J\times J}|t-u|^{-1/2}f(t)g(u)\le\big\||s|^{-1/2}1_{|s|\le|J|}\big\|_{3/2}\|f1_J\|_{3/2}\|g1_J\|_{3/2}=4|J|^{1/6}\|f1_J\|_{3/2}\|g1_J\|_{3/2}`$, and $`2^{i/6}|J|^{1/6}\le C`$. So the block is at most $`C(x_{i-1}+x_i+x_{i+1})(y_{i-1}+y_i+y_{i+1})`$.

Summing, $`B(f,g)\le C\sum_{i,j}2^{-|i-j|}x_iy_j\le C'\|x\|_{\ell^2}\|y\|_{\ell^2}\le C'\|x\|_{\ell^{3/2}}\|y\|_{\ell^{3/2}}=C'\|f\|_{3/2}\|g\|_{3/2}`$. ◻

</div>

## Consequences

<div class="corollary">

**Corollary 4**. *Inequality <a href="#eq:62" data-reference-type="eqref" data-reference="eq:62">[eq:62]</a> holds for $`p=3/2`$, so Open Problem 1 has a positive answer (for all probability measures by the equivalence stated in \[1\], and directly for measures whose difference is $`\varphi\,d\beta`$ with absolutely summable Chebyshev coefficients, for example $`\varphi\in C^1`$). For $`3/2\le p\le2`$ the inequality (6.1) also holds, since $`\alpha`$ is a probability measure and $`\big(\int|h|^{3/2}d\alpha\big)^{2/3}\le\big(\int|h|^pd\alpha\big)^{1/p}`$. With the source’s result that $`p<3/2`$ is impossible, the smallest exponent in Open Problem 2 is $`p=3/2`$.*

</div>

The approximation argument behind the equivalence of (6.1) and (6.2) is the one of \[1\]; we do not repeat it. The program `code/ratio62.c` evaluates the ratio of the two sides of <a href="#eq:62" data-reference-type="eqref" data-reference="eq:62">[eq:62]</a> at $`p=3/2`$ for the extremal family of the source and for random coefficients; the ratio stays bounded, as the theorem requires.

## References

\[1\]  
I. Popescu, *Local functional inequalities in one dimensional free probability*, arXiv:1209.2970.
