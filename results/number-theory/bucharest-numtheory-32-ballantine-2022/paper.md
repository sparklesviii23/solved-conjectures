# Primitive representations by $`x^2+216y^2`$: a proof of Conjecture 1 of Ballantine, Merca and Radu

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Ballantine, Merca and Radu conjectured an exact formula for the number $`N_2(m)`$ of primitive solutions of $`x^2+216y^2=m`$, for $`m\equiv1\pmod{24}`$ with all prime divisors congruent to $`1,5,7,11\pmod{24}`$. We prove the formula. The form class group of discriminant $`-864`$ is $`(\mathbb Z/2)^2\times\mathbb Z/3`$; the condition $`m\equiv1\pmod{24}`$ puts every ideal of norm $`m`$ in the principal genus, and the count reduces to the number of sign choices whose cubic components cancel. The set $`P`$ of the conjecture is exactly the set of primes whose ideal classes have trivial cubic component.

## Statement

Let $`P`$ be the set of primes $`p`$ such that $`x^2+216y^2=jp`$ has a primitive solution for some $`j\in\{1,4,8\}`$. For $`m=p_1^{a_1}\cdots p_k^{a_k}q_1^{b_1}\cdots q_n^{b_n}`$ with distinct primes $`p_i\in P`$, $`q_i\notin P`$, let $`B(m)=|\{i:3\mid b_i\}|`$.

<div class="conjecture">

**Conjecture 1** (\[1, Conjecture 1\]). Let $`m\equiv1\pmod{24}`$ with all prime divisors congruent to $`1,5,7,11\pmod{24}`$. Then
``` math
N_2(m)=\frac{2^{n+k+1}+2^{B(m)+k+2}(-1)^{n-B(m)}}3 .
```

</div>

## Background

Let $`D=-864=-4\cdot216`$ and $`\mathcal O=\mathbb Z[\sqrt{-216}]`$, the order of conductor $`6`$ in $`K=\mathbb Q(\sqrt{-6})`$. We use the following standard facts \[2, §§3, 7\]. (a) The form class group $`C(D)`$ is isomorphic to the group of proper ideal classes of $`\mathcal O`$; a form represents $`p`$ if and only if its class or the inverse class contains an ideal of norm $`p`$. (b) For $`m`$ prime to $`6`$, ideals of $`\mathcal O`$ of norm $`m`$ correspond to ideals of $`\mathcal O_K`$ of norm $`m`$, multiplicatively; a prime $`p\nmid6`$ splits in $`\mathcal O`$ if and only if $`\left(\frac{-6}p\right)=1`$, that is $`p\equiv1,5,7,11\pmod{24}`$. (c) Genus theory: the classes of forms that represent a number $`m`$ prime to $`6`$ lie in one genus, determined by the assigned characters of $`D`$ at $`m`$, here $`\left(\frac m3\right)`$, $`(-1)^{(m-1)/2}`$ and $`(-1)^{(m^2-1)/8}`$ (since $`216\equiv0\pmod8`$); the principal genus equals $`C(D)^2`$ \[2, Theorem 3.15\].

<div id="lem:cl" class="lemma">

**Lemma 2**. *$`C(-864)\cong(\mathbb Z/2)^2\times\mathbb Z/3`$. The classes of order at most $`2`$ are those of $`x^2+216y^2`$, $`4x^2+4xy+55y^2`$, $`8x^2+27y^2`$ and $`8x^2+8xy+29y^2`$.*

</div>

<div class="proof">

*Proof.* There are $`12`$ reduced primitive forms of discriminant $`-864`$, and exactly the four listed are ambiguous (`code/forms864.py`). An abelian group of order $`12`$ with four elements of order at most $`2`$ is $`(\mathbb Z/2)^2\times\mathbb Z/3`$. ◻

</div>

<div id="lem:P" class="lemma">

**Lemma 3**. *Let $`p\equiv1,5,7,11\pmod{24}`$ be prime and $`\mathfrak p`$ a prime ideal of $`\mathcal O`$ above $`p`$. Then $`p\in P`$ if and only if $`[\mathfrak p]`$ has order at most $`2`$.*

</div>

<div class="proof">

