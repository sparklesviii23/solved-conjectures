# Beck and Deligeorgaki, Conjecture 4.5 - Dissonant canon permutations

Let $m,n$ be positive integers. Start with the grid $[m]\times[n]$. Keep all vertical covers and every horizontal cover in row $m$. Delete any subset of the horizontal covers in rows $1$ through $m-1$. Take the transitive closure to obtain the poset $Q$.

For each permutation $\sigma$ of $[n]$, give cell $(i,j)$ label $i+m(\sigma(j)-1)$. Read the labels in each linear extension to get a word $w$. Let $\operatorname{des}(w)$ count adjacent decreases. Sum $x^{\operatorname{des}(w)}$ over the extensions and then over all $\sigma$. Call the result $C_Q(x)$.

Put $d=m(n-1)$. Does every such polynomial have the expansion

$$
 C_Q(x)=\sum_{r=0}^{\lfloor d/2\rfloor}\gamma_r x^r(1+x)^{d-2r}
$$

with all $\gamma_r\ge0$?

The question appears in Matthias Beck and Danai Deligeorgaki, [Canon permutation posets](https://arxiv.org/abs/2410.03245v3), Section 4, Conjecture 4.5, page 13. See also Danai Deligeorgaki, [Combinatorics and Algebraic Statistics through Polyhedra](https://diva-portal.org/smash/get/diva2%3A1961783/FULLTEXT01.pdf), Section 2.3 and Paper Γ′.
