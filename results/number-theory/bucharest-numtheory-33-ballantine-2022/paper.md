# Parity of $`3`$-regular partitions with an even or odd number of parts: proof of three conjectures of Ballantine, Merca and Radu

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Let $`b_{3,e}(n)`$ and $`b_{3,o}(n)`$ be the numbers of $`3`$-regular partitions of $`n`$ with an even, respectively odd, number of parts. Ballantine, Merca and Radu conjectured three families of Ramanujan-type congruences modulo $`2`$ for $`b_{3,e}(2n)`$ and $`b_{3,o}(2n)`$. We show that, for $`N=24n+1`$, $`b_{3,e}(2n)`$ is congruent modulo $`2`$ to the number of representations $`N=m^2+24k^2`$ with $`m\ge1`$, $`m\equiv\pm1\pmod{12}`$, $`k\ge0`$ and ($`k=0`$ or $`3\nmid k`$); for $`b_{3,o}(2n)`$ the condition is $`m\equiv\pm5\pmod{12}`$. The proof uses a $`2`$-dissection, a Lambert series of the Borweins, and one congruence between weight-one modular forms that is checked up to the Sturm bound. With a ray class group of $`\mathbb Q(\sqrt{-6})`$ the three conjectures follow. For the third conjecture, the statement is true when $`24^{-1}`$ is the negative representative $`-(p^2-1)/24`$, the sign convention the paper uses elsewhere. With the representative in $`[0,p^2)`$ it is false: $`b_{3,e}(200)=11362166019`$ is odd.

## The conjectures

Notation: $`f_k=(q^k;q^k)_\infty`$, $`\varphi(q)=\sum_{n\in\mathbb Z}q^{n^2}`$, $`T(q)=\sum_{k\ge1}q^{k^2}`$, so $`\varphi=1+2T`$. Let $`P_e=\sum_{j\ \mathrm{even}}q^{j(3j+1)/2}`$ and $`P_o=\sum_{j\ \mathrm{odd}}q^{j(3j+1)/2}`$ ($`j\in\mathbb Z`$); by Euler, $`f_1\equiv P_e+P_o\pmod 2`$. In \[1\] the following are Conjectures 2, 3 and 4.

<div id="c2" class="conjecture">

**Conjecture 1**. If $`p\equiv13,17,19,23\pmod{24}`$ is prime, $`1\le\alpha\le p-1`$ and $`24^{-1}`$ is taken modulo $`p^2`$, then $`b_{3,e}(2(p^2n+p\alpha-24^{-1}))\equiv b_{3,o}(2(p^2n+p\alpha-24^{-1}))\equiv0\pmod2`$.

</div>

<div id="c3" class="conjecture">

**Conjecture 2**. The same holds for $`p\in\mathcal P`$, $`p\equiv1,7\pmod{24}`$, with $`p^2n+p\alpha-24_p^{-1}`$, $`0\le\alpha<p`$, $`\alpha\ne\lfloor p/24\rfloor`$; here $`\mathcal P`$ is the set of primes $`p`$ such that $`x^2+216y^2=jp`$ has a primitive solution for some $`j\in\{1,4,8\}`$, and $`24_p^{-1}`$ is the inverse of $`24`$ modulo $`p`$ with $`1\le-24_p^{-1}\le p-1`$.

</div>

<div id="c4" class="conjecture">

**Conjecture 3**. The same holds for $`p\in\{7,31\}`$ with $`p^3n+p^2\alpha-24^{-1}`$, $`0\le\alpha<p`$, $`\alpha\not\equiv-24^{-1}\pmod p`$, $`24^{-1}`$ taken modulo $`p^2`$.

</div>

Throughout, put $`N=24n+1`$.

## Step 1: a congruence for the generating functions

<div id="l1" class="lemma">

**Lemma 4**. *$`\sum_n b_{3,e}(2n)q^n\equiv\dfrac{f_4}{f_3}\,W(q)\pmod 2`$, where $`W=1+T(q)+T(q^3)=\tfrac12(\varphi(q)+\varphi(q^3))`$.*

</div>

<div class="proof">

