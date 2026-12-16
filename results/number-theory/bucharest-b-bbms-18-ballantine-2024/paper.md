# A generating function proof of Conjecture 18 of Ballantine, Beck, Merca and Sagan

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Ballantine, Beck, Merca and Sagan conjectured six identities for the forward differences $`\Delta^{k-1}`$ of part multiplicities in the images of the elementary symmetric map $`\mathrm{pre}_k`$. We prove all six identities for every $`k\ge2`$ and $`n\ge0`$ when the images are counted with multiplicity. This is the reading in which the source paper expects the conjectures to follow from the injectivity of $`\mathrm{pre}_k`$. For the reading with distinct image partitions, the identities hold if no two partitions with the same image contribute the relevant parts; a direct computation confirms all six identities in this reading for $`k\in\{2,3,4\}`$ and all $`n`$ whose needed values have index at most $`32`$. The proof also gives a general formula for any part size $`c`$.

## Statement

For a partition $`\lambda`$ with $`\ell(\lambda)\ge k`$, $`\mathrm{pre}_k(\lambda)`$ is the partition whose parts are the products of the $`k`$-element index subsets of the parts of $`\lambda`$ \[1\]. Let $`P(n)`$ be the set of partitions of $`n`$, $`P_k(n)`$ those with at least $`k`$ parts. For a finite family $`S`$ of partitions, $`m_c(S)`$ is the total number of parts equal to $`c`$ in the members of $`S`$. The source uses $`\mathrm{ImP}_k(n)=\mathrm{pre}_k(P_k(n))`$ and $`\mathrm{ImP}_k[m,n]=\biguplus_{i=m}^n\mathrm{ImP}_k(i)`$, and the forward difference $`\Delta s_n=s_{n+1}-s_n`$ taken in $`n`$. In this note, $`\mathrm{ImP}_k(n)`$ is the multiset $`\{\mathrm{pre}_k(\lambda):\lambda\in P_k(n)\}`$ (images with multiplicity). Then
``` math
\begin{equation}
\label{eq:M}
M_c^{(k)}(n):=m_c(\mathrm{ImP}_k(n))=\sum_{\lambda\in P_k(n)} m_c(\mathrm{pre}_k(\lambda)).
\end{equation}
```
$`P(n)=\emptyset`$ for $`n<0`$.

<div id="conj" class="conjecture">

**Conjecture 1** (\[1, Conjecture 18\]). For $`n\ge0`$ and $`k\ge2`$:
``` math
\begin{align*}
\Delta^{k-1} m_4(\mathrm{ImP}_k[n,n+1]) &= m_2(P(n))+m_4(P[n,n+1]),\\
\Delta^{k-1} m_6(\mathrm{ImP}_k(n)) &= m_6(P(n))+m_2(P(n-2))-m_3(P(n-2)),\\
\Delta^{k-1} m_6(\mathrm{ImP}_k[n,n+1]) &= m_3(P(n))+m_6(P[n,n+1]),\\
\Delta^{k-1} m_9(\mathrm{ImP}_k[n,n+2]) &= m_3(P(n))+m_9(P[n,n+2]),\\
\Delta^{k-1} m_{10}(\mathrm{ImP}_k[n,n+1]) &= m_5(P(n))+m_{10}(P[n,n+1]),\\
\Delta^{k-1} m_p(\mathrm{ImP}_k(n)) &= m_p(P(n)) \quad (p=1 \text{ or } p \text{ prime}).
\end{align*}
```

</div>

## Generating functions

Let $`P_{\ge2}(q)=\prod_{i\ge2}(1-q^i)^{-1}`$, the generating function of partitions with no part $`1`$. Write each $`\lambda`$ as $`1^{j}\cup\mu`$, where $`j=m_1(\lambda)`$ and $`\mu`$ has no part $`1`$.

<div id="lem:count" class="lemma">

**Lemma 2**. *Let $`c\ge2`$ and $`k\ge2`$. Let $`N_1(\mu,c)=m_c(\mu)`$, and let $`N_2(\mu,c)`$ be the number of $`2`$-element index subsets of $`\mu`$ with product $`c`$. Assume $`c`$ is not a product of three integers $`\ge2`$. Then for $`\lambda=1^j\cup\mu`$,
``` math
m_c(\mathrm{pre}_k(\lambda))=\binom{j}{k-1}N_1(\mu,c)+\binom{j}{k-2}N_2(\mu,c).
```
For $`c=1`$, $`m_1(\mathrm{pre}_k(\lambda))=\binom{j}{k}`$.*

</div>

<div class="proof">

