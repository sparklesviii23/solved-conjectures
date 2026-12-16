# Commuting roots of commuting invertible matrices, and a Floquet theorem for multiple recurrences: Conjectures 1 and 2 of Ghiu, Udrişte and Tuligă

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Ghiu, Udrişte and Tuligă conjectured that commuting invertible complex matrices $`P_1,\dots,P_m`$ have commuting $`k_\alpha`$-th roots (Conjecture 1), and noted that this implies a Floquet-type representation for discrete multiple recurrences with multi-periodic coefficients (Conjecture 2). Both conjectures are true. A $`k`$-th root of an invertible matrix can be chosen as a polynomial in the matrix, and polynomials in commuting matrices commute. This is a standard fact about primary matrix functions; we record the short proof and the consequence.

## Conjecture 1

<div class="conjecture">

**Conjecture 1** (\[1, Conjecture 1\]). Let $`P_1,\dots,P_m\in M_n(\mathbb C)`$ be invertible and pairwise commuting, and $`k_1,\dots,k_m\in\mathbb N^*`$. Then there are $`Q_\alpha\in M_n(\mathbb C)`$ with (a) $`Q_\alpha^{k_\alpha}=P_\alpha`$ and (b) $`Q_\alpha Q_\beta=Q_\beta Q_\alpha`$ for all $`\alpha,\beta`$.

</div>

<div id="lem" class="lemma">

**Lemma 2**. *Let $`P\in M_n(\mathbb C)`$ be invertible and $`k\ge1`$. There is $`f\in\mathbb C[z]`$ with $`f(P)^k=P`$.*

</div>

<div class="proof">

*Proof.* Let $`\chi(z)=\prod_{i=1}^s(z-\lambda_i)^{m_i}`$ be the characteristic polynomial, with distinct $`\lambda_i\ne0`$. On a disc around $`\lambda_i`$ not containing $`0`$ choose a holomorphic branch $`g_i`$ of $`z^{1/k}`$, and let $`T_i`$ be its Taylor polynomial of degree $`m_i-1`$ at $`\lambda_i`$. By the Chinese remainder theorem there is $`f\in\mathbb C[z]`$ with $`f\equiv T_i\pmod{(z-\lambda_i)^{m_i}}`$ for all $`i`$. In $`\mathbb C[[z-\lambda_i]]`$, $`f\equiv g_i`$ and hence $`f^k\equiv g_i^k=z`$ modulo $`(z-\lambda_i)^{m_i}`$. So $`\chi`$ divides $`z-f(z)^k`$, and $`P=f(P)^k`$ by the Cayley–Hamilton theorem. ◻

</div>

<div class="theorem">

**Theorem 3**. *Conjecture 1 of \[1\] is true.*

</div>

<div class="proof">

*Proof.* Let $`Q_\alpha=f_\alpha(P_\alpha)`$ with $`f_\alpha`$ from Lemma <a href="#lem" data-reference-type="ref" data-reference="lem">2</a> for $`(P_\alpha,k_\alpha)`$. Then (a) holds, and polynomials in pairwise commuting matrices commute, which gives (b). ◻

</div>

Invertibility is needed for (a): a nonzero nilpotent $`2\times2`$ Jordan block has no square root. The source proves the case $`n=2`$ under extra hypotheses \[1, Proposition 5\].

## Conjecture 2

<div class="conjecture">

**Conjecture 4** (\[1, Conjecture 2\]). Under the hypotheses of \[1, Section 2\] (relations (2), $`A_\alpha(t+T_\beta1_\beta)=A_\alpha(t)`$ and $`A_\alpha(t)`$ invertible), there are a function $`P`$ and constant invertible matrices $`B_1,\dots,B_m`$ with $`P(t+T_\alpha1_\alpha)=P(t)`$, $`B_\alpha B_\beta=B_\beta B_\alpha`$, and $`\Phi(t)=P(t)B_1^{t_1}\cdots B_m^{t_m}`$ for $`t\ge t_0`$.

</div>

<div class="theorem">

**Theorem 5**. *Conjecture 2 of \[1\] is true.*

</div>

<div class="proof">

*Proof.* By \[1, Remark 1\], Conjecture 1 implies Conjecture 2: the monodromy matrices $`\tilde C_\alpha`$ are invertible \[1, Proposition 2\] and commute \[1, Proposition 4\]; for $`T_\alpha\ge1`$ take commuting $`B_\alpha`$ with $`B_\alpha^{T_\alpha}=\tilde C_\alpha`$ (Conjecture 1), and $`B_\alpha=I`$ for $`T_\alpha=0`$; then \[1, Proposition 6\] gives $`P`$ with the stated properties. We checked that Propositions 2, 4 and 6 of \[1\] use neither $`n=2`$ nor the extra hypotheses of Proposition 5. ◻

</div>

The script `code/demo.py` computes commuting roots of a non-diagonalizable example by Hermite interpolation.

## References

\[1\]  
C. Ghiu, C. Udrişte and R. Tuligă, *Discrete linear multiple recurrence with multi-periodic coefficients*, arXiv:1506.05022.
