# Iterated bicrossed products of Hopf algebras need not reassociate: a negative answer to Question 5 of Agore, Bontea and Militaru

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Agore, Bontea and Militaru asked whether an iterated bicrossed product $`(A\bowtie_1H_1)\bowtie_2H_2`$ of Hopf algebras can always be rewritten as $`A\bowtie_1'(H_1\bowtie_2'H_2)`$ so that the canonical map is a Hopf algebra isomorphism. We show that the answer is no. A counterexample comes from the exact factorizations $`S_3=C_3C_2`$ and $`S_4=S_3C_4`$: the canonical map is not even an algebra isomorphism, for any choice of matched pairs, because $`C_2C_4`$ is not a subgroup of $`S_4`$.

## Question

<div class="conjecture">

**Conjecture 1** (\[1, Question 5\]). Let $`A,H_1,H_2`$ be Hopf algebras and $`(A,H_1,\triangleright_1,\triangleleft_1)`$, $`(A\bowtie_1H_1,H_2,\triangleright_2,\triangleleft_2)`$ matched pairs. Do there exist matched pairs $`(H_1,H_2,\triangleright_2',\triangleleft_2')`$ and $`(A,H_1\bowtie_2'H_2,\triangleright_1',\triangleleft_1')`$ such that the canonical map $`\Phi:(A\bowtie_1H_1)\bowtie_2H_2\to A\bowtie_1'(H_1\bowtie_2'H_2)`$, $`(a\bowtie_1g)\bowtie_2h\mapsto a\bowtie_1'(g\bowtie_2'h)`$, is an isomorphism of Hopf algebras?

</div>

## Two facts

(F1) If a group $`E`$ has subgroups $`G,H`$ with $`G\cap H=1`$ and $`GH=E`$, then there is a matched pair of groups, hence a matched pair of Hopf algebras $`(k[G],k[H])`$, and $`k[G]\bowtie k[H]\cong k[E]`$ via $`x\bowtie y\mapsto xy`$ \[1\], \[2\].

(F2) In a bicrossed product $`X\bowtie Y`$ with normalized actions, $`y\mapsto 1\bowtie y`$ is an algebra map, so $`\{1\bowtie y\}`$ is a subalgebra. This follows from the multiplication $`(a\bowtie h)(c\bowtie g)=a(h_{(1)}\triangleright c_{(1)})\bowtie(h_{(2)}\triangleleft c_{(2)})g`$.

## The counterexample

Let $`k`$ be a field. In $`S_4`$, acting on $`\{0,1,2,3\}`$, let $`A=\langle(0\,1\,2)\rangle\cong C_3`$, $`H_1=\langle(0\,1)\rangle\cong C_2`$, $`H_2=\langle(0\,1\,2\,3)\rangle\cong C_4`$. Then $`AH_1=\mathrm{Sym}\{0,1,2\}\cong S_3`$ with $`A\cap H_1=1`$, and $`S_3H_2=S_4`$ with $`S_3\cap H_2=1`$, since the non-trivial elements of $`H_2`$ move $`3`$. By (F1) we get matched pairs with $`k[A]\bowtie_1k[H_1]\cong k[S_3]`$ and $`(k[A]\bowtie_1k[H_1])\bowtie_2k[H_2]\cong k[S_4]`$, the isomorphism being $`(a\bowtie_1g)\bowtie_2h\mapsto agh`$.

<div class="theorem">

**Theorem 2**. *For this data, no matched pairs $`(H_1,H_2,\triangleright_2',\triangleleft_2')`$ and $`(A,H_1\bowtie_2'H_2,\triangleright_1',\triangleleft_1')`$ make $`\Phi`$ an algebra isomorphism. So the answer to the question is no.*

</div>

<div class="proof">

*Proof.* Suppose $`\Phi`$ is an algebra isomorphism. By (F2), $`T=\{1\bowtie_1'z:z\in H_1\bowtie_2'H_2\}`$ is a subalgebra of the target. Its preimage is $`\Phi^{-1}(T)=\operatorname{span}\{(1\bowtie_1g)\bowtie_2h:g\in H_1,h\in H_2\}`$, which must be a subalgebra. Under the isomorphism with $`k[S_4]`$ this is the span of the set $`H_1H_2`$ of $`8`$ distinct permutations. The group elements form a basis of $`k[S_4]`$, so this span is a subalgebra only if $`H_1H_2`$ is closed under multiplication, that is, a subgroup of order $`8`$. The only subgroup of order $`8`$ of $`S_4`$ that contains $`(0\,1\,2\,3)`$ is the dihedral group $`\langle(0\,1\,2\,3),(0\,2)\rangle`$, which does not contain $`(0\,1)`$. This is a contradiction. ◻

</div>

The script `code/s4.py` checks the two exact factorizations and that $`H_1H_2`$ is not closed under multiplication.

<div class="remark">

*Remark 3*. The proof gives a necessary condition: $`\operatorname{span}\{(1\bowtie_1g)\bowtie_2h\}`$ must be a subalgebra of $`(A\bowtie_1H_1)\bowtie_2H_2`$; for group algebras, $`H_1H_2`$ must be a subgroup. We give no sufficient condition.

</div>

## References

\[1\]  
A. L. Agore, C. G. Bontea and G. Militaru, *Classifying bicrossed products of Hopf algebras*, arXiv:1205.6110.

\[2\]  
S. Majid, *Foundations of Quantum Group Theory*, Cambridge University Press, 1995.
