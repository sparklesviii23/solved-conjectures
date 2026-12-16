# Merca’s conjectures on powers of two as sums over partitions: proofs and boundary corrections

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Merca stated three conjectures on weighted sums over partitions $`\lambda_1\ge\dots\ge\lambda_n\ge0`$ of $`n`$ with weights built from binomial coefficients and odd double factorials. We prove all three by writing each sum as a coefficient of a function of $`A(x)=1-\sqrt{1-2x}`$ or $`A(x)=(1-2x)^{-1/2}-1`$. Conjecture 3 holds exactly as stated. Conjecture 2 holds for $`n\ge1`$ in part 1 and for $`n\ge2`$ in part 2; part 2 fails at $`n=1`$. Conjecture 1 holds for all $`n\ge3`$; at $`n=2`$ parts 1 and 2 become equalities and parts 3 and 4 fail. The boundary failures were noted before; the proofs for the remaining ranges are new to our knowledge.

## Notation

Sums run over $`\lambda_1\ge\dots\ge\lambda_n\ge0`$ with $`\sum\lambda_i=n`$. Let $`B(\lambda)=\prod_{i=1}^n\binom{\lambda_i}{\lambda_{i+1}}`$ ($`\lambda_{n+1}=0`$), and $`W_1(\lambda)=\prod_i(c_i/i)^{\lambda_i}`$ with $`c=(1,1,3,5,\dots,2n-3)`$, $`W_2`$ the same with $`c=(1,3,5,\dots,2n-1)`$ \[1\].

<div id="lem" class="lemma">

**Lemma 1**. *For any function $`w`$, $`\sum_\lambda w(\lambda_1)B(\lambda)W(\lambda)=\sum_{k\ge1}w(k)\,[x^n]A(x)^k`$, where $`A_1(x)=\sum_{j\ge1}\frac{(2j-3)!!}{j!}x^j=1-\sqrt{1-2x}`$ for $`W_1`$ and $`A_2(x)=\sum_{j\ge1}\frac{(2j-1)!!}{j!}x^j=(1-2x)^{-1/2}-1`$ for $`W_2`$ (with $`(-1)!!=1`$).*

</div>

<div class="proof">

*Proof.* Put $`k=\lambda_1`$ and $`t_j=\lambda_j-\lambda_{j+1}`$. Then $`\sum_jt_j=k`$, $`\sum_jjt_j=n`$, and $`\lambda\mapsto t`$ is a bijection onto these vectors. Telescoping gives $`B(\lambda)=k!/\prod_jt_j!`$, and $`\lambda_i=\sum_{j\ge i}t_j`$ gives $`W(\lambda)=\prod_ja_j^{t_j}`$ with $`a_j=c_1\cdots c_j/j!`$. The multinomial theorem gives $`[x^n]A^k`$. ◻

</div>

Let $`s=\sqrt{1-2x}`$ and $`b_m=[x^m]s^{-1}=\binom{2m}m2^{-m}`$; $`b_m\ge1`$ is nondecreasing. Note $`1-A_1=s`$ and $`1+A_2=1/s`$.

## Conjecture 3

<div class="theorem">

**Theorem 2**. *For $`n\ge2`$: $`\sum_\lambda(1+\lambda_1)B W_1=2^n`$ and $`\sum_\lambda(-1)^{1+\lambda_1}(1+\lambda_1)BW_2=0`$.*

</div>

<div class="proof">

*Proof.* $`\sum_k(1+k)A^k=(1-A)^{-2}`$, so the first sum is $`[x^n]s^{-2}=[x^n](1-2x)^{-1}=2^n`$. $`\sum_k(-1)^{1+k}(1+k)A^k=-(1+A)^{-2}`$, so the second is $`-[x^n](1-2x)=0`$ for $`n\ge2`$. ◻

</div>

## Conjecture 2

<div class="theorem">

