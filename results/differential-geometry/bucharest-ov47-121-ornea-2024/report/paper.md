# Complex parallelizable manifolds and strict LCK

**Pomirleanu Vlad-Andrei**

Bucharest report 433 · 25 December 2026 · Proposed proof

**Abstract.** A global holomorphic frame gives a compact complex manifold a balanced metric. A result on the incompatibility of balanced and strictly locally conformally Kähler metrics then rules out the proposed geometry. The report states the dimension and strictness assumptions explicitly.

## Question and argument

**Claim.** In [Question 47.121](https://arxiv.org/abs/2208.07188) no compact complex parallelizable manifold of dimension $n\ge2$ supports strict LCK, hence none supports LCK with potential in the book's sense.

**Proof.** Choose a holomorphic coframe $\alpha_1,\ldots,\alpha_n$. Every holomorphic $(n-1)$-form $\beta$ is closed: $\partial\beta=c\Omega$ for $\Omega=\alpha_1\wedge\cdots\wedge\alpha_n$ and a constant $c$ by compactness, and integrating $d(\beta\wedge\bar\Omega)$ forces $c=0$. Consequently the metric for which this coframe is unitary is balanced, since its $(n-1)$st power is a sum of products of these closed forms and their conjugates. By [Gentili–Otiman, Theorem 1.1 and the ensuing strongly Gauduchon obstruction](https://arxiv.org/abs/2612.03955), a compact strictly LCK manifold cannot have a balanced metric. This addresses the general strict question beyond the potential case in the previous note.

An LCK metric with potential cannot have trivial weight character: its positive strictly plurisubharmonic potential would descend to a compact manifold. If globally conformal metrics count as LCK, the possible parallelizable manifolds are precisely complex tori. Indeed on a compact Kähler manifold all holomorphic one-forms are closed. The dual holomorphic frame then commutes, integrates by compactness to a transitive $\mathbb C^n$ action, and its stabilizer is a cocompact discrete subgroup. Conversely a torus has a flat Kähler metric. The strict result relies on the cited preprint.

## Sources and evidence

[Original question](https://arxiv.org/abs/2208.07188) · [Problem statement](../problem.md) · [Earlier material](../paper.pdf)
