# The proportion of leaves in the numerical semigroup tree up to genus 47

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Chappelon, Ramírez Alfonsín and Stamate asked whether $`\ell(g)/n(g)`$ converges, and whether the limit is less than $`1/2`$. We compute $`\ell(g)`$ and $`n(g)`$ for all $`g\le47`$. The ratio increases monotonically from $`0.3768`$ at $`g=30`$ to $`0.3806`$ at $`g=47`$, with decreasing increments. This is evidence, not a proof.

## Definitions

For a numerical semigroup $`\Lambda`$, $`g(\Lambda)`$ is the genus, $`F(\Lambda)`$ the Frobenius number, and the type $`t(\Lambda)`$ is the number of pseudo-Frobenius numbers $`x\notin\Lambda`$ with $`x+\ell\in\Lambda`$ for all $`\ell\in\Lambda\setminus\{0\}`$. $`n(g,t)`$ is the number of semigroups of genus $`g`$ and type $`t`$; a *leaf* of the semigroup tree is a semigroup with no minimal generator larger than $`F`$; $`\ell(g)`$ is the number of leaves of genus $`g`$ \[1\].

<div class="conjecture">

**Conjecture 1** (\[1, Problem 4.6\]). Does $`\lim_{g\to\infty}\ell(g)/n(g)`$ exist? Is it strictly less than $`1/2`$?

</div>

## Data

<div class="center">

| $`g`$ |    $`n(g)`$ | $`\ell(g)`$ | $`\ell(g)/n(g)`$ |
|------:|------------:|------------:|:-----------------|
|    30 |     5646773 |     2127773 | 0.376812         |
|    35 |    66687201 |    25246855 | 0.378586         |
|    40 |   774614284 |   294097065 | 0.379669         |
|    44 |  5460401576 |  2076305161 | 0.380248         |
|    45 |  8888486816 |  3380861669 | 0.380364         |
|    46 | 14463633648 |  5503012773 | 0.380472         |
|    47 | 23527845502 |  8954062912 | 0.380573         |

</div>

The increments of the ratio from $`g`$ to $`g+1`$ decrease from about $`4\cdot10^{-4}`$ at $`g=30`$ to about $`10^{-4}`$ at $`g=46`$. The full table is in `code/agg47.log`.

## Computation

The program `code/ns.c` walks the semigroup tree $`\mathcal T`$ (children of $`\Lambda`$ are $`\Lambda\setminus\{x\}`$ for minimal generators $`x>F(\Lambda)`$) and keeps, for each node, the gap set as a bit mask and the numbers of decompositions $`x=y+z`$, $`y\le z`$, $`y,z\in\Lambda`$; $`x`$ is a minimal generator if and only if this number is $`1`$. The type is the number of gaps $`x`$ with $`x+a\in\Lambda`$ for every minimal generator $`a\le F`$. Work is split over $`8`$ processes (`code/run.sh`); `code/agg.py` adds the outputs (`code/out/`) and checks the statements (`code/agg47.log`). Checks: the totals $`n(g)`$ agree with the known values (for example $`n(30)=5{,}646{,}773`$); for $`g\le12`$ the counts $`n(g,t)`$ agree with an independent Python enumeration that computes pseudo-Frobenius numbers from the definition; and the values agree with Table 1 of \[1\]. The full run to genus $`47`$ visits about $`6\cdot10^{10}`$ semigroups and took $`32`$ minutes on $`8`$ cores.

## References

\[1\]  
J. Chappelon, J. L. Ramírez Alfonsín and D. I. Stamate, *Numerical semigroup tree: type-representation*, arXiv:2507.15006.
