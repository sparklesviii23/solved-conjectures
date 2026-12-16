# Proof of Merca’s truncated theta conjecture for the two-block odd partition function

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Merca conjectured that the truncations $`F_N=P(q)\sum_{r=1}^{N}(-1)^{T_{r-1}}T_{\lceil r/2\rceil}q^{T_{r+1}}`$, $`N\equiv1,2\pmod 4`$, have nonnegative coefficients, positive from $`q^3`$ on, where $`P`$ generates $`\mathrm{pod}(n)`$. We prove this for all $`N`$. The truncation error of $`F_N`$ against Merca’s series $`A`$ is a positive combination of three weighted tails $`K^2(k)=P\sum_{i\ge0}(-1)^iT_{i+1}q^{(k+i)(2k+2i+1)}(1-q^{2k+2i+1})`$. We show $`K^2(k)\ge0`$ for every $`k\ge2`$. A finite part of the product $`(1-q)P`$ already makes the alternating sum nonnegative, and that statement involves only an explicit quasi-polynomial. We prove it with an exact telescoping of the polynomial part, an explicit bound on the periodic part, and positivity certificates with nonnegative coefficients. The argument uses Merca’s own theorem that $`A\ge0`$. Independently, an exact computation verifies the conjecture for every $`N`$ and every $`n\le10^5`$.

## The conjecture

Let $`T_r=r(r+1)/2`$, $`P(q)=\sum_n\mathrm{pod}(n)q^n=(-q;q^2)_\infty/(q^2;q^2)_\infty=(q^2;q^4)_\infty/(q;q)_\infty`$, and
``` math
S_N(q)=\sum_{r=1}^{N}(-1)^{T_{r-1}}T_{\lceil r/2\rceil}\,q^{T_{r+1}},\qquad S=S_\infty,\qquad A=PS=\sum_{n}a(n)q^n .
```
Merca \[1\] proves $`a(n)=\frac{\sigma(n)-\lambda(n)}{4}-\frac{\sigma(n/2)}2+\sigma(n/4)`$ (Theorem 1.1), hence $`a(n)>0`$ for $`n\ge3`$ and $`a(1)=a(2)=0`$ (Corollary 1.2).

<div class="conjecture">

**Conjecture 1** (Conjecture 1 of \[1). \] If $`N\equiv1,2\pmod4`$, then $`F_N:=P\,S_N`$ has nonnegative coefficients, and the coefficient of $`q^n`$ is positive for every $`n\ge3`$.

</div>

## Reduction to Gauss truncations

Gauss’s identity reads $`1/P=\psi(-q)=\sum_{s\ge0}(-1)^{T_s}q^{T_s}=\sum_{j\ge0}(-1)^jq^{j(2j+1)}(1-q^{2j+1})`$. Guo and Zeng \[2, Theorem 1.3\] prove, for $`k\ge1`$,
``` math
P\sum_{j=0}^{k-1}(-1)^jq^{j(2j+1)}(1-q^{2j+1})=1+(-1)^{k-1}G_k,\qquad
G_k=\sum_{n\ge k}\frac{(-q;q^2)_k(-q;q^2)_{n-k}\,q^{2(k+1)n-k}}{(q^2;q^2)_n}{n-1\brack k-1}_{q^2},
```
so $`G_k`$ has nonnegative coefficients and starts at $`q^{k(2k+1)}`$. Put $`H_l=q^{l(2l+1)}(1-q^{2l+1})P`$; then $`G_k+G_{k+1}=H_k`$ and $`H_l\ge0`$, because $`1/(1-q^{2l+1})`$ is a factor of $`P`$.

<div id="red" class="lemma">

**Lemma 2**. *Let $`N=4j+2`$ and $`M=2j+1`$. Then
``` math
F_N=\sum_{m=1}^{M}(-1)^{m-1}m\,G_m+T_M\,G_{M+1}=\sum_{l=1}^{M}(-1)^{l-1}T_lH_l ,
```
and $`F_{4j+1}=F_{4j+2}+T_{2j+1}q^{T_{4j+3}}P`$.*

</div>

<div class="proof">

