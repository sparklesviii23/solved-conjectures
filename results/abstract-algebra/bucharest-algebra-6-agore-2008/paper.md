# The functors between the categories of crossed systems need not have adjoints

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Agore and Militaru defined three categories $`E_1(H,G)\subseteq E_3(H,G)`$ and $`E_2(H,G)`$ of normalized crossed systems of groups $`H,G`$, with functors $`F_{12}\colon E_1\to E_2`$, $`F_{23}\colon E_2\to E_3`$ and the inclusion $`i\colon E_1\to E_3`$, and asked whether these have left or right adjoints. In general they do not: for $`H=G=\mathbb Z_2`$ none of the three functors has a left or a right adjoint. For $`H=1`$ (or $`G=1`$) the functors $`F_{12}`$ and $`i`$ have no adjoints, while $`F_{23}`$ is an isomorphism.

## The question

For groups $`H,G`$ the objects of $`E_1,E_2,E_3`$ are the normalized crossed systems $`(H,G,\alpha,f)`$ \[1, Section 3\]. Morphisms $`(\alpha,f)\to(\alpha',f')`$ are: in $`E_1`$, group maps $`\psi\colon H\#^f_\alpha G\to H\#^{f'}_{\alpha'}G`$ with $`\psi i_H=i'_H`$, $`\pi'_G\psi=\pi_G`$; in $`E_2`$, triples $`(\eta,\psi,\gamma)`$ of group maps with $`\psi i_H=i'_H\eta`$, $`\pi'_G\psi=\gamma\pi_G`$; in $`E_3`$, all group maps $`\psi`$. The functors are $`F_{12}(\psi)=(\mathrm{Id}_H,\psi,\mathrm{Id}_G)`$, $`F_{23}(\eta,\psi,\gamma)=\psi`$ and $`i=F_{23}F_{12}`$.

<div class="conjecture">

**Conjecture 1** (Problem 5 of \[1\]). Do $`F_{12}`$, $`F_{23}`$ or $`i`$ have right or left adjoints?

</div>

## One object

<div class="proposition">

**Proposition 2**. *Let $`H=1`$ and $`G=\mathbb Z_2`$. Then $`F_{12}`$ and $`i`$ have neither a left nor a right adjoint.*

</div>

<div class="proof">

*Proof.* There is one crossed system, with crossed product $`G`$. $`E_1`$ has the identity as only morphism, while $`E_2(\ast,\ast)\cong E_3(\ast,\ast)\cong\operatorname{End}(\mathbb Z_2)`$ has two elements. A functor $`F`$ from the terminal category to a one-object category with monoid $`M`$ has a right adjoint $`R`$ only if $`M=\operatorname{Hom}(F\ast,\ast)\cong\operatorname{Hom}(\ast,R\ast)`$ is a singleton, and similarly for a left adjoint. ◻

</div>

## The case $`H=G=\mathbb Z_2`$

Since $`\operatorname{Aut}(\mathbb Z_2)=1`$, every action is trivial and the crossed systems are the two normalized cocycles $`f\colon\mathbb Z_2\times\mathbb Z_2\to\mathbb Z_2`$, with crossed products $`\mathbb Z_2\times\mathbb Z_2`$ and $`\mathbb Z_4`$. All hom-sets are finite: in total $`E_1,E_2,E_3`$ have $`4`$, $`20`$ and $`28`$ morphisms.

<div class="theorem">

**Theorem 3**. *For $`H=G=\mathbb Z_2`$ none of $`F_{12}`$, $`F_{23}`$, $`i`$ has a left or a right adjoint.*

</div>

<div class="proof">

*Proof.* A functor $`F\colon\mathcal A\to\mathcal B`$ has a right adjoint iff for every object $`Y`$ of $`\mathcal B`$ there are $`Z\in\mathcal A`$ and $`u\in\mathcal B(FZ,Y)`$ such that $`\phi\mapsto u\circ F\phi`$ is a bijection $`\mathcal A(X,Z)\to\mathcal B(FX,Y)`$ for every $`X`$; dually for left adjoints. With two objects and the hom-sets listed by `code/adj.py` this is a finite check, and it fails for all three functors and both sides. ◻

</div>

The same script confirms the one-object statements, and shows that for $`H=\mathbb Z_2`$, $`G=\mathbb Z_3`$ the functor $`F_{23}`$ is an isomorphism (so it has both adjoints) while $`F_{12}`$ and $`i`$ have none.

## Limits

Which pairs $`(H,G)`$ admit adjoints for $`F_{23}`$ is not determined here.

## References

\[1\]  
A. L. Agore and G. Militaru, Crossed product of groups. Applications, arXiv:0805.4077 (2008).