*Proof.* With $`d(n)=b_{3,e}(n)-b_{3,o}(n)`$ we have $`\sum b_3(n)q^n=f_3/f_1`$ and $`\sum d(n)q^n=\prod_{3\nmid k}(1+q^k)^{-1}=f_1f_6/(f_2f_3)`$, and $`b_{3,e}=(b_3+d)/2`$. By the $`2`$-dissections \[3, (30.10.3) and the companion formula for $`f_1/f_3`$\], quoted for example as (2.2) in \[4\],
``` math
\frac{f_3}{f_1}=\frac{f_4f_6f_{16}f_{24}^2}{f_2^2f_8f_{12}f_{48}}+q\frac{f_6f_8^2f_{48}}{f_2^2f_{16}f_{24}},\qquad
\frac{f_1}{f_3}=\frac{f_2f_{16}f_{24}^2}{f_6^2f_8f_{48}}-q\frac{f_2f_8^2f_{12}f_{48}}{f_4f_6^2f_{16}f_{24}}
```
(both also checked to $`q^{3000}`$ in `code/red.py`). Extracting even parts and replacing $`q^2`$ by $`q`$,
``` math
2\sum_n b_{3,e}(2n)q^n=\frac{f_2f_3f_8f_{12}^2}{f_1^2f_4f_6f_{24}}+\frac{f_8f_{12}^2}{f_3f_4f_{24}}
=\frac{f_8f_{12}^2}{f_3f_4f_{24}}\cdot\frac{\varphi(-q)+\varphi(-q^3)}{\varphi(-q)},
```
since $`f_1^2/f_2=\varphi(-q)`$. Now $`\tfrac12(\varphi(-q)+\varphi(-q^3))\equiv W`$, $`\varphi(-q)\equiv1`$ and $`f_8f_{12}^2/(f_3f_4f_{24})\equiv f_4/f_3`$ modulo $`2`$ (use $`f_k^2\equiv f_{2k}`$). ◻

</div>

<div id="l2" class="lemma">

**Lemma 5**. *$`f_1\,W\equiv P_e\pmod 2`$.*

</div>

<div class="proof">

*Proof.* Since $`2W=\varphi(q)+\varphi(q^3)`$ and $`2f_1\equiv2(P_e+P_o)\pmod4`$, the claim is equivalent to $`M:=(\varphi(q)+\varphi(q^3))f_1-2P_e\varphi(q)\equiv0\pmod4`$ (note $`2P_e\varphi\equiv2P_e\pmod 4`$). Put $`L(\tau)=q\,M(q^{24})`$ with $`q=e^{2\pi i\tau}`$. Then $`L=(\theta(24\tau)+\theta(72\tau))\,\eta(24\tau)-\tfrac12(\theta_{\chi_0}(\tau)+\eta(24\tau))\,\theta(24\tau)`$, where $`\theta(\tau)=\varphi(q)`$, $`\eta(24\tau)=\sum\chi_{12}(n)q^{n^2}`$, and $`\theta_{\chi_0}=\sum_{(n,6)=1}q^{n^2}=\theta(\tau)-\theta(4\tau)-\theta(9\tau)+\theta(36\tau)`$; indeed $`qP_e(q^{24})=\sum_{n>0,\,n\equiv\pm1(12)}q^{n^2}=\tfrac14(\theta_{\chi_0}+\eta(24\tau))`$. Each factor lies in $`M_{1/2}(\Gamma_0(576),\psi)`$ for a Dirichlet character $`\psi`$ (theta multiplier; $`\theta(t\tau)`$ has level $`4t`$, and $`\eta(24\tau)`$ is the twist of $`\theta`$ by the even primitive character $`\chi_{12}`$, level $`4\cdot12^2`$ \[5\]). So $`L\in M_1(\Gamma_1(576))`$, and $`L`$ has integer coefficients. The Sturm bound for weight $`1`$ on $`\Gamma_1(576)`$ is $`[\mathrm{SL}_2(\mathbb Z):\Gamma_1(576)]/12=221184/12=18432`$ \[6\]. The coefficients of $`L`$ up to $`q^{18432}`$ are those of $`M`$ up to $`q^{767}`$; `code/red.py` finds $`M\equiv0\pmod4`$ up to $`q^{3000}`$. By Sturm, $`L\equiv0\pmod2`$; then $`L/2\in M_1(\Gamma_1(576))`$ has integer coefficients, vanishing modulo $`2`$ up to the bound, so $`L\equiv0\pmod 4`$. ◻

</div>

<div id="l3" class="lemma">

**Lemma 6** (Borwein). *$`f_1^3/f_3\equiv1+T(q)+T(q^9)\pmod2`$.*

</div>