**Theorem 3**. *(1) For $`n\ge1`$: $`\sum_\lambda\frac{\lambda_1}{n+1}BW_1=\frac{(2n)!!-(2n-1)!!}{(n+1)!}`$. (2) $`\sum_\lambda(-1)^{1+\lambda_1}\frac{\lambda_1}{n+1}BW_2=-\frac{(2n-3)!!}{(n+1)!}`$ for $`n\ge2`$, while for $`n=1`$ it equals $`+\frac12`$, not $`-\frac12`$.*

</div>

<div class="proof">

*Proof.* (1) $`\sum_kkA^k=A/(1-A)^2=s^{-2}-s^{-1}`$, so the sum is $`(2^n-b_n)/(n+1)`$, and $`2^nn!=(2n)!!`$, $`b_nn!=(2n-1)!!`$. (2) $`\sum_k(-1)^{1+k}kA^k=A/(1+A)^2=s-s^2=s-1+2x`$, and $`[x^n]s=-(2n-3)!!/n!`$ for $`n\ge2`$; at $`n=1`$ the value is $`(-1+2)/2`$. ◻

</div>

## Conjecture 1

<div class="theorem">

**Theorem 4**. *For $`n\ge3`$: $`\sum_{\lambda_1\text{ odd}}\frac n{\lambda_1}BW_1>2^{n-2}`$, $`\sum_{\lambda_1\text{ even}}\frac n{\lambda_1}BW_1<2^{n-2}`$, $`\sum_{\lambda_1\text{ odd}}\frac n{\lambda_1}BW_2>2^n`$ and $`\sum_{\lambda_1\text{ even}}\frac n{\lambda_1}BW_2>2^{n-1}`$. For $`n=2`$ the first two are equalities and the last two fail.*

</div>

<div class="proof">

*Proof.* By the lemma, the odd and even sums are $`\frac n2[x^n]\big(\log(1+A)-\log(1-A)\big)`$ and $`\frac n2[x^n]\big(-\log(1+A)-\log(1-A)\big)`$.

*Parts 1, 2.* $`-\log(1-A_1)=-\frac12\log(1-2x)`$ contributes $`2^{n-2}`$. With $`c_n=[x^n]\log(1+A_1)`$, the sums are $`2^{n-2}\pm\frac n2c_n`$, so both parts are equivalent to $`c_n>0`$. Since $`\frac d{dx}\log(2-s)=\frac1{s(2-s)}=\frac{2s^{-1}+1}{3+2x}`$ (because $`(2+s)(2-s)=3+2x`$), with $`N=n-1`$,
``` math
nc_n=\sum_{k=0}^N(-1)^kt_k+\tfrac13(-\tfrac23)^N,\qquad t_k=\tfrac23(\tfrac23)^kb_{N-k}.
```
As $`t_{k+1}\le\frac23t_k`$, the alternating sum is at least $`t_0-t_1\ge t_0/3=\frac29b_N\ge\frac29>\frac13(\frac23)^N`$ for $`N\ge2`$. At $`n=2`$, $`c_2=0`$.

*Parts 3, 4.* $`\log(1+A_2)=-\frac12\log(1-2x)`$. With $`f_n=-n[x^n]\log(1-A_2)`$ the sums are $`2^{n-2}+\frac{f_n}2`$ and $`-2^{n-2}+\frac{f_n}2`$, and both parts are equivalent to $`f_n>3\cdot2^{n-1}`$. Since $`\frac d{dx}\log(2-s^{-1})=-\frac{2s+1}{(1-2x)(3-8x)}`$,
``` math
f_n=\sum_{k=0}^N\tfrac13(\tfrac83)^k\big(2b_{N-k}+2^{N-k}\big)>2^N\big((\tfrac43)^{N+1}-1\big)\ge3\cdot2^N\quad(N\ge4),
```
using $`(\frac43)^5>4`$. Directly $`f_3=13>12`$ and $`f_4=39>24`$; at $`n=2`$, $`f_2=4<6`$. ◻

</div>

## Check

The script `code/gf_check.py` compares all closed forms with brute-force partition sums for $`n\le22`$ and checks the conditions for $`3\le n\le300`$.

## References

\[1\]  
M. Merca, *The powers of two as sums over partitions*, arXiv:2009.06612.
