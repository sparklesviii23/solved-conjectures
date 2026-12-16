# When is the first nonlocal $`p`$-eigenvalue in $`\mathbb R^d`$ attained? An answer to a question of Ignat, Pinasco, Rossi and San Antolin

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

For the kernel $`K(x,y)=\psi(y-Ax)+\psi(x-Ay)`$ with $`A`$ invertible, Ignat, Pinasco, Rossi and San Antolin computed the first nonlocal $`p`$-eigenvalue $`\lambda_{1,p}(\mathbb R^d)=2\,\big|\,|\det A|^{-1/p}-1\big|^p\int\psi`$ and remarked that it is not known whether the infimum is attained. We answer the question completely. For $`1<p<\infty`$ the infimum is never attained. For $`p=1`$ it is attained if and only if all eigenvalues of $`A`$ have modulus $`>1`$, or all have modulus $`<1`$; then the indicator function of a large ball for an adapted norm is a minimizer. The proof of non-attainment for $`p=1`$ reduces to a growth lemma: a set $`S`$ of finite positive measure cannot satisfy $`BS+Z\subseteq S`$ (almost everywhere) when $`B`$ has an eigenvalue of modulus at least $`1`$ and $`|Z|>0`$.

## Setting

Let $`\psi\ge0`$ be bounded, supported in the unit ball, with $`\int\psi>0`$, let $`A\in\mathbb R^{d\times d}`$ be invertible and $`K(x,y)=\psi(y-Ax)+\psi(x-Ay)`$ \[1, (1.3)\]. For $`1\le p<\infty`$,
``` math
\lambda_{1,p}(\mathbb R^d)=\inf_{0\ne u\in L^p(\mathbb R^d)}\frac{F(u)}{\|u\|_p^p},\qquad F(u)=\iint K(x,y)|u(x)-u(y)|^p\,dx\,dy,
```
and \[1, Theorem 1.1\] gives $`\lambda_{1,p}(\mathbb R^d)=2\big|\,|\det A|^{-1/p}-1\big|^p\int\psi`$.

<div class="conjecture">

**Conjecture 1** (\[1, Section 1\]). Due to the lack of compactness it is not known if the infimum is achieved.

</div>

## A formula

<div id="lem" class="lemma">

**Lemma 2**. *For $`u\in L^p`$, with $`g_z(x)=u(Ax+z)`$,
``` math
F(u)=2\int\psi(z)\,\|u-g_z\|_p^p\,dz\ \ge\ \lambda_{1,p}(\mathbb R^d)\,\|u\|_p^p .
```
Equality holds if and only if $`\|u-g_z\|_p=\big|\|u\|_p-\|g_z\|_p\big|`$ for almost every $`z`$ in $`Z=\{\psi>0\}`$.*

</div>

<div class="proof">

*Proof.* Exchanging $`x`$ and $`y`$ in the second term of $`K`$ gives $`F(u)=2\iint\psi(y-Ax)|u(x)-u(y)|^pdx\,dy`$; substitute $`y=Ax+z`$ for fixed $`x`$. Since $`\|g_z\|_p^p=|\det A|^{-1}\|u\|_p^p`$, the reverse triangle inequality gives $`\|u-g_z\|_p\ge\|u\|_p\,\big|1-|\det A|^{-1/p}\big|`$ for every $`z`$; integrating against $`\psi`$ gives the bound, and equality of the integrals forces equality for a.e. $`z\in Z`$. ◻

</div>

<div id="lem:inv" class="lemma">

**Lemma 3**. *If $`u\in L^p`$ and $`u(\cdot+h)=u`$ a.e. for all $`h`$ in a set of positive measure, then $`u=0`$.*

</div>

<div class="proof">

*Proof.* $`H=\{h:u(\cdot+h)=u\ \text{a.e.}\}`$ is a subgroup of $`\mathbb R^d`$, closed because translation is continuous in $`L^p`$. If it has positive measure, it contains a neighbourhood of $`0`$ (Steinhaus), so $`H=\mathbb R^d`$ and $`u`$ is a.e. constant; being in $`L^p`$, $`u=0`$. ◻

</div>

<div id="lem:grow" class="lemma">

**Lemma 4** (growth). *Let $`B\in GL_d(\mathbb R)`$ have an eigenvalue of modulus at least $`1`$, and let $`Z,S\subseteq\mathbb R^d`$ be measurable with $`|Z|>0`$ and $`|S|>0`$. If $`Bx+z\in S`$ for almost every $`(x,z)\in S\times Z`$, then $`|S|=\infty`$.*

</div>

<div class="proof">

