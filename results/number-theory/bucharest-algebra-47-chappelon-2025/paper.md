# Conjecture 4.3 of Chappelon, Ramírez Alfonsín and Stamate fails at $`t=g`$; the remaining range holds up to genus 46

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Chappelon, Ramírez Alfonsín and Stamate conjectured that $`n(g,t)<n(g+1,t)`$ for all $`2\le t\le g`$. For $`t=g`$ this is false for every $`g\ge2`$: $`n(g,g)=n(g+1,g)=1`$. In the range $`2\le t\le g-1`$ the inequality holds for all $`g\le46`$ by an enumeration of all numerical semigroups of genus at most $`47`$; the source checked $`g\le32`$.

## Definitions

For a numerical semigroup $`\Lambda`$, $`g(\Lambda)`$ is the genus, $`F(\Lambda)`$ the Frobenius number, and the type $`t(\Lambda)`$ is the number of pseudo-Frobenius numbers $`x\notin\Lambda`$ with $`x+\ell\in\Lambda`$ for all $`\ell\in\Lambda\setminus\{0\}`$. $`n(g,t)`$ is the number of semigroups of genus $`g`$ and type $`t`$; a *leaf* of the semigroup tree is a semigroup with no minimal generator larger than $`F`$; $`\ell(g)`$ is the number of leaves of genus $`g`$ \[1\].

<div class="conjecture">

**Conjecture 1** (\[1, Conjecture 4.3\]). For each $`2\le t\le g`$, $`n(g,t)<n(g+1,t)`$.

</div>

## The case $`t=g`$

<div class="proposition">

**Proposition 2**. *For every $`g\ge2`$, $`n(g,g)=1`$ and $`n(g+1,g)=1`$. So the conjecture fails for $`t=g`$.*

</div>

<div class="proof">

*Proof.* By \[1, Proposition 2.2\], $`t(\Lambda)=g(\Lambda)`$ only for $`\Lambda=\langle c,c+1,\dots,2c-1\rangle`$, so $`n(g,g)=1`$. The value $`n(g+1,g)=n(g+1,(g+1)-1)=1`$ is the first column of \[1, Table 1\] (valid for $`g+1\ge2`$), and it is confirmed by the enumeration below for $`g+1\le47`$. For the smallest case no table is needed: the semigroups of genus $`3`$ are $`\langle4,5,6,7\rangle`$, $`\langle3,5,7\rangle`$, $`\langle3,4\rangle`$, $`\langle2,7\rangle`$, of types $`3,2,1,1`$, so $`n(3,2)=1=n(2,2)`$ (only $`\langle3,4,5\rangle`$ has genus $`2`$ and type $`2`$). ◻

</div>

The intended statement is probably $`2\le t\le g-1`$.

<div class="proposition">

**Proposition 3**. *$`n(g,t)<n(g+1,t)`$ for all $`2\le t\le g-1`$ and $`g\le46`$.*

</div>

## Computation

The program `code/ns.c` walks the semigroup tree $`\mathcal T`$ (children of $`\Lambda`$ are $`\Lambda\setminus\{x\}`$ for minimal generators $`x>F(\Lambda)`$) and keeps, for each node, the gap set as a bit mask and the numbers of decompositions $`x=y+z`$, $`y\le z`$, $`y,z\in\Lambda`$; $`x`$ is a minimal generator if and only if this number is $`1`$. The type is the number of gaps $`x`$ with $`x+a\in\Lambda`$ for every minimal generator $`a\le F`$. Work is split over $`8`$ processes (`code/run.sh`); `code/agg.py` adds the outputs (`code/out/`) and checks the statements (`code/agg47.log`). Checks: the totals $`n(g)`$ agree with the known values (for example $`n(30)=5{,}646{,}773`$); for $`g\le12`$ the counts $`n(g,t)`$ agree with an independent Python enumeration that computes pseudo-Frobenius numbers from the definition; and the values agree with Table 1 of \[1\]. The full run to genus $`47`$ visits about $`6\cdot10^{10}`$ semigroups and took $`32`$ minutes on $`8`$ cores.

## References

\[1\]  
J. Chappelon, J. L. Ramírez Alfonsín and D. I. Stamate, *Numerical semigroup tree: type-representation*, arXiv:2507.15006.