<div class="proof">

*Proof.* $`b(q)=f_1^3/f_3=\tfrac12(3a(q^3)-a(q))`$ with $`a(q)=1+6\sum_{n\ge1}\left(\tfrac n3\right)\frac{q^n}{1-q^n}`$ \[2\]. So for $`n\ge1`$, $`[q^n]b\equiv D(n)+[3\mid n]D(n/3)\pmod2`$ with $`D(n)=\sum_{d\mid n}(\tfrac d3)`$. $`D(n)`$ is odd exactly when $`n=3^a s^2`$. For $`3\mid n`$ the two terms agree, so $`[q^n]b`$ is odd exactly when $`n`$ is a square prime to $`3`$. ◻

</div>

<div id="t1" class="theorem">

**Theorem 7**. *For $`N=24n+1`$, modulo $`2`$,
``` math
b_{3,e}(2n)\equiv\#\{(m,k):m\ge1,\ m\equiv\pm1\ (12),\ k\ge0,\ k=0\text{ or }3\nmid k,\ m^2+24k^2=N\},
```
and $`b_{3,o}(2n)`$ satisfies the same with $`m\equiv\pm5\pmod{12}`$.*

</div>

<div class="proof">

*Proof.* By Lemmas <a href="#l1" data-reference-type="ref" data-reference="l1">4</a>, <a href="#l2" data-reference-type="ref" data-reference="l2">5</a> and $`f_4\equiv f_1^4`$: $`\sum b_{3,e}(2n)q^n\equiv(f_1^3/f_3)f_1W\equiv(f_1^3/f_3)P_e`$. Also $`\sum b_3(2n)q^n\equiv f_4/f_3\equiv(f_1^3/f_3)(P_e+P_o)`$ by the first dissection, so $`\sum b_{3,o}(2n)q^n\equiv(f_1^3/f_3)P_o`$. Insert Lemma <a href="#l3" data-reference-type="ref" data-reference="l3">6</a>, multiply exponents by $`24`$ and add $`1`$: $`q^{j(3j+1)/2}\mapsto q^{(6j+1)^2}`$, and $`j`$ even (odd) iff $`|6j+1|\equiv\pm1`$ ($`\pm5`$) mod $`12`$. ◻

</div>

The formula is checked against direct computation for $`n\le10^4`$ (`code/count.py`).

## Step 2: ideals of $`\mathbb Q(\sqrt{-6})`$

Let $`K=\mathbb Q(\sqrt{-6})`$, $`\mathcal O=\mathbb Z[\sqrt{-6}]`$, $`h_K=2`$, and $`\mathfrak m=12\mathbb Z+6\sqrt{-6}\mathbb Z`$, an ideal of norm $`72`$. For $`x+y\sqrt{-6}`$, the condition $`\alpha\equiv\beta\pmod{\mathfrak m}`$ means $`x\equiv x'\ (12)`$, $`y\equiv y'\ (6)`$. The ray class group $`\mathrm{Cl}_{\mathfrak m}`$ has order $`2\cdot|(\mathcal O/\mathfrak m)^\times/\{\pm1\}|=24`$, with a unique subgroup $`S_3`$ of order $`3`$.

<div id="l4" class="lemma">

**Lemma 8**. *Let $`z_e(N)=[N=m^2,\ m\equiv\pm1\ (12)]`$ and $`R_e(N)`$ be the number of ideals of norm $`N`$ in the ray class $`g`$ of $`(1+2\sqrt{-6})`$. Then $`b_{3,e}(2n)\equiv R_e(N)+z_e(N)\pmod2`$. The same holds for $`b_{3,o}`$, with $`z_o`$ ($`m\equiv\pm5`$) and the class $`g_o`$ of $`(5+2\sqrt{-6})`$.*

</div>

<div class="proof">

*Proof.* Choose the sign of $`m`$ with $`m\equiv1\ (12)`$ and put $`y=2k`$. The pairs with $`k>0`$, $`3\nmid k`$ correspond, via $`y\mapsto-y`$ for $`y\equiv4\ (6)`$, to $`\{(m,y):m^2+6y^2=N,\ m\equiv1\ (12),\ y\equiv2\ (6)\}`$, that is, to elements $`\alpha\equiv1+2\sqrt{-6}\pmod{\mathfrak m}`$ of norm $`N`$. Since $`\pm\alpha`$ generate the same ideal and $`c\not\equiv-c`$, these correspond bijectively to ideals in the ray class $`g`$. The term $`k=0`$ is $`z_e`$. ◻