*Proof.* Suppose $`|S|<\infty`$. Let $`Y_0`$ be uniform on $`S`$ and $`Z_1,Z_2,\dots`$ uniform on $`Z`$ (replace $`Z`$ by a subset of finite positive measure), all independent, and $`X_0=Y_0`$, $`X_j=BX_{j-1}+Z_j`$. The law of $`X_{j-1}`$ is absolutely continuous and concentrated on $`S`$, so the law of $`(X_{j-1},Z_j)`$ is absolutely continuous on $`S\times Z`$; hence $`X_j\in S`$ almost surely, by induction for all $`j`$. Let $`f_k`$ be the density of $`X_k=B^kY_0+\sum_{m=0}^{k-1}B^mZ_{k-m}`$. Then $`f_k=0`$ a.e. outside $`S`$, so $`|S|\ge|\{f_k>0\}|`$.

*Positivity.* Let $`S',Z'`$ be the sets of Lebesgue density points of $`S`$ and $`Z`$. If $`z=B^ks+\sum_{m=0}^{k-1}B^mz_m`$ with $`s\in S'`$ and $`z_m\in Z'`$, then $`f_k(z)>0`$. Indeed, $`f_k(z)`$ is a positive multiple of the measure of the set of $`(w_0,\dots,w_{k-1})\in\prod_m B^mZ`$ with $`z-\sum_m w_m\in B^kS`$. Linear isomorphisms preserve density points, a product of density points is a density point of the product set, and the preimage of a set of density $`1`$ at $`B^ks`$ under the linear surjection $`(w_m)\mapsto z-\sum_m w_m`$ has density $`1`$ at $`(B^mz_m)_m`$. So the set has density $`1`$ at $`(B^mz_m)_m`$, hence positive measure.

*Growth.* Let $`L`$ (resp. $`M`$) be the sum of the real generalized eigenspaces of $`B`$ for eigenvalues of modulus $`\ge1`$ (resp. $`<1`$). Then $`\mathbb R^d=L\oplus M`$, both are $`B`$-invariant, $`\ell=\dim L\ge1`$, and the projection $`\pi`$ onto $`L`$ along $`M`$ satisfies $`\pi B=B_L\pi`$ with $`|\det B_L|\ge1`$. Up to a constant factor, Lebesgue measure is the product of Lebesgue measures on $`L`$ and $`M`$. By Fubini there is $`\ell_0\in L`$ whose fibre $`F=Z'\cap\pi^{-1}(\ell_0)`$ has positive $`M`$-measure, and $`|\pi(Z')|_L>0`$. Put $`Y=B^kS'+\sum_{m=1}^{k-1}B^mZ'`$. For every $`y\in Y`$ the set $`F+y\subseteq Z'+Y`$ lies in the fibre over $`\ell_0+\pi(y)`$, so $`|Z'+Y|\ge c\,|F|_M\,|\pi(Y)|_L`$. Moreover $`\pi(Y)`$ contains a translate of $`\sum_{m=1}^{k-1}B_L^m\pi(Z')`$, and by the Brunn–Minkowski inequality in $`L`$,
``` math
|\pi(Y)|_L\ \ge\ \Big(\sum_{m=1}^{k-1}|B_L^m\pi(Z')|_L^{1/\ell}\Big)^{\ell}\ \ge\ (k-1)^{\ell}\,|\pi(Z')|_L .
```
(All sets here are analytic, hence measurable.) Thus $`|S|\ge|\{f_k>0\}|\ge|Z'+Y|\ge c'(k-1)^\ell\to\infty`$, a contradiction. ◻

</div>

## Results

<div class="theorem">

**Theorem 5**. *(a) If $`1<p<\infty`$, the infimum defining $`\lambda_{1,p}(\mathbb R^d)`$ is not attained. (b) If $`p=1`$ and $`|\det A|=1`$, it is not attained. (c) If $`p=1`$ and all eigenvalues of $`A`$ have modulus $`>1`$, or all have modulus $`<1`$, it is attained by the indicator function of a ball (for a suitable norm) of large radius. (d) If $`p=1`$ and $`A`$ has an eigenvalue of modulus $`\le1`$ and an eigenvalue of modulus $`\ge1`$, it is not attained. In particular, for $`p=1`$ the infimum is attained if and only if the spectrum of $`A`$ lies entirely outside, or entirely inside, the closed unit circle.*

</div>

<div class="proof">

