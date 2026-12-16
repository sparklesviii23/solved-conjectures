# Every equi-reliable hypersurface of the bridge network contains infinitely many lines

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Hassan, Udrişte and Balan asked how many straight lines lie on each level hypersurface $`\{F=c\}`$ of the reliability polynomial $`F`$ of the five-edge bridge network. We show that every level hypersurface contains a family of affine planes, so it contains infinitely many lines; the family of lines has dimension at least $`3`$. For $`0<c\le1`$ infinitely many of these lines meet the probability cube $`[0,1]^5`$ in segments. We do not determine the full variety of lines.

## Question

Let
``` math
F(R)=R_1R_4+R_2R_5+R_2R_3R_4-R_1R_2R_3R_4-R_1R_2R_4R_5-R_2R_3R_4R_5+R_1R_2R_3R_4R_5
```
\[1, (4.2)\].

<div class="conjecture">

**Conjecture 1** (\[1, Section 4.5\]). How many straight lines are included in each equi-reliable hypersurface $`\{F=c\}`$?

</div>

## Answer

<div class="proposition">

**Proposition 2**. *For every real $`c`$ and every $`a\ne0`$, the affine plane $`P_a=\{R_2=a,\ R_4=0,\ R_5=c/a\}`$ (with $`R_1,R_3`$ free) lies in $`\{F=c\}`$. The planes $`P_a`$ are pairwise disjoint. So $`\{F=c\}`$ contains a $`3`$-parameter family of lines.*

</div>

<div class="proof">

*Proof.* Every monomial of $`F`$ except $`R_2R_5`$ contains $`R_4`$. So on $`R_4=0`$ we have $`F=R_2R_5`$, which equals $`c`$ on $`P_a`$. Each plane contains a $`2`$-parameter family of lines, and distinct $`a`$ give disjoint planes. ◻

</div>

By the symmetry of the formula, $`R_2=0`$ gives $`F=R_1R_4`$ and the planes $`\{R_1=a,R_2=0,R_4=c/a\}`$. For $`c=0`$ one may take $`a`$ arbitrary in the first family with $`R_5=0`$; the linear varieties listed in \[1\] are of this kind. For $`0<c\le1`$ and $`c\le a\le1`$ we have $`c/a\in[c,1]`$, so $`P_a\cap[0,1]^5`$ is a unit square, and infinitely many lines meet the cube in segments. The script `code/check_lines.py` checks $`F=c`$ on random points of these planes in exact rational arithmetic.

## References

\[1\]  
Z. A. H. Hassan, C. Udrişte and V. Balan, *Geometric properties of reliability polynomials*, arXiv:1507.02122.