</div>

Computation in $`(\mathcal O/\mathfrak m)^\times/\{\pm1\}`$ (`code/raycls.py`) gives: $`g`$ has order $`3`$; $`g_o=[(5)]\,s`$ with $`s\in S_3`$; $`[(5)]`$ has order $`2`$. For a rational $`d`$ prime to $`6`$, $`[(d)]`$ is trivial iff $`d\equiv\pm1\ (12)`$; in particular $`[(d)]^2=1`$. Complex conjugation $`\sigma`$ acts on $`\mathrm{Cl}_{\mathfrak m}`$ ($`\bar{\mathfrak m}=\mathfrak m`$). Since $`h\,\sigma(h)`$ is the class of a rational ideal, $`\sigma`$ inverts $`S_3`$.

<div class="theorem">

**Theorem 9**. *Conjecture <a href="#c2" data-reference-type="ref" data-reference="c2">1</a> is true.*

</div>

<div class="proof">

*Proof.* For any choice of $`24^{-1}`$ modulo $`p^2`$, $`N\equiv24p\alpha\pmod{p^2}`$, so $`p\,\|\,N`$. A prime $`p`$ with $`(\tfrac{-6}{p})=-1`$, that is $`p\equiv13,17,19,23\ (24)`$, is inert in $`K`$, so no ideal has norm $`N`$. Also $`N`$ is not a square. Hence $`R=z=0`$. ◻

</div>

<div class="theorem">

**Theorem 10**. *Conjecture <a href="#c3" data-reference-type="ref" data-reference="c3">2</a> is true.*

</div>

<div class="proof">

*Proof.* For $`p\equiv1\ (24)`$, $`24_p^{-1}=-(p-1)/24`$ and $`N=p(24pn+24\alpha+1)`$. For $`p\equiv7\ (24)`$, $`24_p^{-1}=-(7p-1)/24`$ and $`N=p(24pn+24\alpha+7)`$. In both cases $`p^2\mid N`$ exactly when $`\alpha=\lfloor p/24\rfloor`$, so the conjecture concerns $`p\,\|\,N`$. By the paper’s Remark 1.5, $`p\in\mathcal P`$ with $`p\equiv1`$ (resp. $`7`$) mod $`24`$ has $`j=1`$ (resp. $`j=4`$). If $`p=x^2+216y^2`$, put $`\pi=x+6y\sqrt{-6}`$. If $`4p=x^2+216y^2`$, then $`x=2x'`$ and we put $`\pi=x'+3y\sqrt{-6}`$. Either way $`N(\pi)=p`$ and $`\pi-\bar\pi\in\mathfrak m`$, so $`\mathfrak p=(\pi)`$ and $`\bar{\mathfrak p}`$ lie in the same ray class. Every ideal of norm $`N`$ is $`\mathfrak p\mathfrak b`$ or $`\bar{\mathfrak p}\mathfrak b`$ with $`N(\mathfrak b)=N/p`$, and $`\mathfrak p\mathfrak b\mapsto\bar{\mathfrak p}\mathfrak b`$ is a fixed-point-free involution that preserves ray classes. So $`R_e(N)`$ and $`R_o(N)`$ are even. Since $`p\,\|\,N`$, $`N`$ is not a square, so $`z=0`$. ◻

</div>

<div class="theorem">

**Theorem 11**. *Let $`p`$ be a prime that splits in $`K`$, $`p=\mathfrak p\bar{\mathfrak p}`$, with $`r=[\bar{\mathfrak p}][\mathfrak p]^{-1}`$ of order $`3`$. If $`p^2\,\|\,N`$ then $`b_{3,e}(2n)\equiv b_{3,o}(2n)\equiv0\pmod2`$. The primes $`7`$ and $`31`$ satisfy the hypothesis.*

</div>

<div class="proof">