*Proof.* Write $`T_{\lceil r/2\rceil}=\sum_{m\le\lceil r/2\rceil}m`$ and exchange the sums. With $`s=r+1`$ and $`(-1)^{T_{s-2}}=-(-1)^{T_s}`$,
``` math
S_N=\sum_{m=1}^{M}m\sum_{s=2m}^{N+1}(-1)^{T_{s-2}}q^{T_s}=\sum_{m=1}^{M}m\,(\Psi_{2m-1}-\Psi_{N+1}),\qquad \Psi_K=\sum_{s=0}^{K}(-1)^{T_s}q^{T_s}.
```
Pairing $`s=2i,2i+1`$ shows $`\Psi_{2k-1}=\sum_{j<k}(-1)^jq^{j(2j+1)}(1-q^{2j+1})`$, so $`P\Psi_{2k-1}=1+(-1)^{k-1}G_k`$. Here $`N+1=2(M+1)-1`$ and $`M+1`$ is even, so $`P\Psi_{N+1}=1-G_{M+1}`$. Multiplying by $`P`$ gives the first form. The second form follows from $`G_m=\sum_{i\ge0}(-1)^iH_{m+i}`$, or directly: the terms $`r=2l-1,2l`$ of $`S_N`$ sum to $`(-1)^{l-1}T_lq^{l(2l+1)}(1-q^{2l+1})`$. The last claim is the term $`r=4j+2`$ of $`S`$. ◻

</div>

The pairs in the second form are the terms $`r=2l-1,2l`$ of $`S_N`$. `code/gz4.py` checks the Guo–Zeng formula for $`k\le5`$ and both forms for $`N\le18`$ up to $`q^{400}`$.

<div id="cor" class="corollary">

**Corollary 3**. *(a) The case $`N\equiv2\pmod4`$ of the conjecture implies the case $`N\equiv1`$. (b) With $`L=M+1`$, $`F_N=A+V_L`$, where $`V_L=\sum_{i\ge0}(-1)^iT_{L+i}H_{L+i}`$. Hence $`F_N\ge0`$ whenever $`V_L\ge0`$. (c) For every $`N\equiv1,2\pmod4`$ and every $`3\le n<T_{N+4}`$, the coefficient of $`q^n`$ in $`F_N`$ is positive.*

</div>

<div class="proof">

*Proof.* (a) follows from the last identity in Lemma <a href="#red" data-reference-type="ref" data-reference="red">2</a>, because $`T_{2j+1}q^{T_{4j+3}}P\ge0`$. (b) follows from $`F_N=A-P(S-S_N)`$ and the second form of Lemma <a href="#red" data-reference-type="ref" data-reference="red">2</a>, applied to $`S`$ and to $`S_N`$. (c) Take $`N=4j+2`$; by (a) this suffices. Then $`V_L`$ begins with $`T_LH_L\ge0`$ at $`q^{L(2L+1)}=q^{T_{N+2}}`$, and its next term starts at $`q^{(L+1)(2L+3)}=q^{T_{N+4}}`$. So for $`n<T_{N+4}`$ the coefficient of $`q^n`$ in $`F_N`$ is $`a(n)`$ plus a nonnegative number, and $`a(n)>0`$ for $`n\ge3`$. ◻

</div>

## Exact check for all $`N`$

<div class="proposition">

**Proposition 4**. *The conjecture holds for every $`N\equiv1,2\pmod4`$ and every $`n\le 100000`$.*

</div>

<div class="proof">

*Proof.* If $`T_{N+2}>X`$, then $`F_N\equiv A\pmod{q^{X+1}}`$, and $`a(n)>0`$ for $`3\le n\le X`$. `code/allN.py` computes $`\mathrm{pod}(n)`$ for $`n\le X`$ from $`P\psi(-q)=1`$ in exact integer arithmetic. It then builds $`F_N`$ term by term for the 223 values of $`N\equiv1,2\pmod 4`$ with $`T_{N+2}\le X=10^5`$ and checks each coefficient. It also checks that the final series has positive coefficients for $`3\le n\le X`$ and agrees with Theorem 1.1 of \[1\] at $`n<300`$ and $`X-50\le n\le X`$. ◻

</div>

## Reduction to a single positivity lemma

