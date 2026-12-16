# The first nonlocal $`p`$-eigenvalue and decay estimates for kernels $`\psi(y-a(x))`$ with a nonlinear diffeomorphism $`a`$

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Ignat, Pinasco, Rossi and San Antolin computed the first eigenvalue $`\lambda_{1,p}(\mathbb R^d)`$ of the nonlocal $`p`$-Laplacian with kernel $`K(x,y)=\psi(y-a(x))+\psi(x-a(y))`$ for linear $`a(x)=Ax`$, deduced decay estimates for the evolution problem, and left the case of a general diffeomorphism $`a`$ open. We give a partial extension. For every $`C^1`$ diffeomorphism $`a`$ whose inverse has Jacobian determinant between $`\alpha`$ and $`\beta`$, $`\lambda_{1,p}\ge2\,\mathrm{dist}\big(1,[\alpha^{1/p},\beta^{1/p}]\big)^p\int\psi`$; hence the decay estimates hold whenever $`|\det Da|`$ stays uniformly away from $`1`$. If $`a-A`$ is bounded for an invertible matrix $`A`$, then $`\lambda_{1,p}(a)\le\lambda_{1,p}(A)`$; if moreover $`|\det Da|\equiv|\det A|`$, the formula $`\lambda_{1,p}=2\,\big|\,|\det A|^{-1/p}-1\big|^p\int\psi`$ of the linear case holds unchanged. The general case (Jacobian taking values on both sides of $`1`$, or $`a`$ far from linear at infinity) stays open.

## Setting and question

Let $`\psi\ge0`$ be bounded, supported in the unit ball, with $`m=\int\psi>0`$, and let $`a:\mathbb R^d\to\mathbb R^d`$ be a $`C^1`$ diffeomorphism. Put $`K(x,y)=\psi(y-a(x))+\psi(x-a(y))`$ and, for $`1\le p<\infty`$,
``` math
\lambda_{1,p}(a)=\inf_{0\ne u\in L^p}\frac{F(u)}{\|u\|_p^p},\qquad F(u)=\iint K(x,y)|u(x)-u(y)|^p\,dx\,dy .
```
For $`a(x)=Ax`$, \[1, Theorem 1.1\] gives $`\lambda_{1,p}=2\,\big|\,|\det A|^{-1/p}-1\big|^p m`$, and \[1, Theorem 1.2\] gives decay estimates for $`u_t=\int K(x,y)|u(y)-u(x)|^{p-2}(u(y)-u(x))\,dy`$. The source states: *“The extension of these results to the case of a general diffeomorphism $`a`$ of $`\mathbb R^d`$ is left as an open problem.”*

## A lower bound

<div id="lem:F" class="lemma">

**Lemma 1**. *For $`u\in L^p`$ and $`g_z(x)=u(a(x)+z)`$, $`F(u)=2\int\psi(z)\,\|u-g_z\|_p^p\,dz`$, and $`\|g_z\|_p^p=\int|u(w)|^p\,J(w-z)\,dw`$ with $`J=|\det D(a^{-1})|`$.*

</div>

<div class="proof">

*Proof.* Exchanging $`x`$ and $`y`$ in the second term of $`K`$ gives $`F(u)=2\iint\psi(y-a(x))|u(x)-u(y)|^p\,dx\,dy`$; substitute $`y=a(x)+z`$ for fixed $`x`$. For the norm, substitute $`w=a(x)+z`$. ◻

</div>

<div id="thm:lower" class="theorem">

**Theorem 2**. *Assume $`0<\alpha\le J\le\beta<\infty`$ on $`\mathbb R^d`$. Put $`\delta_p=(\alpha^{1/p}-1)^p`$ if $`\alpha>1`$, $`\delta_p=(1-\beta^{1/p})^p`$ if $`\beta<1`$, and $`\delta_p=0`$ otherwise. Then $`\lambda_{1,p}(a)\ge2\,\delta_p\,m`$ for every $`1\le p<\infty`$.*

</div>

<div class="proof">

*Proof.* By Lemma <a href="#lem:F" data-reference-type="ref" data-reference="lem:F">1</a>, $`\alpha^{1/p}\|u\|_p\le\|g_z\|_p\le\beta^{1/p}\|u\|_p`$, so the reverse triangle inequality gives $`\|u-g_z\|_p\ge\big|\|u\|_p-\|g_z\|_p\big|\ge\delta_p^{1/p}\|u\|_p`$. Integrate against $`\psi`$. ◻

</div>

<div id="cor:decay" class="corollary">

**Corollary 3**. *Assume $`0<\alpha\le J\le\beta`$ and $`1\notin[\alpha,\beta]`$ (equivalently, $`|\det Da|`$ stays uniformly above $`1`$ or uniformly below $`1`$). Then the conclusions of \[1, Theorem 1.2\] hold: for $`u_0\in L^1\cap L^\infty`$ and $`r\in[1,\infty)`$, $`\|u(t)\|_r\le Ct^{-(r-1)/(p-2)}`$ if $`2<p<\infty`$, and $`\|u(t)\|_r\le Ce^{-\gamma t}`$ if $`1<p\le2`$.*

