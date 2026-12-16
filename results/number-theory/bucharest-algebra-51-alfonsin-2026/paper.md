# The $`\Delta`$-values of pairs of bases do not determine a pure matroid: an answer to Question 6.1 of Ramírez Alfonsín and Stamate

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Ramírez Alfonsín and Stamate asked whether a (pure) matroid can be identified from the values $`\Delta_{B_1,B_2}`$ for pairs of bases. We show that it cannot, even when the full distribution of the values, separated by $`|B_1\setminus B_2|`$, is known. We give two non-isomorphic connected pure matroids of rank $`3`$ on $`6`$ elements with the same $`\Delta`$-profile. An exhaustive search shows that $`6`$ elements is the smallest size where this happens for connected matroids, and that on $`6`$ elements every such pair contains a non-simple matroid.

## Question

For bases $`B_1,B_2`$ of a matroid $`M`$, $`\Delta^M_{B_1,B_2}`$ is the number of unordered pairs $`\{J_1,J_2\}`$ of bases with $`J_1\uplus J_2=B_1\uplus B_2`$ as multisets. $`M`$ is *$`d`$-pure* if $`\Delta_{B_1,B_2}`$ is constant over pairs with $`|B_1\setminus B_2|=d`$, and *pure* if it is $`d`$-pure for every $`d`$ \[1, Section 6\].

<div class="conjecture">

**Conjecture 1** (\[1, Question 6.1\]). Is it possible to identify a (pure) matroid from the set of values $`\Delta_{B_1,B_2}`$ for some or any pair of bases $`B_1,B_2`$?

</div>

If the function $`(B_1,B_2)\mapsto\Delta_{B_1,B_2}`$ is given together with its domain, the set of bases is known and the question is trivial; so we read it as asking about the values. For the bare set of values the answer is trivially no (for example all rank-$`1`$ matroids with at least two non-loops have only the value $`1`$). We show that even the finest version of the data does not suffice.

## Counterexample

Define the *$`\Delta`$-profile* of $`M`$ as the family of multisets $`\{\!\{\Delta_{B_1,B_2}:|B_1\setminus B_2|=d\}\!\}`$, $`d\ge0`$, over unordered pairs of bases. Let $`E=\{0,\dots,5\}`$ and let $`M_1,M_2`$ be the rank-$`3`$ matroids with bases
``` math
\begin{align*}
\mathcal B(M_1)&=\{012,013,014,015,023,024,035,045,123,124,135,145\},\\
\mathcal B(M_2)&=\{012,013,014,015,023,024,025,123,134,135,234,235\}.
\end{align*}
```

<div class="proposition">

**Proposition 2**. *$`M_1`$ and $`M_2`$ are connected matroids without loops, they are not isomorphic ($`M_1`$ has two parallel pairs, $`\{2,5\}`$ and $`\{3,4\}`$, and $`M_2`$ has one), and both have the $`\Delta`$-profile
``` math
d=0:\ \Delta=1\ (12\text{ pairs});\quad d=1:\ \Delta=1\ (34);\quad d=2:\ \Delta=2\ (28);\quad d=3:\ \Delta=4\ (4).
```
In particular both are pure.*

</div>

<div class="proof">

*Proof.* Direct verification of the basis exchange axiom, of connectivity ($`r(X)+r(E\setminus X)>3`$ for every proper nonempty $`X`$), of the parallel classes, and of all $`\Delta`$-values; see `code/verify.py`. ◻

</div>

<div class="theorem">

**Theorem 3**. *A pure matroid is not determined up to isomorphism by its $`\Delta`$-profile. So the answer to Question 6.1 is negative.*

</div>

## Search

The script `code/delta.py` enumerates all connected matroids on at most $`6`$ elements (by their bases), up to isomorphism, and groups them by $`\Delta`$-profile. There are no coincidences on at most $`5`$ elements. On $`6`$ elements there are three pairs of non-isomorphic connected matroids with equal profiles, all of rank $`3`$ (`code/d6.log`); one pair is the pair above (both pure), and in each pair at least one matroid has a parallel pair. Whether simple matroids are determined by their $`\Delta`$-profile is not settled here. As a check, `code/simple3.py` enumerates all simple rank-$`3`$ matroids (linear spaces) on $`6`$ and $`7`$ points ($`9`$ and $`23`$ isomorphism classes) and finds no two with the same $`\Delta`$-profile.

## References

\[1\]  
J. L. Ramírez Alfonsín and D. I. Stamate, *Matroid minors: $`M(K_4)`$, $`U_{d,2d}`$, $`F_7`$ and $`F_7^*`$*, arXiv:2611.39094.
