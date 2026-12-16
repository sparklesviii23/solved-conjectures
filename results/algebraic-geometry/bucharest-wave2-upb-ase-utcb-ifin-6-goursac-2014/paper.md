# The strong Jacobian conjecture of de Goursac, Sportiello and Tanasa is equivalent to the Jacobian conjecture

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

De Goursac, Sportiello and Tanasa introduced sets $`J_{n,d;n'}`$ and $`J^{\mathrm{lin}}_{n,d;n'}`$ of polynomial maps with a partial invertibility condition and conjectured that they are equal for all $`n\ge n'\ge0`$ and $`d\ge1`$. We show that, for fixed $`(n,d,n')`$, the equality follows from the Jacobian conjecture in dimension $`n'`$, so that the conjecture for all parameters is equivalent to the Jacobian conjecture. In particular it holds for $`n'\le1`$. We also note that the trivial inclusion is $`J\subseteq J^{\mathrm{lin}}`$.

## Definitions

We follow \[1, Definition 1.5\]. Write $`z=(z_1,z_2)\in\mathbb C^{n'}\times\mathbb C^{n-n'}`$ and $`F=(F_1,F_2)`$ for a polynomial map $`F:\mathbb C^n\to\mathbb C^n`$ of degree at most $`d`$. Let $`R(z_2;z_1)=F_2(z_1,z_2)`$.

- $`J_{n,d;n'}`$: $`R(\cdot;z_1)`$ has a polynomial inverse for every $`z_1`$, and $`F^{-1}`$ restricted to $`\mathbb C^{n'}\times\{0\}`$ is a polynomial map.

- $`J^{\mathrm{lin}}_{n,d;n'}`$: $`R(\cdot;z_1)`$ has a polynomial inverse for every $`z_1`$, and $`\det JF(z_1,R^{-1}(0;z_1))`$ is a nonzero constant.

<div class="conjecture">

**Conjecture 1** (\[1, Conjecture 1.7\]). $`J^{\mathrm{lin}}_{n,d;n'}=J_{n,d;n'}`$ for all $`n\ge n'\ge0`$ and $`d\ge1`$.

</div>

For $`n'=n`$ this is the Jacobian conjecture (JC) in dimension $`n`$ and degree $`d`$.

## Reduction

We use the theorem of Białynicki-Birula and Rosenlicht: a bijective polynomial self-map of $`\mathbb C^m`$ has a polynomial inverse \[2, Theorem 2.1\].

<div id="prop" class="proposition">

**Proposition 2**. *Let $`F`$ be such that $`R(\cdot;z_1)`$ is invertible for every $`z_1`$. Put $`H(z_1,z_2)=(z_1,F_2(z_1,z_2))`$. Then:*

1.  *$`H`$ is a polynomial automorphism, $`\psi(z_1):=R^{-1}(0;z_1)`$ is polynomial, and $`\det JH=\det(\partial F_2/\partial z_2)`$ is a nonzero constant $`D_0`$.*

2.  *With $`G(z_1)=F_1(z_1,\psi(z_1))`$: $`F\in J_{n,d;n'}`$ if and only if $`G`$ is bijective.*

3.  *$`\det JF(z_1,\psi(z_1))=D_0\det JG(z_1)`$; so $`F\in J^{\mathrm{lin}}_{n,d;n'}`$ if and only if $`\det JG`$ is a nonzero constant.*

</div>

<div class="proof">

*Proof.* (a) $`H`$ is bijective, hence a polynomial automorphism, with inverse $`(z_1,y_2)\mapsto(z_1,R^{-1}(y_2;z_1))`$, which is therefore polynomial in $`(z_1,y_2)`$. The chain rule on $`H^{-1}\circ H=\mathrm{id}`$ shows that $`\det JH`$ is a unit of the polynomial ring. (b) $`F(z)=(y_1,0)`$ if and only if $`z_2=\psi(z_1)`$ and $`G(z_1)=y_1`$. So $`F^{-1}`$ on $`\mathbb C^{n'}\times\{0\}`$ is a map if and only if $`G`$ is bijective, and then it is $`y_1\mapsto(G^{-1}(y_1),\psi(G^{-1}(y_1)))`$, which is polynomial by the theorem above. (c) Write $`JF=\begin{pmatrix}A&B\\C&D\end{pmatrix}`$ in blocks. Differentiating $`F_2(z_1,\psi(z_1))=0`$ gives $`J\psi=-D^{-1}C`$, so $`JG=A+BJ\psi=A-BD^{-1}C`$, the Schur complement. Hence $`\det JF=\det D\cdot\det(A-BD^{-1}C)=D_0\det JG`$ on $`z_2=\psi(z_1)`$. ◻

</div>

<div class="theorem">

**Theorem 3**. *(i) $`J_{n,d;n'}\subseteq J^{\mathrm{lin}}_{n,d;n'}`$ always. (ii) If JC holds in dimension $`n'`$ (for all degrees), then $`J^{\mathrm{lin}}_{n,d;n'}=J_{n,d;n'}`$ for all $`n\ge n'`$ and $`d`$. (iii) Conjecture 1.7 of \[1\] is equivalent to JC. (iv) Conjecture 1.7 holds for $`n'\le1`$.*

</div>

<div class="proof">

*Proof.* (i) A bijective polynomial map with polynomial inverse has constant nonzero Jacobian determinant; apply this to $`G`$ and use (c). (ii) By (b) and (c), the two conditions differ only in “$`G`$ bijective” versus “$`\det JG`$ constant nonzero” for the polynomial map $`G`$ of $`\mathbb C^{n'}`$; JC in dimension $`n'`$ makes them equivalent. (iii) The case $`n'=n`$ of the conjecture is JC; conversely (ii). (iv) For $`n'=0`$ there is nothing to prove; for $`n'=1`$, a polynomial in one variable with constant nonzero derivative is affine. ◻

</div>

<div class="remark">

*Remark 4*. The source writes $`J^{\mathrm{lin}}\subseteq J`$ after Definition 1.5; the inclusion that holds trivially is (i). For $`2\le n'<n`$ the degree of $`G`$ is not bounded in terms of $`d`$, so known bounded-degree cases of JC do not transfer. The script `code/check_identity.py` checks the identity (c) in exact arithmetic on random examples.

</div>

## References

\[1\]  
A. de Goursac, A. Sportiello and A. Tanasa, *The Jacobian conjecture, a reduction of the degree to the quadratic case*, arXiv:1411.6558.

\[2\]  
H. Bass, E. H. Connell and D. Wright, *The Jacobian conjecture: reduction of degree and formal expansion of the inverse*, Bull. Amer. Math. Soc. 7 (1982), 287–330.
