# Graphs whose only radius certificate is the whole vertex set

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Dragan, Ducoffe, Habib and Viennot asked for a characterization of the graphs whose only radius certificate is the whole vertex set. We show that these are exactly the connected graphs in which every vertex has exactly one vertex at distance $`\operatorname{diam}(G)`$ (such graphs are self-centered and are known as diametrical graphs). In particular they have even order, and the map sending a vertex to its unique eccentric vertex is a fixed-point-free involution. An exhaustive check over all connected labelled graphs with at most $`8`$ vertices agrees.

## The question

Let $`G=(V,E)`$ be connected with radius $`r`$. For $`u\in V`$ let $`\bar B(u)=\{x:d(u,x)\ge r\}`$ (the coball). A radius certificate is a set $`L\subseteq V`$ meeting every coball \[1\]. The paper notes that even cycles and antipodal graphs have $`V`$ as their only radius certificate, and states: “The characterization of all graphs such that their only radius certificate equals the whole set of nodes remains open.”

(Odd cycles do not qualify: in $`C_{2k+1}`$ every coball has two vertices.)

## The characterization

<div class="theorem">

**Theorem 1**. *For a connected graph $`G`$ on at least two vertices the following are equivalent.*

1.  *$`V`$ is the only radius certificate of $`G`$.*

2.  *Every coball is a single vertex.*

3.  *Every vertex has exactly one vertex at distance $`\operatorname{diam}(G)`$.*

*In this case $`G`$ is self-centered, $`|V|`$ is even, and the eccentric-vertex map $`\varphi`$ is a fixed-point-free involution.*

</div>

<div class="proof">

*Proof.* (1)$`\Rightarrow`$(2). Certificates are closed upwards, so $`V`$ is the only one iff no $`V\setminus\{v\}`$ is a certificate, i.e. iff for each $`v`$ some coball equals $`\{v\}`$. Choose such $`u_v`$; since coballs are nonempty and $`v\mapsto u_v`$ is injective ($`\bar B(u_v)=\{v\}`$ determines $`v`$), it is a bijection of $`V`$. So every coball is a singleton.

(2)$`\Rightarrow`$(3). Write $`\bar B(u)=\{\varphi(u)\}`$, so $`e(u)=d(u,\varphi(u))\ge r`$. If $`e(u)>r`$, the vertex at distance $`r`$ from $`u`$ on a geodesic from $`u`$ to $`\varphi(u)`$ is a second element of $`\bar B(u)`$; hence $`e(u)=r`$ for all $`u`$, $`G`$ is self-centered, and $`\varphi(u)`$ is the unique vertex at distance $`r=\operatorname{diam}(G)`$ from $`u`$.

(3)$`\Rightarrow`$(1). Under (3) every vertex has eccentricity $`\operatorname{diam}(G)`$, so $`r=\operatorname{diam}(G)`$ and $`\bar B(u)=\{\varphi(u)\}`$. Since $`d(\varphi(u),u)=r`$, $`u\in\bar B(\varphi(u))`$, so $`\varphi(\varphi(u))=u`$; $`\varphi`$ is a bijection and every $`v=\varphi(\varphi(v))`$ is a singleton coball. Thus $`V\setminus\{v\}`$ misses $`\bar B(\varphi(v))`$ for every $`v`$, and $`V`$ is the only certificate.

Finally $`\varphi`$ has no fixed point ($`r\ge1`$), so $`|V|`$ is even. ◻

</div>

Examples: even cycles, hypercubes, $`K_2`$, cocktail-party graphs $`K_{2,2,\dots,2}`$, antipodal graphs.

## Check

`code/eq.c` enumerates all connected labelled graphs with at most $`8`$ vertices and compares condition (1), tested directly through coballs, with condition (3): they agree on all $`2+\dots+251\,548\,592`$ graphs; $`3`$, $`75`$ and $`3465`$ labelled graphs qualify for $`n=4,6,8`$, and none for odd $`n`$.

## References

\[1\]  
F. F. Dragan, G. Ducoffe, M. Habib, L. Viennot, Certificates in P and subquadratic-time computation of radius, diameter, and all eccentricities in graphs, arXiv:1803.04660.
