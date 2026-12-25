# From the uniformizing cone to the actual suspension

**Pomirleanu Vlad-Andrei**

Bucharest report 444 · 25 December 2026 · Proposed proof

**Abstract.** A description on a covering cone need not automatically hold on the quotient. Following the deck transformation through the projection shows how the construction descends to the specified suspension.

## Question and argument

**Claim.** [Question 47.81](https://arxiv.org/abs/2208.07188) has an affirmative answer for nonnegative Chern bisectional curvature, assuming [Li's results](https://arxiv.org/abs/2609.25880). The all-pairs Levi-Civita version has no examples, by the mixed directions in row 443.

**Proof.** By Li, Corollary 3.4 and §3, the universal Vaisman metric is a product $\mathbb R\times S$ with $S$ a complete simply connected Sasaki link. Equation (3.6) implies nonnegative transverse bisectional curvature and transverse holomorphic sectional curvature bounded below by two. The link is compact by Corollary A.4. Crucially, §3.1 applies the irregular branch of Theorem 2.5 to this actual link, giving a weighted sphere with cone biholomorphic to punctured affine space if the link is irregular.

Every deck transformation preserves the lifted parallel Lee form, its dual, and the complex structure. It thus acts as $(t,x)\mapsto(t+a,\phi x)$ with $\phi$ Sasakian. Only finitely many elements have bounded $|a|\le B$ by proper discontinuity on the compact slab $[-B-1,B+1]\times S$. Hence the translation image is discrete with finite kernel $K$, and cocompactness forces it to be $a_0\mathbb Z$ for some $a_0>0$. If the link were irregular, the inverse of a lift of the positive generator would be a contracting cone homothety of punctured affine space. In the weighted-sphere description the cone apex is zero, so this extends across the origin and contracts every compact set to zero under iteration. The corresponding cyclic quotient is a finite Hopf cover. To obtain a normal cyclic subgroup one may take its finite-index core. This contradicts the hypothesis.

Thus $S$ is quasi-regular. The finite normal kernel acts freely on it. The quotient $S/K$ is Sasakian, remains quasi-regular since closed Reeb orbits project to closed orbits, and has the same local transverse curvature. A lift of $a_0$ induces a Sasakian automorphism of $S/K$, and the original $M$ is its suspension of period $a_0$. This last quotient and descent step is needed because a statement only about the biholomorphism type of the universal cover would not identify the suspension downstairs.

## Sources and evidence

[Original question](https://arxiv.org/abs/2208.07188) · [Problem statement](../problem.md) · [Earlier material](../README.md)