*Proof.* Write $`N=p^2N'`$ and $`x=[\mathfrak p]`$, so $`\bar x=xr`$ and $`x\bar x=[(p)]`$, whence $`x^{-2}\in[(p)]S_3`$. Let $`G`$ be $`g`$ or $`g_o`$. The ideals of norm $`N`$ are $`\mathfrak p^2\mathfrak b`$, $`\mathfrak p\bar{\mathfrak p}\mathfrak b`$ and $`\bar{\mathfrak p}^2\mathfrak b`$ with $`N(\mathfrak b)=N'`$. Since $`\{1,r^{-1},r^{-2}\}=S_3`$, $`R_G(N)=\#\{\mathfrak b:N(\mathfrak b)=N',\ [\mathfrak b]\in C\}`$ with $`C=Gx^{-2}S_3=G[(p)]S_3`$. In both cases $`\sigma(G)\in GS_3`$, so $`\sigma(C)=C`$ and $`\mathfrak b\mapsto\bar{\mathfrak b}`$ acts on this set. Its fixed points are ideals $`\mathfrak b=(d)`$ with $`d`$ a positive integer and $`N'=d^2`$. Hence $`R_G(N)\equiv[N'=d^2]\,[\,[(d)]\in C\,]\pmod 2`$. For $`G=g\in S_3`$ the condition $`[(d)]\in[(p)]S_3`$ means $`[(pd)]\in S_3`$. Since $`[(pd)]`$ has order at most $`2`$, this says $`[(pd)]=1`$, that is $`pd\equiv\pm1\ (12)`$, which is $`z_e(N)`$. For $`G=g_o\in[(5)]S_3`$ the condition becomes $`pd\equiv\pm5\ (12)`$, which is $`z_o(N)`$. So $`R+z\equiv0`$. For $`p=7`$, $`\mathfrak p^2=(5+2\sqrt{-6})`$; for $`p=31`$, $`\mathfrak p^2=(19+10\sqrt{-6})`$. In both cases $`r`$ has order $`3`$ (`code/raycls.py`). ◻

</div>

<div class="corollary">

**Corollary 12** (Conjecture <a href="#c4" data-reference-type="ref" data-reference="c4">3</a>). *Take $`24^{-1}=-(p^2-1)/24`$, the negative representative modulo $`p^2`$, as in the paper’s convention for $`24_p^{-1}`$. Then $`N=p^2(24\alpha+1)+24p^3n`$, and the excluded class $`\alpha\equiv-24^{-1}\pmod p`$ is exactly $`p\mid 24\alpha+1`$. So the conjecture is the case $`p^2\,\|\,N`$ of the theorem and holds for $`p=7,31`$. With the representative $`24^{-1}\in[0,p^2)`$ the statement is false: for $`p=7`$, $`24^{-1}=47`$, $`n=0`$, $`\alpha=3\not\equiv2`$ gives $`b_{3,e}(200)=11362166019`$, which is odd (`code/direct.py`); here $`N=7^4`$.*

</div>

## Checks

`code/verify.log` records the following checks.

- The dissections, to $`q^{3000}`$.

- The congruence of Lemma <a href="#l2" data-reference-type="ref" data-reference="l2">5</a> for $`n\le3000`$; the Sturm bound needs $`n\le767`$.

- Lemma <a href="#l3" data-reference-type="ref" data-reference="l3">6</a>, to $`q^{2000}`$.

- Theorem <a href="#t1" data-reference-type="ref" data-reference="t1">7</a>, for $`n\le10^4`$.

- The ray class orders.

- All three conjectures literally for $`N\le4\cdot10^6`$: no violation of Conjectures <a href="#c2" data-reference-type="ref" data-reference="c2">1</a> and <a href="#c3" data-reference-type="ref" data-reference="c3">2</a>; 270 and 4 violations of Conjecture <a href="#c4" data-reference-type="ref" data-reference="c4">3</a> with the representative in $`[0,p^2)`$; none with the negative representative.

## References

\[1\]  
C. Ballantine, M. Merca, C.-S. Radu, Parity of 3-regular partition numbers and Diophantine equations, arXiv:2212.09810.

\[2\]  
J. M. Borwein, P. B. Borwein, F. G. Garvan, Some cubic modular identities of Ramanujan, Trans. Amer. Math. Soc. 343 (1994) 35–47.

\[3\]  
M. D. Hirschhorn, The Power of $`q`$, Springer, 2017, Chapter 30.

\[4\]  
Elementary proofs of arithmetic properties for Schur-type overpartitions modulo small powers of 2, arXiv:2308.06425, eq. (2.2).

\[5\]  
J.-P. Serre, H. M. Stark, Modular forms of weight 1/2, LNM 627 (1977) 27–67.

\[6\]  
J. Sturm, On the congruence of modular forms, LNM 1240 (1987) 275–280.