For $`k\ge1`$ put $`K^2(k)=\sum_{i\ge0}(-1)^iT_{i+1}H_{k+i}`$, so that $`K^2(1)=A`$. Also put $`K^1(k)=\sum_{i\ge0}(-1)^i(i+1)H_{k+i}`$. Then $`G_k=\sum_{i\ge0}(-1)^iH_{k+i}`$, $`K^1(k)=K^2(k)+K^2(k+1)`$ and $`G_k=K^1(k)+K^1(k+1)`$; these identities hold as formal power series because $`H_{k+i}`$ starts at $`q^{(k+i)(2k+2i+1)}`$. Since $`T_{L+i}=T_L+Li+T_i`$, the tail of Corollary <a href="#cor" data-reference-type="ref" data-reference="cor">3</a>(b) is
``` math
V_L=(T_L-L)G_L+(L-1)K^1(L)+K^2(L)=T_L\,K^2(L)+(2T_L-L-1)\,K^2(L+1)+(T_L-L)\,K^2(L+2),
```
and all three coefficients are positive for $`L\ge2`$. `code/k2check.py` checks this identity to $`q^{3000}`$ for $`L=2,4,6`$.

<div id="reduce" class="proposition">

**Proposition 5**. *If $`K^2(k)`$ has nonnegative coefficients for every $`k\ge2`$, then Conjecture 1 holds for all $`N`$.*

</div>

<div class="proof">

*Proof.* Let $`N=4j+2`$ and $`L=2j+2\ge2`$. By Corollary <a href="#cor" data-reference-type="ref" data-reference="cor">3</a>(b) and the identity above, $`F_N-A=V_L\ge0`$. So $`[q^n]F_N\ge a(n)`$, which is $`>0`$ for $`n\ge3`$ by Corollary 1.2 of \[1\], and $`[q^n]F_N=a(n)=0`$ for $`n\le2`$. The case $`N\equiv1`$ follows from Corollary <a href="#cor" data-reference-type="ref" data-reference="cor">3</a>(a). ◻

</div>

## Proof of the lemma

<div id="K2" class="lemma">

**Lemma 6**. *For every $`k\ge2`$, $`K^2(k)`$ has nonnegative coefficients.*

</div>

<div class="proof">

*Proof.* *Step 1: a finite product suffices.* Since $`1-q^{2l+1}=(1-q)[2l+1]_q`$ and $`l(2l+1)=T_{2l}`$,
``` math
K^2(k)=P_1\,C_k,\qquad P_1=(1-q)P=\frac{(-q^3;q^2)_\infty}{(q^4;q^2)_\infty},\qquad C_k=\sum_{l\ge k}(-1)^{l-k}T_{l-k+1}\,q^{T_{2l}}[2l+1]_q .
```
Write $`P_1=\bar F\cdot R`$ with $`\bar F=(1+q^3)(1+q^5)/\prod_{j=2}^{7}(1-q^{2j})`$ and $`R=\prod_{s\ge3}(1+q^{2s+1})\prod_{j\ge8}(1-q^{2j})^{-1}`$. Since $`R\ge0`$, it suffices to show $`X_k:=C_k\bar F\ge0`$.

*Step 2: coefficients.* Let $`\rho(m)=[q^m]\,\bar F/(1-q)`$; $`\rho`$ is nondecreasing with $`\rho(0)=1`$. As $`(1-q)C_k=\sum_{s\ge2k}c_sq^{T_s}`$ with $`c_{2l}=(-1)^{l-k}T_{l-k+1}=-c_{2l+1}`$,
``` math
x_k(t):=[q^t]X_k=\sum_{s:\,T_s\le t}c_s\,\rho(t-T_s).
```
$`\bar F/(1-q)`$ is a proper rational function whose poles are roots of unity of order dividing $`840`$, of multiplicity at most $`7`$ at $`q=1`$ and at most $`4`$ elsewhere. Hence $`\rho(m)=p(m)+e(m)`$ for all $`m\ge0`$, where $`p`$ is a polynomial of degree $`6`$ (leading term $`m^6/58060800`$) and $`e`$ is a quasi-polynomial of degree $`\le3`$. `code/k2_proof.py` determines both exactly, by fitting each residue class mod $`840`$, and obtains $`|e(m)|\le\bar e(m)`$ for $`m\ge0`$ with an explicit cubic $`\bar e`$ (constant term $`<0.416`$, cubic coefficient $`1/258048`$).