*Proof.* (a) Let $`u\ne0`$ attain it. By Lemma <a href="#lem" data-reference-type="ref" data-reference="lem">2</a>, for a.e. $`z\in Z`$, $`\|u-g_z\|_p=\big|\|u\|_p-\|g_z\|_p\big|`$. In the strictly convex space $`L^p`$, $`\|f\|_p=\|(f-g)+g\|_p=\|f-g\|_p+\|g\|_p`$ forces $`g=sf`$ with $`s\ge0`$ (and symmetrically), so $`g_z=t\,u`$ with $`t=|\det A|^{-1/p}`$, for a.e. $`z\in Z`$. For a.e. $`z,z'\in Z`$ this gives $`u(Ax+z)=u(Ax+z')`$ for a.e. $`x`$, that is $`u(w)=u(w+z'-z)`$ for a.e. $`w`$. The differences $`z'-z`$ over a.e. $`(z,z')\in Z\times Z`$ fill a set of positive measure, so $`u=0`$ by Lemma <a href="#lem:inv" data-reference-type="ref" data-reference="lem:inv">3</a>, a contradiction.

\(b\) Here $`\lambda_{1,1}=0`$, and $`F(u)=0`$ forces $`g_z=u`$ for a.e. $`z\in Z`$; conclude as in (a).

\(c\) Suppose all eigenvalues of $`A`$ have modulus $`<1`$. Then there is a norm $`\|\cdot\|`$ on $`\mathbb R^d`$ and $`q<1`$ with $`\|Ax\|\le q\|x\|`$. Let $`c=\sup_{|z|\le1}\|z\|`$ and $`E=\{\|x\|\le R\}`$ with $`R\ge c/(1-q)`$. Then $`AE+Z\subseteq E`$, so $`u=\mathbf 1_E`$ satisfies $`u(x)\le u(Ax+z)`$ for all $`x`$ and $`z\in Z`$. Hence $`\|u-g_z\|_1=\int(g_z-u)=(|\det A|^{-1}-1)|E|=\big|\|u\|_1-\|g_z\|_1\big|`$, and equality holds in Lemma <a href="#lem" data-reference-type="ref" data-reference="lem">2</a>. If all eigenvalues have modulus $`>1`$, apply the same to $`A^{-1}`$: with $`\|A^{-1}x\|\le q\|x\|`$ and $`R\ge qc/(1-q)`$, $`A^{-1}(E-Z)\subseteq E`$, so $`u(Ax+z)\le u(x)`$ and $`\|u-g_z\|_1=(1-|\det A|^{-1})|E|=\big|\|u\|_1-\|g_z\|_1\big|`$.

*(d)* If $`|\det A|=1`$ this is (b). Let $`u\ne0`$ attain the infimum, $`p=1`$, $`|\det A|\neq1`$. In $`L^1`$, $`\|u-g\|_1=\|u\|_1-\|g\|_1`$ holds if and only if $`g(x)`$ lies between $`0`$ and $`u(x)`$ for a.e. $`x`$ (same sign and $`|g|\le|u|`$), since $`|u-g|+|g|-|u|\ge0`$ pointwise. Replacing $`u`$ by $`-u`$ if needed, $`u^+\ne0`$; choose $`t>0`$ with $`S=\{u>t\}`$ of positive measure, so $`|S|\le\|u\|_1/t<\infty`$. If $`|\det A|>1`$, then $`\|g_z\|_1<\|u\|_1`$ and Lemma <a href="#lem" data-reference-type="ref" data-reference="lem">2</a> gives, for a.e. $`z\in Z`$ and a.e. $`x`$, that $`u(Ax+z)`$ lies between $`0`$ and $`u(x)`$. Hence $`Ax+z\in S`$ implies $`x\in S`$: for a.e. $`(y,z)\in S\times Z`$, $`A^{-1}y-A^{-1}z\in S`$. By the hypothesis of (d), $`A`$ has an eigenvalue of modulus $`\le1`$, so $`B=A^{-1}`$ has one of modulus $`\ge1`$; Lemma <a href="#lem:grow" data-reference-type="ref" data-reference="lem:grow">4</a> with $`B`$ and $`-A^{-1}Z`$ gives $`|S|=\infty`$, a contradiction. If $`|\det A|<1`$, then $`u(x)`$ lies between $`0`$ and $`u(Ax+z)`$, so $`x\in S`$ implies $`Ax+z\in S`$, and by the hypothesis of (d) $`A`$ has an eigenvalue of modulus $`\ge1`$; Lemma <a href="#lem:grow" data-reference-type="ref" data-reference="lem:grow">4</a> with $`B=A`$ gives the same contradiction. ◻

</div>

<div class="remark">

*Remark 6*. In case (c), $`\lambda_{1,1}>0`$ and the minimizer is far from unique (any large ball works). In case (d) the infimum is still the value of \[1, Theorem 1.1\]; it is approached, for example, by dilates of $`\bigcup_{k\ge0}A^{-k}U`$ ($`U`$ a ball, $`|\det A|>1`$), but by (d) no function attains it.

</div>

## References

\[1\]  
L. I. Ignat, D. Pinasco, J. D. Rossi and A. San Antolin, *Decay estimates for nonlinear nonlocal diffusion problems in the whole space*, arXiv:1207.2565.
