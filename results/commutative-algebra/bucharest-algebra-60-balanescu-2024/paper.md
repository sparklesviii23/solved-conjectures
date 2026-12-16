# The Hilbert depth of a polynomial function is bounded in terms of its degree

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

For $`h:\mathbb Z_{\ge0}\to\mathbb Z_{\ge0}`$ with $`h(0)>0`$, Bălănescu and Cimpoeaş define $`\operatorname{hdepth}(h)`$ through the signs of the numbers $`\beta^d_k(h)=\sum_{j\le k}(-1)^{k-j}\binom{d-j}{k-j}h(j)`$, and conjecture that there is a constant $`C(n)`$ with $`\operatorname{hdepth}(h)\le C(n)`$ for every such $`h`$ that is a polynomial of degree $`n`$ with integer coefficients. We prove the conjecture: $`\operatorname{hdepth}(h)\le 3(n+1)^2-1`$ for every polynomial $`h`$ of degree at most $`n`$ (real coefficients allowed) with $`h(0)>0`$. The proof is a Farkas-type identity, $`\sum_{k=1}^{n+1}e_{n+1-k}\,\beta^d_k(h)=-e_{n+1}h(0)`$, where $`e_m`$ are the coefficients of $`(1-2w)^{n+1}(1-w)^{-d-1}`$. An exact linear-programming computation gives the sharp constants $`C(1)=4`$, $`C(2)=8`$, $`C(3)=12`$, $`C(4)=16`$.

## Statement

Let $`H_0=\{h:\mathbb Z_{\ge0}\to\mathbb Z_{\ge0}: h(0)>0\}`$ and, for $`0\le k\le d`$, $`\beta^d_k(h)=\sum_{j=0}^k(-1)^{k-j}\binom{d-j}{k-j}h(j)`$. Then $`\operatorname{hdepth}(h)=\max\{d:\beta^d_k(h)\ge0\text{ for all }0\le k\le d\}`$ \[1\].

<div class="conjecture">

**Conjecture 1** (\[1, Conjecture 1.2\]). For any $`n\ge1`$ there is $`C(n)>0`$ such that $`\operatorname{hdepth}(h)\le C(n)`$ for every $`h\in H_0`$ with $`h(j)=a_nj^n+\dots+a_1j+a_0`$, $`a_i\in\mathbb Z`$, $`a_0>0`$.

</div>

The source proves the cases $`n=1`$ (from \[2, Thm. 1.15\]) and $`n=2`$ (bound $`13`$), and partial results for $`n=3`$.

## Two lemmas

<div id="mono" class="lemma">

**Lemma 2**. *$`\beta^{d-1}_k(h)=\sum_{i=0}^k\beta^d_i(h)`$ for $`0\le k\le d-1`$. Hence, if $`\beta^d_k(h)\ge0`$ for all $`k\le d`$, the same holds for every $`d'\le d`$, and $`\operatorname{hdepth}(h)\ge d`$ if and only if $`\beta^d_k(h)\ge0`$ for all $`k\le d`$.*

</div>

<div class="proof">

*Proof.* Let $`B_d(t)=\sum_{j=0}^dh(j)t^j(1-t)^{d-j}`$. Expanding $`t^j(1-t)^{d-j}`$ shows $`B_d(t)=\sum_k\beta^d_kt^k`$. Since $`B_d(t)=(1-t)B_{d-1}(t)+h(d)t^d`$, we get $`\beta^d_k=\beta^{d-1}_k-\beta^{d-1}_{k-1}`$ for $`k\le d-1`$, which sums to the claim. ◻

</div>

<div id="closed" class="lemma">

**Lemma 3**. *Let $`h`$ be a polynomial of degree at most $`n`$. There is a polynomial $`Q`$ of degree at most $`n`$ with $`Q(0)=h(0)`$ such that, for $`0\le k\le d`$, $`\beta^d_k(h)`$ is the coefficient of $`t^k`$ in
``` math
A_d(t)\,Q(t),\qquad A_d(t)=(1-t)^{d+1}(1-2t)^{-(n+1)} .
```*

</div>

<div class="proof">

*Proof.* It is standard that $`\sum_{j\ge0}h(j)s^j=P(s)/(1-s)^{n+1}`$ with $`\deg P\le n`$ and $`P(0)=h(0)`$. As formal power series in $`t`$, with $`s=t/(1-t)`$ and $`1-s=(1-2t)/(1-t)`$,
``` math
\sum_{j\ge0}h(j)t^j(1-t)^{d-j}=(1-t)^d\frac{P(s)}{(1-s)^{n+1}}=(1-t)^{d+1}\frac{Q(t)}{(1-2t)^{n+1}},\quad Q(t)=(1-t)^nP\Big(\frac t{1-t}\Big).
```
The terms with $`j>d`$ are $`t^j(1-t)^{-(j-d)}`$ and have order $`j>d`$, so the coefficients of $`t^k`$, $`k\le d`$, coincide with those of $`B_d`$. ◻

</div>

## The bound

Let $`e_m=e_m(n,d)`$ be the coefficient of $`w^m`$ in $`(1-2w)^{n+1}(1-w)^{-(d+1)}`$, that is $`e_m=\sum_{i}\binom{n+1}{i}(-2)^i\binom{d+m-i}{m-i}`$.

