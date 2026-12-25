# Comparison of tangent-cone equations with the interval completion

**Pomirleanu Vlad-Andrei**

Bucharest report 398 · 25 December 2026 · Result from the literature

**Abstract.** Filling every gap between the smallest and largest generators changes the curve attached to a numerical semigroup. A comparison theorem shows that the completed interval needs at least as many defining equations for its tangent cone. The report explains how the theorem applies even when the generators share a common divisor.

## Statement

For **every** additive submonoid $H\subseteq\mathbb N$ with minimal positive generators $m=n_0<\cdots<n_{e-1}=m+w$ and **every** field $K$, let $\widetilde H=\langle m,m+1,\ldots,m+w\rangle$. In the respective minimal polynomial presentations of the tangent cones,
\[
                     \mu(I_H^*)\le\mu(I_{\widetilde H}^*).
\]
This is [Herzog–Stamate, Conjecture 2.4, p. 7](https://arxiv.org/pdf/1308.4644). The source also allows common divisors. A single generator gives zero equations on both sides.

## Proof by a recent theorem

[Keisuke Sato, *Betti numbers of numerical semigroup tangent cones and interval completion*, R02, 14 December 2026](https://mathdb.com/abs/2612.00004), [Theorem 1.1, p. 2](https://mathdb.com/pdf/2612.00004v1#page=2), proves for every **cofinite** numerical semigroup $S$, over every field, the comparison of the total Betti numbers in all homological degrees of the associated graded rings of the completed semigroup rings with those of the interval completion. It explicitly uses each ring's own minimal presentation. Its $i=1$ comparison applies here. Indeed, completing the local semigroup ring leaves each quotient $\mathfrak m^d/\mathfrak m^{d+1}$ unchanged. This follows directly by using as basis the exponents with maximum factorization length exactly $d$. Such exponents are at most $d(m+w)$, so infinite series contribute no new classes. The exact sequence from the ideal to its polynomial ring and quotient identifies $\operatorname{Tor}_1$ of the quotient with the ideal modulo the homogeneous maximal ideal times the ideal, hence gives the minimal number of equations.

Here are the additional steps for noncofinite $H$. Let $c=\gcd(n_0,\ldots,n_{e-1})$. Replacing $H$ by $S=H/c$ preserves every factorization and induces a graded isomorphism of the two tangent cones respecting the variables. The new semigroup is cofinite because its generators generate every residue modulo $m/c$ by nonnegative sums, and one can add arbitrary multiples of $m/c$. For $e\ge2$ the intrinsic width of the completion of $S$ is $v=\min(w/c,m/c-1)$, by the elementary interval description in [Herzog–Stamate, Lemma 2.2](https://arxiv.org/pdf/1308.4644#page=7). For a full interval starting at $b$ with minimal width $1\le u<b$, the count is
\[
 F(b,u)=\binom u2+u\lceil b/u\rceil-b+1,
 \qquad \binom u2+1\le F(b,u)\le\binom{u+1}2.
\]
The end of [the independent proof for 396](https://github.com/sparklesviii23/solved-conjectures/blob/main/results/commutative-algebra/bucharest-algebra-39-herzog-2013/report/paper.md) gives a derivation by counting degree-two offsets and the first vanishing degree. Sato therefore gives $\mu(I_H^*)\le F(m/c,v)$. If $c=1$ this is the desired bound. If $c>1$ and $w<m$, then $v\le w-1$, giving $\mu(I_H^*)\le\binom w2<F(m,w)$. If $w\ge m$, then $\mu(I_H^*)\le\binom{m/c}2\le\binom m2=F(m,m-1)$. This completes all cases.

## Evidence and limits

The previous [interior-gap argument](background-398-research.md) depended on quadratic connectivity. The separate [396 proof](https://github.com/sparklesviii23/solved-conjectures/blob/main/results/commutative-algebra/bucharest-algebra-39-herzog-2013/report/paper.md) now proves the comparison directly for all $m>w$ by the endpoint construction. For $m\le w$ this write-up invokes Sato's primary theorem. The preprint reports a Lean verification. No independent replay of its Lean project is asserted here. To audit the imported result, focus on its multiplicity bound in Section 3 and the [formalization deposited by the author](https://doi.org/10.5281/zenodo.24280890). The finite checks for 396 can be replayed with `python3 check.py`, and are independent of this literature deduction.

## Sources and evidence

[Original question](https://arxiv.org/abs/1308.4644) · [Problem statement](../problem.md) · [Earlier material](../paper.pdf)
