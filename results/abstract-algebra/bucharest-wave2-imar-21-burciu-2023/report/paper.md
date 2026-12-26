# A positivity test for transitive noninvertible objects

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/abstract-algebra/bucharest-wave2-imar-21-burciu-2023/report) · Partial result

## Abstract

Let the invertible basis group $G$ of a commutative fusion ring act transitively on its noninvertible basis elements. For a representative $X$ with stabilizer $H$, the proposed test proves real nonnegativity of the normalized dual when $|G/H|\leq2$ or when the noninvertible coefficients of $X^2$ are equal. The calculation uses the character table of the ring. It leaves the general categorical question open.

## Introduction

### The problem

The dual of a fusion ring comes with multiplication coefficients whose signs are difficult to predict. A symmetry condition on the noninvertible objects reduces the sign question to an explicit test. The result covers the specified orbits and leaves general nonnegativity open.

### Method

A character restricts to a group character on the invertible basis elements. Transitivity then determines its values on the remaining orbit from one additional value. The equation for the square of a representative restricts this value.

## The character calculation

Question 12.2 asks whether the dual of the commutative Grothendieck ring of a complex fusion category is real non-negative (RN), normalized by FP dimension. The prior results concern modularity, braiding and unitarity. Here is a purely ring-theoretic positive case requiring none of those structures.

Let a commutative fusion ring have invertible basis group $G$ acting transitively on its noninvertibles. Write these as $gX$ indexed by $G/H$, $H$ the stabilizer, and set $h=|H|$. Choose $a\in G$ with $X^*=aX$. The dual is RN if either

* $|G/H|\le2$, or
* the coefficients of the noninvertibles in $X^2$ are all equal.

**Proof and general test.** By rigidity,
\[
 X^2=a^{-1}\sum_{s\in H}s+\sum_{gH} c_g\,gX .
\]
Indeed the multiplicity of $b\in G$ is one exactly when $bX^*=X$. Put $D=\operatorname{FPdim}X$. A character is determined by its restriction $\alpha$ to $G$ and $t=\chi(X)$. If $\alpha|_H$ is nontrivial then $t=0$. Otherwise the possibilities are exactly the roots of
\[
 t^2-\left(\sum_{gH}c_g\alpha(g)\right)t-h\alpha(a)^{-1}=0 .
\]
Both roots give characters by the multiplication table. For each $\alpha$ trivial on $H$ choose a unit scalar $z_\alpha$ with $z_\alpha^2=\alpha(a)^{-1}$ and $z_1=1$. The roots are $z_\alpha$ times two real numbers of opposite signs: duality gives $\bar t=\alpha(a)t$, since characters of a commutative fusion ring respect the involution (the multiplication matrices are commuting normal matrices with adjoints given by duals). The absolute values multiply to $h$, and each is at most $D$ by the spectral radius bound. For $\alpha=1$ the roots are $D,-h/D$.

After normalizing the basis by FP dimensions, the pointwise product of two characters with data $(\alpha,t),(\beta,u)$ has restriction $\alpha\beta$ and unnormalized $X$-value $tu/D$. It is a convex combination of characters over $\alpha\beta$ exactly when this value lies on their line segment (the singleton zero in the nontrivial-on-$H$ case). Only these characters can contribute since restrictions to $G$ are linearly independent across distinct group characters. This is a necessary and sufficient test for RN in the whole transitive class. The product is automatically on the correct real line since $z_\alpha z_\beta/z_{\alpha\beta}=\pm1$ when all are defined.

Zero products pass immediately. Multiplication by the $D$ character preserves the other value. For the other character over the trivial restriction, multiplication scales the other value by $-h/D^2$. The new magnitude $h|u|/D^2$ is at most $h/|u|$, the magnitude of the opposite endpoint. This covers either input having trivial restriction.

If $|G/H|=2$, the only remaining case is two inputs over the same nontrivial quotient character. For $\alpha(a)=1$ the values are real, so products before division by $D$ are squares at most $D^2$ or the product $-h$. For $\alpha(a)=-1$ they are purely imaginary and the sum of roots is real, hence zero. Their products are $\pm h$. Both cases land in $[-h/D,D]$ after division.

Finally for uniform $c_g$, every nontrivial quotient character has zero linear coefficient by orthogonality and roots of magnitude $\sqrt h$. Two such inputs give product magnitude $h/D$ after normalization. This is allowed over the trivial restriction and is at most $\sqrt h$ otherwise. This completes the proof.

With multiple noninvertible orbits the two-root description fails. Even in the transitive case with nonuniform coefficients and more than two noninvertibles, the general segment test requires further inequalities. This does not resolve Question 12.2 in full.

The original question appears in [WAVE2_IMAR-21](https://arxiv.org/abs/2302.07604). The prior comparison uses [the archived write-up](https://github.com/sparklesviii23/solved-conjectures/blob/main/results/abstract-algebra/bucharest-wave2-imar-21-burciu-2023/README.md) and [the ledger](https://github.com/sparklesviii23/solved-conjectures/blob/main/README.md).

## References and supporting material

Sebastian Burciu, Sebastien Palcoux, *Burnside type results for fusion categories* (2023), [arXiv:2302.07604](https://arxiv.org/abs/2302.07604).

[Problem statement](../problem.md) · [Earlier material](../answer.md)
