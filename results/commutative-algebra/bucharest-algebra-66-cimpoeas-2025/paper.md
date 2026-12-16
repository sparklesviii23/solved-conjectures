# The Stanley length of three-generated monomial complete intersections with generators of degree at most 5

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Cimpoeaş conjectured that a monomial complete intersection $`I=(u_1,u_2,u_3)`$ with $`\deg u_i=d_i`$, $`d_1\le d_2\le d_3`$, has Stanley length $`\mathrm{slength}(I)=\min\{d_1+d_1d_2,\,d_1+d_2+d_3\}+1`$, and proved the upper bound. We prove the conjecture for all degrees with $`d_3\le5`$. The lower bound comes from linear programming duality: for each case we give an explicit rational weight function on the squarefree monomials of the ideal whose sum over every interval is at most $`1`$ and whose total is the conjectured value. The certificates are verified in exact arithmetic.

## Statement

For a squarefree monomial ideal $`I\subset K[x_1,\dots,x_n]`$ let $`P_I=\{F\subseteq[n]:x_F\in I\}`$. The Stanley length of $`I`$ is the least number $`r`$ of intervals $`[F_i,G_i]`$ in a partition $`P_I=\bigsqcup_{i=1}^r[F_i,G_i]`$ \[1, Section 3\].

<div class="conjecture">

**Conjecture 1** (\[1, Remark 3.12\]). If $`I=(u_1,u_2,u_3)`$ is a monomial complete intersection with $`d_i=\deg u_i`$, $`d_1\le d_2\le d_3`$, then $`\mathrm{slength}(I)=\min\{d_1+d_1d_2,d_1+d_2+d_3\}+1`$.

</div>

The inequality $`\le`$ is \[1, Theorem 2.21, Proposition 2.22\]. By polarization \[1, Theorem 2.14\] and \[1, Proposition 2.5\], for the inequality $`\ge`$ it suffices to treat $`I=(x_{B_1},x_{B_2},x_{B_3})`$, where $`B_1,B_2,B_3`$ are disjoint blocks of sizes $`d_1,d_2,d_3`$ with union $`[n]`$ \[1, Remark 3.12\]. The case $`d_1=1`$ is proved in \[1, Remark 3.12\] via Lemma 2.20.

## Linear programming lower bound

<div id="lem:lp" class="lemma">

**Lemma 2**. *Let $`w:P_I\to\mathbb Q`$ satisfy $`\sum_{S\in[F,G]}w(S)\le1`$ for every interval $`[F,G]\subseteq P_I`$. Then $`\mathrm{slength}(I)\ge\sum_{S\in P_I}w(S)`$.*

</div>

<div class="proof">

*Proof.* For a partition into $`r`$ intervals, $`\sum_{S\in P_I}w(S)=\sum_i\sum_{S\in[F_i,G_i]}w(S)\le r`$. ◻

</div>

Since $`P_I`$ is an up-set, $`[F,G]\subseteq P_I`$ if and only if $`F\in P_I`$. The group of permutations preserving each block acts on $`P_I`$; averaging an optimal $`w`$ over it, we may take $`w(S)`$ to depend only on the type $`s=(|S\cap B_1|,|S\cap B_2|,|S\cap B_3|)`$. An interval from a set of type $`f`$ to a set of type $`g\ge f`$ contains $`\prod_i\binom{g_i-f_i}{s_i-f_i}`$ sets of type $`s`$. So the best such bound is the value of the linear program
``` math
\max\sum_s\Big(\prod_i\binom{d_i}{s_i}\Big)w_s\quad\text{s.t.}\quad\sum_{f\le s\le g}\prod_i\binom{g_i-f_i}{s_i-f_i}w_s\le1\ \text{ for all types } f\le g,\ f\in P_I,
```
over types $`s`$ with $`s_i=d_i`$ for some $`i`$.

## Result

<div class="theorem">

**Theorem 3**. *The conjecture holds for all $`1\le d_1\le d_2\le d_3\le5`$.*

</div>

<div class="proof">

*Proof.* The case $`d_1=1`$ is in \[1\]. For each of the twenty triples with $`2\le d_1\le d_2\le d_3\le5`$, the script `code/lp2.py` solves the linear program above by the simplex method in exact rational arithmetic, extracts the optimal weights $`w_s`$, checks all constraints exactly, and checks that the objective equals $`\min\{d_1+d_1d_2,n\}+1`$. By Lemma <a href="#lem:lp" data-reference-type="ref" data-reference="lem:lp">2</a> this is a lower bound for $`\mathrm{slength}(I)`$, and it equals the upper bound of \[1\]. ◻

</div>

<div class="center">

|                   |     |     |     |     |     |     |     |     |     |     |
|:------------------|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| $`(d_1,d_2,d_3)`$ | 222 | 223 | 224 | 233 | 234 | 244 | 333 | 334 | 344 | 444 |
| value             |  7  |  7  |  7  |  9  |  9  | 11  | 10  | 11  | 12  | 13  |
| $`(d_1,d_2,d_3)`$ | 225 | 235 | 245 | 255 | 335 | 345 | 355 | 445 | 455 | 555 |
| value             |  7  |  9  | 11  | 13  | 12  | 13  | 14  | 14  | 15  | 16  |

</div>

The logs are `code/lpall.log`, `code/lp5.log` and `code/certs.txt`. For example, for $`(2,2,2)`$ an optimal certificate is $`w_s=1`$ for $`s\in\{(1,1,2),(1,2,1),(2,1,1),(2,2,2)\}`$, $`w_s=-1`$ for $`s\in\{(1,2,2),(2,1,2),(2,2,1)\}`$, and $`0`$ otherwise; its total is $`3\cdot4-3\cdot2+1=7`$. For larger triples the certificates have fractional entries; they are printed by `code/lp2.py`. An independent exhaustive search over interval partitions (`code/sl.c`) confirms the exact values $`7,7,7`$ for $`(2,2,2),(2,2,3),(2,2,4)`$.

## Limits

We have no general formula for the certificate, so the conjecture stays open for $`d_3\ge6`$. The linear programming bound equals the conjectured value in every case computed.

## References

\[1\]  
M. Cimpoeaş, *On the Stanley length of monomial ideals*, arXiv:2507.17935.
