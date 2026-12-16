# The minimal permutation degree is not the minimal size of a Yang–Baxter solution with prescribed automorphism group

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

For a finite group $`G`$ let $`\nu(G)`$ be the least $`|X|`$ such that $`G\cong\operatorname{Aut}(X,R)`$ for a solution $`R`$ of the braid equation on $`X`$. Militaru noted $`\nu(G)\ge\mu(G)`$, the minimal degree of a faithful permutation representation, and asked for $`\nu(G)`$ in general. We show that the bound is not sharp: $`\nu(A_n)>n=\mu(A_n)`$ for every $`n\ge5`$, and $`\nu(A_5)\ge11`$. On the other hand $`\nu(A_4)=4=\mu(A_4)`$. The tool is a simple lemma on equivariant maps $`X^2\to X^2`$ together with an exhaustive search for one action of degree $`10`$.

## The question

A solution of the braid equation is a map $`R:X\times X\to X\times X`$ with $`R_{12}R_{23}R_{12}=R_{23}R_{12}R_{23}`$; $`\operatorname{Aut}(X,R)`$ is the group of bijections $`\sigma`$ of $`X`$ with $`(\sigma\times\sigma)R=R(\sigma\times\sigma)`$. Every group occurs as such an automorphism group \[1, 2\].

<div class="conjecture">

**Conjecture 1** (open problem, \[2, Remark 3.4\]). For a finite group $`G`$, find the smallest set on which $`G`$ is the automorphism group of a solution of the braid equation.

</div>

Since $`\operatorname{Aut}(X,R)\le\operatorname{Sym}(X)`$, $`\nu(G)\ge\mu(G)`$ \[2, Remark 3.4\].

## A lemma

<div class="lemma">

**Lemma 2**. *Let $`G\le K\le\operatorname{Sym}(X)`$, $`X`$ finite. Assume that $`G`$ and $`K`$ have the same orbits on $`X\times X`$ and that for every $`p=(x,y)\in X^2`$ the stabilisers $`G_p`$ and $`K_p`$ fix the same points of $`X`$. Then every $`G`$-equivariant map $`R:X^2\to X^2`$ is $`K`$-equivariant. In particular no solution $`R`$ on $`X`$ has $`\operatorname{Aut}(X,R)=G`$ when $`G\ne K`$.*

</div>

<div class="proof">

*Proof.* Let $`k\in K`$, $`p\in X^2`$. There is $`g\in G`$ with $`kp=gp`$, so $`h=g^{-1}k\in K_p`$. As $`R`$ is $`G`$-equivariant, $`G_p`$ fixes $`R(p)`$, so both coordinates of $`R(p)`$ are fixed by $`G_p`$, hence by $`K_p`$; thus $`hR(p)=R(p)`$ and $`R(kp)=R(gp)=gR(p)=g\,hR(p)=kR(p)`$. If $`\operatorname{Aut}(X,R)=G`$ then $`R`$ is $`G`$-equivariant, hence $`K\le\operatorname{Aut}(X,R)=G`$. ◻

</div>

## Alternating groups

<div class="theorem">

**Theorem 3**. *For $`n\ge5`$, $`\nu(A_n)\ge n+1>\mu(A_n)=n`$.*

</div>

<div class="proof">

*Proof.* A faithful action of $`A_n`$ on fewer than $`n`$ points is impossible ($`(n-1)!<n!/2`$), and on $`n`$ points its image is the unique subgroup of index $`2`$ of $`\operatorname{Sym}(X)`$, the natural $`A_n`$. Take $`G=A_n`$, $`K=S_n`$ in the natural action. $`A_n`$ is $`2`$-transitive, so the orbits on $`X^2`$ (diagonal and off-diagonal) agree. The stabiliser of $`(x,x)`$ is $`A_{n-1}`$ resp. $`S_{n-1}`$, both fixing only $`x`$; the stabiliser of $`(x,y)`$, $`x\ne y`$, is $`A_{n-2}`$ resp. $`S_{n-2}`$, and $`A_{n-2}`$ fixes no point of a set with $`n-2\ge3`$ elements. The lemma applies. ◻

</div>

<div class="theorem">

**Theorem 4**. *$`\nu(A_5)\ge11`$.*

</div>

<div class="proof">

*Proof.* The transitive actions of $`A_5`$ of degree at most $`10`$ have degrees $`1,5,6,10`$, with point stabilisers $`A_5,A_4,D_{10},S_3`$, each unique up to conjugacy. So a faithful action of degree $`\le10`$ is one of: natural $`+`$ $`k`$ fixed points ($`k\le5`$); $`\mathrm{PSL}(2,5)`$ on the projective line $`+`$ $`k`$ fixed points ($`k\le4`$); two copies of the natural action; the action on $`2`$-subsets of $`\{0,\dots,4\}`$. For the first three families the lemma applies with $`K=S_5`$, resp. $`K=\mathrm{PGL}(2,5)`$, resp. $`S_5`$ acting diagonally (checked by `code/lemma.py`; for the first family it also follows by the argument above). For the action on $`2`$-subsets there are exactly $`400`$ equivariant maps $`X^2\to X^2`$; $`6`$ satisfy the braid equation and their automorphism groups have orders $`120`$ (two) and $`10!`$ (four), by exhaustive computation (`code/deg10.py`). None equals $`A_5`$. ◻

</div>

The lemma also applies to the degree-$`11`$ action natural $`\oplus`$ $`\mathrm{PSL}(2,5)`$ with $`K=S_5`$; the other degree-$`11`$ actions were not examined.

## A case where the bound is attained

For $`A_4`$ in its natural action the stabiliser of an off-diagonal pair is trivial. Among the $`16`$ equivariant maps, $`8`$ are braid solutions and $`4`$ of them have automorphism group exactly $`A_4`$ (`code/equiv.py`). So $`\nu(A_4)=4`$.

## Limits

The exact value of $`\nu(A_5)`$ is not determined; an upper bound follows from \[2, Theorem 3.1\] but is far from $`11`$.

## References

\[1\]  
G. Militaru, Every group is the automorphism group of a set-theoretic solution of the Yang–Baxter equation, arXiv:2610.39228 (2026).

\[2\]  
G. Militaru, Centralizers of maps as automorphism groups of Yang–Baxter solutions, arXiv:2611.03380 (2026).
