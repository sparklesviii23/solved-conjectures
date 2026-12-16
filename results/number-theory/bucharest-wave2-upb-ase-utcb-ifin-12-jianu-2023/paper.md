# The real roots of Jianu’s family of polynomials are dense in $`[-\varphi,0]\cup[1,1+\varphi]`$

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Jianu studied a family of polynomials that contains the reliability polynomials of series-parallel networks. The real roots of the family lie in $`(-\varphi,0]\cup[1,1+\varphi)`$, where $`\varphi`$ is the golden ratio, and $`-\varphi`$ and $`1+\varphi`$ are limit points. Jianu asked whether the real roots are dense in $`[-\varphi,0]\cup[1,1+\varphi]`$. We show that the answer is yes. The proof is constructive and uses only two closure properties of the root set.

## Definitions

Following \[1, Section 2\], let $`g(x)=1-x`$ and $`\phi_n(x)=x^n`$ for $`n\ge2`$, and write composition as a product. The family is $`\mathcal F=\mathcal F_0\cup\mathcal F_1`$ with
``` math
\mathcal F_0=\{g\phi_{n_1}\cdots g\phi_{n_k}\},\qquad \mathcal F_1=\{g\phi_{n_1}\cdots g\phi_{n_k}g\},\qquad k\ge1,\ n_j\ge2.
```
Let $`L_k`$ be the set of complex roots of the members $`g\phi_{n_1}\cdots g\phi_{n_k}`$ and $`R_k`$ that of the members $`g\phi_{n_1}\cdots g\phi_{n_k}g`$. Let $`\mathcal L=\mathbb R\cap\bigcup_kL_k`$ and $`\mathcal R=\mathbb R\cap\bigcup_kR_k`$. The set of real roots of the family is $`\mathcal L\cup\mathcal R`$.

<div id="lem:AB" class="lemma">

**Lemma 1** (compare \[1, Proposition 1\]). *(A) $`z\in L_k`$ if and only if $`1-z\in R_k`$. (B) If $`w\in R_k`$, $`n\ge2`$ and $`z^n=w`$, then $`z\in L_{k+1}`$.*

</div>

<div class="proof">

*Proof.* (A) If $`P=g\phi_{n_1}\cdots g\phi_{n_k}`$, then $`(Pg)(1-z)=P(z)`$. (B) $`g\phi_{n_1}\cdots g\phi_{n_k}g\phi_n(z)=(g\phi_{n_1}\cdots g\phi_{n_k}g)(w)=0`$. ◻

</div>

## Result

<div class="theorem">

**Theorem 2**. *The closure of the set of real roots of $`\mathcal F`$ is $`[-\varphi,0]\cup[1,1+\varphi]`$.*

</div>

<div class="proof">

*Proof.* By \[1\], the real roots lie in $`(-\varphi,0]\cup[1,1+\varphi)`$, so it is sufficient to show that the closure contains this union.

*Step 0.* $`1\in L_1`$, so $`0\in R_1`$ by (A). By (B) with $`z=0`$, $`0\in L_2`$, so $`1\in R_2`$. By (B) with $`z=-1`$, $`n=2`$, $`-1\in L_3`$, so $`2\in R_3`$.

*Step 1: $`\overline{\mathcal R}\supseteq[1,2]`$.* For $`n\ge2`$, $`2^{1/n}\in L_4`$ by (B), so $`-s_n\in R_4`$ with $`s_n=2^{1/n}-1`$. For odd $`m\ge3`$, the real $`m`$-th root $`-s_n^{1/m}`$ of $`-s_n`$ is in $`L_5`$ by (B), so $`1+s_n^{1/m}\in R_5`$ by (A). For $`0\le u\le\ln2`$ we have $`u\le e^u-1\le ue^u\le2u`$, so $`\frac{\ln2}{n}\le s_n\le\frac{2\ln2}{n}`$. Thus $`s_n`$ decreases to $`0`$ and $`s_n/s_{n+1}\le 2(n+1)/n\le3`$. Let $`c\in(0,1)`$ and $`\varepsilon>0`$. Choose an odd $`m`$ with $`c^m<s_2`$ and $`3^{1/m}<1+\varepsilon`$, and put $`x=c^m`$. Let $`n`$ be the largest index with $`s_n\ge x`$. Then $`x\le s_n\le3s_{n+1}<3x`$, so $`c\le s_n^{1/m}<3^{1/m}c<c+\varepsilon`$. So $`\{s_n^{1/m}\}`$ is dense in $`[0,1]`$, and $`\overline{\mathcal R}\supseteq[1,2]`$.

*Step 2: $`\overline{\mathcal R}\supseteq[1,1+\varphi]`$.* If $`y\in\mathcal R`$ and $`y\ge1`$, then $`-\sqrt y\in\mathcal L`$ by (B) and $`1+\sqrt y\in\mathcal R`$ by (A). Suppose that $`\overline{\mathcal R}\supseteq[1,a]`$ with $`a>1`$. Then $`\mathcal R\cap[1,a]`$ is dense in $`[1,a]`$, and its image under the continuous map $`y\mapsto1+\sqrt y`$ is dense in $`[2,1+\sqrt a]`$. So $`\overline{\mathcal R}\supseteq[1,\max(2,1+\sqrt a)]`$. Let $`a_0=2`$ and $`a_{j+1}=1+\sqrt{a_j}`$. For $`0<a<\varphi^2`$ we have $`a<1+\sqrt a<\varphi^2`$, so $`a_j`$ increases to the fixed point $`\varphi^2=1+\varphi`$. Hence $`\overline{\mathcal R}\supseteq[1,1+\varphi]`$.

*Step 3.* By (A), $`\mathcal L=1-\mathcal R`$, so $`\overline{\mathcal L}\supseteq[-\varphi,0]`$. ◻

</div>

<div class="remark">

*Remark 3*. The witnesses are explicit. For example, $`1+s_n^{1/m}`$ is a root of $`g\phi_2g\phi_ng\phi_mg`$, and each iteration of Step 2 adds $`g\phi_2`$ to the word. The script `code/check.py` evaluates these compositions at the constructed points on a grid of targets in $`[1,1+\varphi)`$. Only compositions with an even number of factors $`g`$ are reliability polynomials of series-parallel networks. The question and the answer here concern the whole family $`\mathcal F`$, as in \[1\].

</div>

## References

\[1\]  
M. Jianu, *On the roots of a family of polynomials*, Fractal Fract. 7 (2023), 339, Section 6.