*Step 3: the cases.* Write $`t=T_{2L}+v`$ with $`L\ge k`$, $`0\le v\le4L+2`$, and $`\lambda=L-k`$. For $`t<T_{2k}`$, $`x_k(t)=0`$. For $`\lambda=0`$, $`x_k(t)=\rho(v)-[v\ge2k+1]\rho(v-2k-1)\ge0`$, because $`\rho`$ is nondecreasing. For $`\lambda\ge1`$, split $`x_k=\mathrm{Main}+\mathrm{Err}`$ according to $`\rho=p+e`$. With $`Q(l)=T_{l-k+1}\bigl(p(t-T_{2l})-p(t-T_{2l+1})\bigr)`$, a polynomial of degree $`13`$ in $`l`$, let $`\hat Q=\sum_{m\ge0}(-\Delta/2)^mQ/2`$, so that $`\hat Q(l)+\hat Q(l+1)=Q(l)`$. Telescoping gives
``` math
\mathrm{Main}=\hat Q(k)+(-1)^\lambda\hat Q(L+1)+[v\le2L]\,(-1)^\lambda T_{\lambda+1}\,p(t-T_{2L+1}),
```
where the last term corrects for the incomplete last window. Moreover $`|\mathrm{Err}|\le\mathrm{ErrB}:=2\sum_{l=k}^{L}T_{l-k+1}\bar e(t-T_{2l})`$, which is a polynomial in $`(k,\lambda,v)`$ in closed form. So $`x_k(t)\ge F:=\mathrm{Main}-\mathrm{ErrB}`$, where $`F`$ is an explicit polynomial in $`(k,\lambda,v)`$ of total degree $`11`$. There are four versions of $`F`$: the parity of $`\lambda`$ times $`v\le2L`$ or $`v\ge2L+1`$. Substitute $`v=2L\,\sigma/(1+\sigma)`$, respectively $`v=(2L+1)(1+\sigma/(1+\sigma))`$, with $`\sigma\ge0`$, and shift $`k`$ and $`\lambda`$ to the start of each region. The numerators then have *only nonnegative coefficients* on the following regions: $`k\ge3`$ with $`\lambda\ge1`$ odd or $`\lambda\ge2`$ even; and $`k=2`$ with $`\lambda\ge4`$ even, $`\lambda\ge3`$ odd ($`v\le2L`$), or $`\lambda\ge1`$ odd ($`v\ge2L+1`$). Hence $`F\ge0`$ there (the endpoints $`v=2L`$ and $`v=4L+2`$ follow by continuity). The only cases left are $`k=2`$ with $`\lambda\in\{1,2\}`$, i.e. $`t<T_{10}=55`$. They are covered by a direct computation of $`X_k`$ for $`2\le k\le12`$ up to $`q^{6000}`$.

`code/k2_proof.py` carries out every step in exact rational arithmetic. It also cross-checks $`F`$ and $`|\mathrm{Err}|\le\mathrm{ErrB}`$ against direct summation at $`200`$ random points. ◻

</div>

<div class="theorem">

**Theorem 7**. *Conjecture 1 of \[1\] holds: for every $`N\equiv1,2\pmod 4`$ the series $`F_N`$ has nonnegative coefficients, and $`[q^n]F_N>0`$ for all $`n\ge3`$.*

</div>

<div class="proof">

*Proof.* Lemma <a href="#K2" data-reference-type="ref" data-reference="K2">6</a> and Proposition <a href="#reduce" data-reference-type="ref" data-reference="reduce">5</a>. ◻

</div>

## Remarks

Termwise arguments fail. The pairs $`T_lH_l-T_{l+1}H_{l+1}`$ and the third differences $`-\Delta^3H_l`$ have negative coefficients in windows of $`n`$ for every $`l`$ (`code/pair.py`, `code/d3big.py`). The positivity of $`K^2(k)`$ for $`k\ge2`$ is a boundary effect of the alternating sum. Boole summation predicts $`[q^n]K^2(k)\sim\frac{k-1}{4}(\mathrm{pod}(n)-\mathrm{pod}(n-1))`$, which vanishes for $`k=1`$, where $`K^2(1)=A`$ is of linear size. Passing to the finite product $`\bar F`$ turns this asymptotic into the polynomial certificates above. The proof relies on Theorem 1.1 of \[1\] only through $`A\ge0`$.

## References

\[1\]  
M. Merca, The two-block odd partition function, arXiv:2609.33770.

\[2\]  
V. J. W. Guo, J. Zeng, Two truncated identities of Gauss, J. Combin. Theory Ser. A 120 (2013) 700–707, arXiv:1205.4340.