*Proof.* A $`k`$-subset of indices has product $`c`$ if and only if its factors different from $`1`$ have product $`c`$. Since $`c`$ is not a product of three factors $`\ge2`$, there are one or two such factors. With one factor, we choose it among the parts of $`\mu`$ equal to $`c`$ and the other $`k-1`$ indices among the $`j`$ ones. With two factors, we choose a pair in $`\mu`$ with product $`c`$ and $`k-2`$ ones. If $`\ell(\lambda)<k`$, both sides are $`0`$, because then $`j+\ell(\mu)<k`$. For $`c=1`$, all $`k`$ factors are ones. ◻

</div>

All $`c`$ in Conjecture <a href="#conj" data-reference-type="ref" data-reference="conj">1</a> ($`1`$, primes, $`4,6,9,10`$) satisfy the assumption of the lemma. Let $`F_c^{(k)}(q)=\sum_{n\ge0}M_c^{(k)}(n)q^n`$ and $`R_c(q)=\sum_{n\ge0}m_c(P(n))q^n`$. Since $`\sum_{j\ge0}\binom{j}{i}q^j=q^i/(1-q)^{i+1}`$,
``` math
\begin{equation}
\label{eq:F}
F_c^{(k)}(q)=\frac{q^{k-1}}{(1-q)^{k}}A_c(q)+\frac{q^{k-2}}{(1-q)^{k-1}}B_c(q),
\end{equation}
```
where $`A_c(q)=\sum_\mu N_1(\mu,c)q^{|\mu|}`$ and $`B_c(q)=\sum_\mu N_2(\mu,c)q^{|\mu|}`$, the sums over partitions $`\mu`$ without part $`1`$. Standard counting gives, for $`c\ge2`$,
``` math
A_c=\frac{q^c}{1-q^c}P_{\ge2},\qquad
B_c=P_{\ge2}\sum_{\substack{\{a,b\},\ ab=c\\ 2\le a<b}}\frac{q^{a}}{1-q^{a}}\frac{q^{b}}{1-q^{b}}
+P_{\ge2}\sum_{\substack{a\ge2\\ a^2=c}}\frac{q^{2a}}{(1-q^a)^2},
```
since $`\sum_{m\ge0}m\,x^m=x/(1-x)^2`$ and $`\sum_{m\ge0}\binom{m}{2}x^m=x^2/(1-x)^3`$, and the generating function of $`\mu`$ factors over part sizes. Also $`R_c=\frac{q^c}{1-q^c}\cdot\frac{P_{\ge2}}{1-q}`$ for $`c\ge2`$.

<div id="lem:delta" class="lemma">

**Lemma 3**. *Let $`s_n`$ be a sequence with $`s_n=0`$ for $`n<k-1`$ and generating function $`S(q)`$. Then $`\sum_{n\ge0}(\Delta^{k-1}s)_n q^n=\bigl(\tfrac{1-q}{q}\bigr)^{k-1}S(q)`$.*

</div>

<div class="proof">

*Proof.* $`(\Delta^{k-1}s)_n=\sum_{i=0}^{k-1}(-1)^{k-1-i}\binom{k-1}{i}s_{n+i}`$, and $`\sum_{n\ge0}s_{n+i}q^n=q^{-i}S(q)`$ because $`s_m=0`$ for $`m<i\le k-1`$. Sum over $`i`$. ◻

</div>

The sequence $`M_c^{(k)}(n)`$ vanishes for $`n<k-1`$, because a partition with a $`k`$-subset of product $`c\ge1`$ has at least $`k`$ parts. By Lemma <a href="#lem:delta" data-reference-type="ref" data-reference="lem:delta">3</a> and <a href="#eq:F" data-reference-type="eqref" data-reference="eq:F">[eq:F]</a>:

<div id="thm:general" class="theorem">

**Theorem 4**. *For $`k\ge2`$ and $`c\ge2`$ as in Lemma <a href="#lem:count" data-reference-type="ref" data-reference="lem:count">2</a>,
``` math
\sum_{n\ge0}\Delta^{k-1}M_c^{(k)}(n)\,q^n=\frac{A_c}{1-q}+\frac{B_c}{q}=R_c+\frac{B_c}{q}.
```
In particular the left side does not depend on $`k`$. For $`c=1`$, the left side equals $`\frac{q}{(1-q)^2}P_{\ge2}=R_1`$.*

</div>

<div class="proof">

