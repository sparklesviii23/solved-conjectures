# Unimodality of $`n(g,t)`$ in the type: a check up to genus 47

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Chappelon, Ramírez Alfonsín and Stamate conjectured that for each $`g`$ the sequence $`n(g,1),\dots,n(g,g)`$ is unimodal, and verified it for $`g\le33`$. We verify it for all $`g\le47`$ by an enumeration of all $`6\cdot10^{10}`$ numerical semigroups of genus at most $`47`$. No proof is given.

## Definitions

For a numerical semigroup $`\Lambda`$, $`g(\Lambda)`$ is the genus, $`F(\Lambda)`$ the Frobenius number, and the type $`t(\Lambda)`$ is the number of pseudo-Frobenius numbers $`x\notin\Lambda`$ with $`x+\ell\in\Lambda`$ for all $`\ell\in\Lambda\setminus\{0\}`$. $`n(g,t)`$ is the number of semigroups of genus $`g`$ and type $`t`$; a *leaf* of the semigroup tree is a semigroup with no minimal generator larger than $`F`$; $`\ell(g)`$ is the number of leaves of genus $`g`$ \[1\].

<div class="conjecture">

**Conjecture 1** (\[1, Conjecture 4.2\]). For each $`g\ge1`$ the sequence $`n(g,1),\dots,n(g,g)`$ is unimodal.

</div>

<div class="proposition">

**Proposition 2**. *The sequence is unimodal for every $`g\le47`$.*

</div>

## Computation

The program `code/ns.c` walks the semigroup tree $`\mathcal T`$ (children of $`\Lambda`$ are $`\Lambda\setminus\{x\}`$ for minimal generators $`x>F(\Lambda)`$) and keeps, for each node, the gap set as a bit mask and the numbers of decompositions $`x=y+z`$, $`y\le z`$, $`y,z\in\Lambda`$; $`x`$ is a minimal generator if and only if this number is $`1`$. The type is the number of gaps $`x`$ with $`x+a\in\Lambda`$ for every minimal generator $`a\le F`$. Work is split over $`8`$ processes (`code/run.sh`); `code/agg.py` adds the outputs (`code/out/`) and checks the statements (`code/agg47.log`). Checks: the totals $`n(g)`$ agree with the known values (for example $`n(30)=5{,}646{,}773`$); for $`g\le12`$ the counts $`n(g,t)`$ agree with an independent Python enumeration that computes pseudo-Frobenius numbers from the definition; and the values agree with Table 1 of \[1\]. The full run to genus $`47`$ visits about $`6\cdot10^{10}`$ semigroups and took $`32`$ minutes on $`8`$ cores.

## References

\[1\]  
J. Chappelon, J. L. Ramírez Alfonsín and D. I. Stamate, *Numerical semigroup tree: type-representation*, arXiv:2507.15006.
