# Counterexamples to the leaf type bound of Chappelon, Ramírez Alfonsín and Stamate

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Chappelon, Ramírez Alfonsín and Stamate conjectured that a leaf of the numerical semigroup tree of genus $`g=4q+r`$ has type at most $`2q-1`$, $`2q-1`$, $`2q`$, $`2q+1`$ for $`r=0,1,2,3`$. We give a leaf of genus $`33`$ and type $`16`$, which exceeds the bound $`15`$. An enumeration of all numerical semigroups of genus at most $`47`$ shows that the bound holds for $`g\le32`$ and fails for nine values of $`g`$ in $`[33,46]`$; at $`g=45`$ a leaf has type $`23>g/2`$.

## Definitions

For a numerical semigroup $`\Lambda`$, $`g(\Lambda)`$ is the genus, $`F(\Lambda)`$ the Frobenius number, and the type $`t(\Lambda)`$ is the number of pseudo-Frobenius numbers $`x\notin\Lambda`$ with $`x+\ell\in\Lambda`$ for all $`\ell\in\Lambda\setminus\{0\}`$. $`n(g,t)`$ is the number of semigroups of genus $`g`$ and type $`t`$; a *leaf* of the semigroup tree is a semigroup with no minimal generator larger than $`F`$; $`\ell(g)`$ is the number of leaves of genus $`g`$ \[1\].

<div class="conjecture">

**Conjecture 1** (\[1, Conjecture 4.4\]). Let $`g\ge2`$, $`g=4q+r`$, $`0\le r<4`$. If $`\Lambda`$ of genus $`g`$ is a leaf, then $`t(\Lambda)\le2q-1`$ if $`r\in\{0,1\}`$, $`t(\Lambda)\le2q`$ if $`r=2`$, and $`t(\Lambda)\le2q+1`$ if $`r=3`$.

</div>

## Counterexample

<div class="proposition">

**Proposition 2**. *$`\Lambda=\langle25,26,28,30,31,38,39,\dots,48\rangle`$ has genus $`33`$, Frobenius number $`49`$, type $`16`$, and all its minimal generators are less than $`49`$, so it is a leaf. The conjectured bound for $`g=33=4\cdot8+1`$ is $`15`$. Similarly $`\langle26,27,29,31,32,39,40,\dots,50\rangle`$ is a leaf of genus $`34`$, Frobenius number $`51`$ and type $`17>16`$.*

</div>

The script `code/check_leaf.py` verifies both examples from the definitions, independently of the enumeration.

<div class="theorem">

**Theorem 3**. *Conjecture 4.4 of \[1\] is false.*

</div>

## Computation

The program `code/ns.c` walks the semigroup tree $`\mathcal T`$ (children of $`\Lambda`$ are $`\Lambda\setminus\{x\}`$ for minimal generators $`x>F(\Lambda)`$) and keeps, for each node, the gap set as a bit mask and the numbers of decompositions $`x=y+z`$, $`y\le z`$, $`y,z\in\Lambda`$; $`x`$ is a minimal generator if and only if this number is $`1`$. The type is the number of gaps $`x`$ with $`x+a\in\Lambda`$ for every minimal generator $`a\le F`$. Work is split over $`8`$ processes (`code/run.sh`); `code/agg.py` adds the outputs (`code/out/`) and checks the statements (`code/agg47.log`). Checks: the totals $`n(g)`$ agree with the known values (for example $`n(30)=5{,}646{,}773`$); for $`g\le12`$ the counts $`n(g,t)`$ agree with an independent Python enumeration that computes pseudo-Frobenius numbers from the definition; and the values agree with Table 1 of \[1\]. The full run to genus $`47`$ visits about $`6\cdot10^{10}`$ semigroups and took $`32`$ minutes on $`8`$ cores.

## Maximal type of a leaf

The largest type of a leaf of genus $`g`$ (and the bound of the conjecture) is:

<div class="center">

|          |     |     |     |     |     |     |     |     |     |     |     |     |     |     |
|:--------:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
|  $`g`$   | 34  | 35  | 36  | 37  | 38  | 39  | 40  | 41  | 42  | 43  | 44  | 45  | 46  | 47  |
| max type | 17  | 17  | 17  | 18  | 19  | 19  | 19  | 20  | 21  | 21  | 22  | 23  | 23  | 23  |
|  bound   | 16  | 17  | 17  | 17  | 18  | 19  | 19  | 19  | 20  | 21  | 21  | 21  | 22  | 23  |

</div>

For $`3\le g\le32`$ the bound holds and is attained for every $`g`$ (there is no leaf of genus $`2`$). The failures occur at $`g\in\{33,34,37,38,41,42,44,45,46\}`$. We do not propose a corrected bound.

## References

\[1\]  
J. Chappelon, J. L. Ramírez Alfonsín and D. I. Stamate, *Numerical semigroup tree: type-representation*, arXiv:2507.15006.