*Proof.* By (a) and Lemma <a href="#lem:cl" data-reference-type="ref" data-reference="lem:cl">2</a>, $`[\mathfrak p]`$ has order at most $`2`$ if and only if $`p`$ is represented by one of the four ambiguous forms. If so, $`p=x^2+216y^2`$ gives $`j=1`$; and $`4(4x^2+4xy+55y^2)=(4x+2y)^2+216y^2`$, $`8(8x^2+27y^2)=(8x)^2+216y^2`$, $`8(8x^2+8xy+29y^2)=(8x+4y)^2+216y^2`$; in each case $`y`$ is odd and $`\gcd(x,y)=1`$ because $`p`$ is an odd prime, so the right sides are primitive. Conversely let $`X^2+216Y^2=jp`$. If $`j=4`$, then $`X=2X_1`$ and $`p=X_1^2+54Y^2`$: for $`Y`$ even, $`p=X_1^2+216(Y/2)^2`$; for $`Y`$ odd, $`X_1`$ is odd and $`p=4x^2+4xy+55y^2`$ with $`y=Y`$, $`x=(X_1-Y)/2`$. If $`j=8`$, then $`X=4X_2`$ and $`p=2X_2^2+27Y^2`$ with $`Y`$ odd: for $`X_2`$ even, $`p=8(X_2/2)^2+27Y^2`$; for $`X_2`$ odd, $`p=8x^2+8xy+29y^2`$ with $`y=Y`$, $`x=(X_2-Y)/2`$. ◻

</div>

## Proof

<div class="theorem">

**Theorem 4**. *Conjecture 1 of \[1\] is true.*

</div>

<div class="proof">

*Proof.* *Representations and ideals.* Since $`m`$ is prime to the conductor, a primitive solution $`(x,y)`$ gives the element $`\alpha=x+y\sqrt{-216}`$, not divisible in $`\mathcal O`$ by any integer $`d>1`$, and the principal ideal $`\alpha\mathcal O`$ of norm $`m`$. This ideal is primitive (not contained in $`d\mathcal O`$ for an integer $`d>1`$), and conversely every primitive principal ideal of norm $`m`$ arises from exactly two primitive solutions, $`\pm\alpha`$, because $`\mathcal O^\times=\{\pm1\}`$. By (b) every prime $`p\mid m`$ splits, $`p\mathcal O=\mathfrak p\bar{\mathfrak p}`$, and a primitive ideal of norm $`m`$ contains at most one of $`\mathfrak p,\bar{\mathfrak p}`$. So the primitive ideals of norm $`m`$ are the $`2^{k+n}`$ products $`\prod\mathfrak p_i^{a_i}\prod\mathfrak q_i^{b_i}`$ with one chosen prime above each $`p_i`$, $`q_i`$, and $`N_2(m)=2\cdot\#\{\text{such products that are principal}\}`$.

*Genus.* Each such ideal $`\mathfrak a`$ has norm $`m\equiv1\pmod{24}`$, so all assigned characters are $`1`$ at $`m`$, and by (c) $`[\mathfrak a]\in C(D)^2`$, which is the $`\mathbb Z/3`$-component by Lemma <a href="#lem:cl" data-reference-type="ref" data-reference="lem:cl">2</a>. So $`\mathfrak a`$ is principal if and only if the $`\mathbb Z/3`$-component of $`[\mathfrak a]`$ vanishes.

*Counting.* Fix a generator of the $`\mathbb Z/3`$-component and write $`c(\mathfrak r)\in\mathbb Z/3`$ for the component of $`[\mathfrak r]`$; $`c(\bar{\mathfrak r})=-c(\mathfrak r)`$. By Lemma <a href="#lem:P" data-reference-type="ref" data-reference="lem:P">3</a>, $`c(\mathfrak p_i)=0`$, and we may label $`\mathfrak q_i`$ so that $`c(\mathfrak q_i)=1`$. Choosing $`\mathfrak q_i`$ or $`\bar{\mathfrak q}_i`$ is a sign $`\varepsilon_i=\pm1`$, and $`c(\mathfrak a)=\sum_i\varepsilon_ib_i`$. The $`k`$ choices for the $`p_i`$ and the $`B(m)`$ choices with $`3\mid b_i`$ are free. For the remaining $`n'=n-B(m)`$ indices, $`\delta_i=\varepsilon_ib_i\bmod3`$ runs over $`\{1,-1\}`$ bijectively, and the number of sequences in $`\{\pm1\}^{n'}`$ with sum $`0\bmod3`$ is $`\frac13\sum_{\omega^3=1}(\omega+\omega^{-1})^{n'}=\frac{2^{n'}+2(-1)^{n'}}3`$. Hence
``` math
N_2(m)=2\cdot2^{k}2^{B(m)}\cdot\frac{2^{n'}+2(-1)^{n'}}3=\frac{2^{n+k+1}+2^{B(m)+k+2}(-1)^{n-B(m)}}3 .\qedhere
```
 ◻

</div>

The script `code/check_2212_09810.py` compares the formula with a direct count for all $`7757`$ admissible $`m\le300000`$; there is no mismatch.

## References

\[1\]  
C. Ballantine, M. Merca and C.-S. Radu, *Parity of 3-regular partition numbers and Diophantine equations*, arXiv:2212.09810.

\[2\]  
D. A. Cox, *Primes of the Form $`x^2+ny^2`$*, 2nd ed., Wiley, 2013.
