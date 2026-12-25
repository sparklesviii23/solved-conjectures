**Earlier working note. The current report supersedes this material.**

# 540 — Infinitely many distinct lattices violating part (3)


Conjecture 6.2 asks in part (1) for $\operatorname{spdim}_I L\le\operatorname{pdim}_I L$ and in part (3) for $\operatorname{spdim}_I L\le\operatorname{spdim}_Q L-1$. The archive already disproved (3). Here is a way to turn its ten-variable example into infinitely many pairwise nonisomorphic counterexamples, all attaining equality in (1). Part (1) in general is still unresolved here.

Write $I$ as the product of the squarefree Veronese ideals of degrees $2,2,3$ on disjoint blocks of sizes $3,3,4$ in ten variables. The ideal has $36$ minimal generators. Its Stanley depth is seven. All squarefree multiples have size at least seven. If the partition tops had size at least eight, the alternating face count would be at least $-10$, since only singletons contribute and the negative singletons could only have size nine. Instead the alternating count is $(3-1)^2(-4+1)=-12$. For the quotient the complementary count is $12$ and tops are at most eight. If they were all eight, achieving the count would require twelve singleton intervals on the twelve possible eight-element tops, leaving no interval for the empty set. A depth-seven partition is verified below from the archived certificate. The ordinary depth of $I$ is seven, since each factor on $a$ variables has depth $a-1$ (its quotient is the Stanley–Reisner ring of the $(a-3)$-skeleton of a simplex, Cohen–Macaulay of dimension $a-2$), and tensoring minimal free resolutions over the field adds projective dimensions.

**Extension.** For a squarefree $I\subseteq S=K[x_1,\ldots,x_n]$ of this form or obtained by repetition, let $P=x_1\cdots x_n$ and $J=yI+(P)$ in $S[y]$. All original generators are proper divisors of $P$, so the number of atoms increases by one. On supports containing $y$, ideal membership is the former membership in $I$. On supports avoiding $y$, the only member of $J$ is the full old support. Thus a partition for $I$ lifts by adding $y$ to both ends and appending that singleton. On the quotient side lift the old partition likewise and append a partition of the old proper subsets by first missing element, with tops of size $n-1$. Restricting any partition to supports containing $y$ and deleting $y$ gives the respective old partition while reducing tops by one. Hence both Stanley depths increase by exactly one, inductively remaining $n-3$ in $n$ variables.

The same happens for ordinary ideal depth. Indeed $yI\cap(P)=(yP)$ since $P\in I$. Resolve $J$ by the mapping cone for $(yP)\to yI\oplus(P)$, using a minimal resolution of $I$ extended to $S[y]$. The cone is minimal since the additional entries are $y$ and $P/u$ for a proper generator $u$ dividing $P$, up to signs. The projective dimension stays three. Therefore the associated lcm lattices have $\operatorname{spdim}_I=\operatorname{spdim}_Q=\operatorname{pdim}_I=3$ throughout. They are distinct by atom count.

**Independent check of the seed.** Run the following from this directory with `python3 -I`. It returned $944$ faces.

```python
seen=set()
for line in open('j334_Q7.txt'):
    if not line.strip() or line.startswith('#'): continue
    a,b=map(lambda x:int(x,16),line.split())
    assert a&b==a and b<1024 and b.bit_count()>=7
    for z in range(1024):
        if z&a==a and z&b==z:
            assert z not in seen
            seen.add(z)
assert seen=={z for z in range(1024) if (z&7).bit_count()<2 or (z&56).bit_count()<2 or (z&960).bit_count()<3}
print(len(seen))
```

Source: [WAVE2_IMAR-14](https://arxiv.org/abs/1405.3602). The prior comparison uses the archived write-up and the ledger.