</div>

<div class="proof">

*Proof.* The proof of \[1, Theorem 1.2\] (Section 4 there) uses only: $`K\ge0`$ is symmetric and $`\sup_x\int K(x,y)\,dy\le(1+\beta)m<\infty`$, which give well-posedness, the comparison principle and $`\|u(t)\|_1\le\|u_0\|_1`$, $`\|u(t)\|_\infty\le\|u_0\|_\infty`$; and the positivity of $`\lambda_{1,q}`$ for the exponents $`q\ge p`$ used there. Under the hypothesis, $`\delta_q>0`$ for every $`q\ge1`$, so Theorem <a href="#thm:lower" data-reference-type="ref" data-reference="thm:lower">2</a> supplies $`\lambda_{1,q}(a)>0`$, and the argument applies verbatim. ◻

</div>

## An upper bound and the exact value

<div id="thm:upper" class="theorem">

**Theorem 4**. *Let $`A`$ be invertible and assume $`b=a-A`$ is bounded. Then $`\lambda_{1,p}(a)\le\lambda_{1,p}(A)=2\,\big|\,|\det A|^{-1/p}-1\big|^p m`$. If moreover $`|\det Da|\equiv|\det A|`$, then equality holds.*

</div>

<div class="proof">

*Proof.* Let $`\varphi`$ be continuous with compact support and $`\|\varphi\|_p=1`$, and put $`u_R(x)=\varphi(x/R)`$. Substituting $`x=Rx'`$ and $`y=a(Rx')+z`$ in the formula of Lemma <a href="#lem:F" data-reference-type="ref" data-reference="lem:F">1</a> gives
``` math
\frac{F(u_R)}{\|u_R\|_p^p}=2\iint\psi(z)\Big|\varphi(x')-\varphi\Big(Ax'+\tfrac{b(Rx')+z}{R}\Big)\Big|^p\,dz\,dx' .
```
For $`R\ge1`$ the integrand vanishes unless $`|x'|\le\|A^{-1}\|(\rho+\|b\|_\infty+1)`$, where $`\mathrm{supp}\,\varphi\subseteq\{|w|\le\rho\}`$, and it converges pointwise as $`R\to\infty`$. By dominated convergence, $`\lambda_{1,p}(a)\le2m\,\|\varphi-\varphi\circ A\|_p^p`$. The map $`\varphi\mapsto\|\varphi-\varphi\circ A\|_p`$ is continuous on $`L^p`$, and \[1, Lemma 3.4\] gives $`L^p`$-normalized $`\varphi_n`$ with $`\|\varphi_n-\varphi_n\circ A\|_p^p\to\big|1-|\det A|^{-1/p}\big|^p`$; approximating them by continuous compactly supported functions gives $`\lambda_{1,p}(a)\le\lambda_{1,p}(A)`$. If $`|\det Da|\equiv|\det A|`$, then $`J\equiv|\det A|^{-1}`$, so $`\alpha=\beta=|\det A|^{-1}`$ in Theorem <a href="#thm:lower" data-reference-type="ref" data-reference="thm:lower">2</a>, whose bound is then $`2\,\big|\,|\det A|^{-1/p}-1\big|^p m`$. ◻

</div>

<div class="example">

**Example 5**. Let $`A`$ be invertible and $`h(x_1,\dots,x_d)=(x_1+\sin x_2,x_2,\dots,x_d)`$ ($`d\ge2`$). Then $`a=A\circ h`$ is a nonlinear diffeomorphism with $`|\det Da|\equiv|\det A|`$ and $`a-A`$ bounded, so $`\lambda_{1,p}(a)=2\,\big|\,|\det A|^{-1/p}-1\big|^p\int\psi`$, and, if $`|\det A|\ne1`$, the decay estimates hold.

</div>

<div class="remark">

*Remark 6*. Not covered: diffeomorphisms whose Jacobian takes values on both sides of $`1`$ (then Theorem <a href="#thm:lower" data-reference-type="ref" data-reference="thm:lower">2</a> gives only $`\lambda_{1,p}\ge0`$, and $`\lambda_{1,p}`$ may well vanish), and diffeomorphisms that are not a bounded perturbation of a linear map at infinity, for which no upper bound of this type is proved here. The limit $`p\to\infty`$ of \[1, Theorem 1.3\] is also not treated.

</div>

## References

\[1\]  
L. I. Ignat, D. Pinasco, J. D. Rossi and A. San Antolin, *Decay estimates for nonlinear nonlocal diffusion problems in the whole space*, arXiv:1207.2565.