*Proof.* Multiply <a href="#eq:F" data-reference-type="eqref" data-reference="eq:F">[eq:F]</a> by $`(1-q)^{k-1}q^{1-k}`$. For $`c=1`$, $`F_1^{(k)}=\frac{q^k}{(1-q)^{k+1}}P_{\ge2}`$ and $`R_1=\sum_{\lambda}m_1(\lambda)q^{|\lambda|}=\frac{q}{(1-q)^2}P_{\ge2}`$. ◻

</div>

## Proof of the conjecture

For sums over windows, $`\sum_{n\ge0}(s_n+s_{n+1})q^n=(1+q^{-1})S(q)`$ and $`\sum_{n\ge0}(s_n+s_{n+1}+s_{n+2})q^n=(1+q^{-1}+q^{-2})S(q)`$ when $`s_0=s_1=0`$. This holds here, because the least exponent in $`R_c+B_c/q`$ is at least $`\min(c,\,c'-1)\ge 2`$, where $`c'\ge4`$ is the least $`a+b`$ with $`ab=c`$, $`a,b\ge2`$.

<div class="theorem">

**Theorem 5**. *In the multiset reading, all six identities of Conjecture <a href="#conj" data-reference-type="ref" data-reference="conj">1</a> hold for every $`k\ge2`$ and $`n\ge0`$.*

</div>

<div class="proof">

*Proof.* By Theorem <a href="#thm:general" data-reference-type="ref" data-reference="thm:general">4</a>, each identity is equivalent to an identity of power series. We write $`X=P_{\ge2}`$.

- $`c=p`$ prime: $`B_p=0`$, so the left side is $`R_p`$. For $`c=1`$ see Theorem <a href="#thm:general" data-reference-type="ref" data-reference="thm:general">4</a>.

- $`c=4`$: $`B_4=X\frac{q^4}{(1-q^2)^2}`$. We need $`(1+q^{-1})B_4/q=R_2`$: $`(1+q)\frac{q^2}{(1-q^2)^2}X=\frac{q^2}{(1-q)(1-q^2)}X=R_2`$.

- $`c=6`$: $`B_6=X\frac{q^5}{(1-q^2)(1-q^3)}`$. First identity: we need $`B_6/q=q^2(R_2-R_3)`$. Indeed $`q^2\bigl(\frac{q^2}{1-q^2}-\frac{q^3}{1-q^3}\bigr)\frac{X}{1-q}=\frac{q^4(1-q)}{(1-q^2)(1-q^3)}\frac{X}{1-q}=B_6/q`$. Second identity: $`(1+q^{-1})B_6/q=\frac{q^3(1+q)}{(1-q^2)(1-q^3)}X=\frac{q^3}{(1-q)(1-q^3)}X=R_3`$.

- $`c=9`$: $`B_9=X\frac{q^6}{(1-q^3)^2}`$, and $`(1+q^{-1}+q^{-2})B_9/q=\frac{q^3(1+q+q^2)}{(1-q^3)^2}X=R_3`$.

- $`c=10`$: $`B_{10}=X\frac{q^7}{(1-q^2)(1-q^5)}`$, and $`(1+q^{-1})B_{10}/q=\frac{q^5(1+q)}{(1-q^2)(1-q^5)}X=R_5`$.

In each window identity, the right side of the conjecture is $`m_a(P(n))`$ plus the window sum of $`m_c(P(\cdot))`$, and the window sum of $`R_c`$ cancels against the same window sum on the left. The term $`m_2(P(n-2))-m_3(P(n-2))`$ has generating function $`q^2(R_2-R_3)`$. ◻

</div>

## Distinct images

If the source intends $`\mathrm{ImP}_k(n)`$ as a set, the two readings agree whenever no two distinct $`\lambda,\lambda'\in P_k(n)`$ with $`\mathrm{pre}_k(\lambda)=\mathrm{pre}_k(\lambda')`$ have the part $`c`$ in the image. For $`k=2`$ this holds because $`\mathrm{pre}_2`$ is injective \[2\]. For $`k\ge3`$, $`\mathrm{pre}_k`$ is not injective \[3\]. The script `code/check18.py` checks all six identities in both readings for $`k\in\{2,3,4\}`$ and every $`n`$ whose needed values have index at most $`32`$; there is no failure. We do not prove the set reading for $`k\ge3`$.

## References

\[1\]  
C. Ballantine, G. Beck, M. Merca and B. E. Sagan, *Elementary symmetric partitions*, arXiv:2409.11268 (v3, 2024).

\[2\]  
S. J. Li, *A note on multiset reconstruction from sum and pairwise products*, arXiv:2508.00971 (2025).

\[3\]  
V. Hadelyn, H. Niergarth, W. Li and W. Li, *Counterexamples regarding elementary symmetric partitions*, arXiv:2606.00420 (2026).
