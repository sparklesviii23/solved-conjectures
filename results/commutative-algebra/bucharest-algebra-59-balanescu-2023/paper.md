# The Hilbert depth of an intersection of monomial primes in disjoint sets of variables: a proof of a conjecture of Bălănescu and Cimpoeaş

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Let $`I=(x_1,\dots,x_{n_1})\cap(x_{n_1+1},\dots,x_{n_1+n_2})\cap\dots`$ be the intersection of $`r`$ monomial prime ideals in disjoint sets of variables, $`N=n_1+\dots+n_r`$. Bălănescu and Cimpoeaş proved $`\operatorname{hdepth}(I)\le\lfloor(N+r)/2\rfloor`$ and conjectured equality; they proved it when at most one $`n_i`$ is even. We prove the conjecture for all $`r`$ and all $`n_i`$. The proof writes the relevant alternating sums as coefficients of a product of power series and shows that each factor, after a suitable grouping of the even $`n_i`$ in pairs, has nonnegative coefficients.

## Statement

Let $`S=K[x_1,\dots,x_N]`$ and $`I`$ as above. For a squarefree monomial ideal $`I`$, let $`\alpha_j`$ be the number of squarefree monomials of degree $`j`$ in $`I`$ and $`\beta^d_k=\sum_{j=0}^k(-1)^{k-j}\binom{d-j}{k-j}\alpha_j`$. Then $`\operatorname{hdepth}(I)=\max\{d:\beta^d_k\ge0\ \text{for all}\ 0\le k\le d\}`$ \[1, Theorem 1.1\].

<div class="theorem">

**Theorem 1** (\[1, Theorem 3.3\]). *$`\operatorname{hdepth}(I)\le\frac{N+r}{2}`$.*

</div>

<div class="conjecture">

**Conjecture 2** (\[1, Conjecture 3.4\]). $`\operatorname{hdepth}(I)=\lfloor\frac{N+r}{2}\rfloor`$.

</div>

## Proof

<div class="theorem">

**Theorem 3**. *The conjecture is true for all $`r\ge1`$ and $`n_1,\dots,n_r\ge1`$.*

</div>

<div class="proof">

*Proof.* Let $`d=\lfloor(N+r)/2\rfloor`$. By the upper bound it suffices to show $`\beta^d_k\ge0`$ for $`0\le k\le d`$.

*Step 1 (generating function).* Let $`A(t)=\sum_j\alpha_jt^j`$. A squarefree monomial is in $`I`$ if and only if it contains a variable of each block, so $`A(t)=\prod_i((1+t)^{n_i}-1)`$. For $`j\le k\le d`$, $`[u^k]\,u^j(1-u)^{d-j}=(-1)^{k-j}\binom{d-j}{k-j}`$, and terms with $`j>k`$ do not contribute to $`u^k`$. Hence $`\beta^d_k=[u^k]\,(1-u)^dA\!\left(\tfrac u{1-u}\right)`$. Since $`(1+\tfrac u{1-u})^n-1=(1-(1-u)^n)(1-u)^{-n}`$,
``` math
\beta^d_k=[u^{k-r}]\,(1-u)^{-E}\prod_iP_{n_i}(u),\qquad P_n(u)=\frac{1-(1-u)^n}{u},\qquad E=N-d=\Big\lceil\frac{N-r}2\Big\rceil .
```
So it suffices to show that $`(1-u)^{-E}\prod_iP_{n_i}`$ has nonnegative coefficients.

*Step 2 (grouping).* Let $`s`$ be the number of even $`n_i`$. Put $`e_i=(n_i-1)/2`$ for odd $`n_i`$ and $`e_i=(n_i-2)/2`$ for even $`n_i`$. Then $`\sum e_i=(N-r-s)/2`$ and $`E=\sum e_i+\lceil s/2\rceil`$. Let $`G_{n,e}=(1-u)^{-e}P_n=\big((1-u)^{-e}-(1-u)^{n-e}\big)/u`$, with coefficients
``` math
\begin{equation}
\label{eq:g}
[u^j]G_{n,e}=\binom{e+j}{j+1}+(-1)^j\binom{n-e}{j+1}.
\end{equation}
```
Group the even $`n_i`$ into $`\lfloor s/2\rfloor`$ pairs and, if $`s`$ is odd, one single one. Then
``` math
(1-u)^{-E}\prod_iP_{n_i}=\prod_{n_i\text{ odd}}G_{n_i,e_i}\cdot\prod_{\text{pairs }(2a,2b)}\big[(1-u)^{-1}G_{2a,a-1}\,G_{2b,b-1}\big]\cdot\big[(1-u)^{-1}G_{2c,c-1}\big]_{s\text{ odd}} .
```
A product of power series with nonnegative coefficients has nonnegative coefficients, so it suffices to treat each factor.

*Step 3 (odd $`n=2m+1`$, $`e=m`$).* By <a href="#eq:g" data-reference-type="eqref" data-reference="eq:g">[eq:g]</a>, the coefficient is nonnegative for even $`j`$, and for odd $`j`$ it is $`\binom{m+j}{j+1}-\binom{m+1}{j+1}\ge0`$.

*Step 4 ($`F_a=(1-u)^{-1}G_{2a,a-1}=((1-u)^{-a}-(1-u)^a)/u`$).* Its coefficients are $`f_j=\binom{a+j}{j+1}+(-1)^j\binom a{j+1}\ge0`$. Moreover $`2f_j\ge f_{j-1}`$ for $`j\ge1`$: with $`f_j\ge\binom{a+j}{j+1}-\binom a{j+1}`$, $`f_{j-1}\le\binom{a+j-1}j+\binom aj`$ and Pascal’s rule, $`2f_j-f_{j-1}\ge\big[\binom{a+j-1}{j}-\binom aj\big]+2\big[\binom{a+j-1}{j+1}-\binom a{j+1}\big]\ge0`$. This also settles the single even factor.

*Step 5 ($`G_b=G_{2b,b-1}`$).* By <a href="#eq:g" data-reference-type="eqref" data-reference="eq:g">[eq:g]</a>: $`g_0=2b`$, $`g_1=-b`$, and $`g_j\ge0`$ for $`j\ge2`$ (for odd $`j\ge3`$, $`\binom{b-1+j}{j+1}\ge\binom{b+1}{j+1}`$).

*Step 6 (pairs).* $`[u^j]F_aG_b=\sum_if_{j-i}g_i\ge2bf_j-bf_{j-1}=b(2f_j-f_{j-1})\ge0`$ for $`j\ge1`$, and the constant term is $`4ab>0`$. ◻

</div>

## Computational checks

`code/hd.py` computes $`\operatorname{hdepth}(I)`$ from the definition for all tuples with $`r\ge3`$, at least two even $`n_i`$, and $`N\le16`$ ($`457`$ cases); all equal $`\lfloor(N+r)/2\rfloor`$. `code/fast.py` checks $`\beta^d_k\ge0`$ for all such tuples with $`N\le45`$. `code/lemma_check.py` checks the coefficient inequalities of Steps 3–6 up to degree $`120`$ for $`a,b,m<25`$. We make no claim on the Stanley depth of $`I`$.

## References

\[1\]  
S. Bălănescu and M. Cimpoeaş, *On the Hilbert depth of certain monomial ideals and applications*, arXiv:2306.11015.