<div id="ident" class="proposition">

**Proposition 4**. *For every polynomial $`h`$ of degree at most $`n`$ and every $`d\ge n+1`$,
``` math
\sum_{k=1}^{n+1}e_{n+1-k}\,\beta^d_k(h)=-e_{n+1}\,h(0).
```*

</div>

<div class="proof">

*Proof.* Write $`A_d(t)=\sum_mc_mt^m`$ and $`Q(t)=\sum_{l\le n}q_lt^l`$. By Lemma <a href="#closed" data-reference-type="ref" data-reference="closed">3</a>, the left side is $`\sum_lq_l\sum_ky_kc_{k-l}`$ with $`y_k=e_{n+1-k}`$. The inner sum is the coefficient of $`z^{l}`$ in $`y(z)A_d(1/z)`$, $`y(z)=\sum_ky_kz^k=z\,p(z)`$, $`p(z)=\sum_{m=0}^ne_mz^{n-m}`$. Since $`(1-2w)^{n+1}(1-w)^{-(d+1)}=A_d(w)^{-1}`$, the polynomial $`p(z)`$ is the part of $`z^nA_d(1/z)^{-1}`$ with non-negative powers of $`z`$, so $`p(z)A_d(1/z)=z^n-\big(\sum_{m>n}e_mz^{n-m}\big)A_d(1/z)=z^n-e_{n+1}z^{-1}+O(z^{-2})`$. Hence $`y(z)A_d(1/z)=z^{n+1}-e_{n+1}+O(z^{-1})`$: its coefficients of $`z^1,\dots,z^n`$ vanish and its constant term is $`-e_{n+1}`$. So the left side equals $`q_0\cdot(-e_{n+1})=-e_{n+1}h(0)`$. ◻

</div>

<div class="theorem">

**Theorem 5**. *Let $`n\ge1`$ and let $`h`$ be a polynomial of degree at most $`n`$ with real coefficients and $`h(0)>0`$, nonnegative on $`\mathbb Z_{\ge0}`$. Then $`\operatorname{hdepth}(h)\le3(n+1)^2-1`$. In particular Conjecture 1.2 of \[1\] holds with $`C(n)=3(n+1)^2-1`$.*

</div>

<div class="proof">

*Proof.* Let $`d=3(n+1)^2`$. We show $`e_m>0`$ for $`0\le m\le n+1`$. Since $`\binom{d+m-i}{m-i}/\binom{d+m}{m}=\prod_{j<i}\frac{m-j}{d+m-j}\le\big(\frac m{d+m}\big)^i`$,
``` math
\frac{e_m}{\binom{d+m}m}\ge1-\sum_{i\ge1}\binom{n+1}i\Big(\frac{2m}{d+m}\Big)^i=2-\Big(1+\frac{2m}{d+m}\Big)^{n+1}\ge2-\exp\Big(\frac{2(n+1)^2}{d+n+1}\Big)\ge 2-e^{2/3}>0,
```
using $`m\le n+1`$. If $`\operatorname{hdepth}(h)\ge d`$, then $`\beta^d_k(h)\ge0`$ for all $`k\le d`$ by Lemma <a href="#mono" data-reference-type="ref" data-reference="mono">2</a>, and the left side of Proposition <a href="#ident" data-reference-type="ref" data-reference="ident">4</a> is $`\ge0`$, while the right side is $`-e_{n+1}h(0)<0`$. This is a contradiction, so $`\operatorname{hdepth}(h)\le d-1`$. ◻

</div>

## Sharp constants for small degrees

Because the conditions $`\beta^d_k(h)\ge0`$ are linear in $`h`$, the largest $`d`$ for which some real polynomial of degree at most $`n`$ with $`h(0)=1`$ satisfies them is computable by linear programming in the variables $`\Delta^ih(0)`$, $`1\le i\le n`$. An exact rational simplex (`code/lpc.py`) gives the values $`4,8,12,16`$ for $`n=1,2,3,4`$; Lemma <a href="#mono" data-reference-type="ref" data-reference="mono">2</a> shows that infeasibility at $`d`$ implies infeasibility at all larger $`d`$. For $`n=1,2`$ these values are attained by integer polynomials (for example $`h(j)=9j^2-j+1`$ has Hilbert depth $`8`$, `code/hs.py`). The constant $`3(n+1)^2-1`$ is not sharp; the smallest $`d`$ with $`e_0,\dots,e_{n+1}>0`$ is $`5,9,14,19,23,28,33,39`$ for $`n=1,\dots,8`$ (`code/proof_check.py`).

## Replay

    python3 -I code/proof_check.py   # identity and positivity, n <= 8
    python3 -I code/lpc.py 3 40      # exact LP: C(3) = 12

## References

\[1\]  
S. Bălănescu and M. Cimpoeaş, On the Hilbert depth of quadratic and cubic functions, arXiv:2402.01478.

\[2\]  
S. Bălănescu and M. Cimpoeaş, earlier work on the Hilbert depth of integer sequences, cited as \[2\] in .
