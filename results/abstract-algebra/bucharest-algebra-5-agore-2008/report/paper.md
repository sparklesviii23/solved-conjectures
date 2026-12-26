# An all-characteristic criterion for equivalence of representation categories

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/abstract-algebra/bucharest-algebra-5-agore-2008/report) · Criterion and reduction

## Abstract

Let $E$ be a crossed product and let $D$ denote the comparison group in the representation problem. A full idempotent in a matrix algebra over $k[E]$ gives a necessary and sufficient test for $k$-linear equivalence of the two categories of left modules. The test allows infinite groups and arbitrary characteristic. The paper distinguishes the fixed subgroup in the source from a direct product and specifies the effect of this choice on the test.

## Introduction

### The problem

Two groups can have equivalent representation categories even when their multiplication tables look different. The proposed test asks whether a suitable part of a matrix algebra recovers the second group algebra. It works in arbitrary characteristic and specifies which structure the equivalence preserves.

### Method

An equivalence transports a compact projective generator to another such generator. Writing it as a summand of a finite free module gives an idempotent. Fullness tests generation and the corner records the endomorphisms.

## The full-corner criterion

The source's Problem 3 compares $E=H\#_\alpha^f G$ with $D=H^G=\{h:\alpha_x(h)=h\ \forall x\in G\}$. This follows from the preceding definition and the superscript on p. 9. Corollary 2.8 uses all left modules over the group algebra of a fixed field $k$. The argument uses ordinary $k$-linear equivalence in that sense. The same test applies to the index's variant by replacing $D$ throughout with $H\times G$.

Here is a necessary and sufficient condition, including infinite groups and arbitrary characteristic. Form $A=k[D]$ and $B=k[H\times G]$ as a vector space, with the multiplication in $B$ given by
\[
 [h,x][h',y]=[h\alpha_x(h')f(x,y),xy].
\]
There must exist a positive integer $s$, an idempotent $e\in M_s(A)$ and matrices $P_i,Q_i$ (finitely many) satisfying $\sum P_i e Q_i=I_s$, together with a $k$-basis $(T_{h,x})$ of $eM_s(A)e$ satisfying exactly the displayed multiplication rule and $T_{1,1}=e$. This uses only the input tables and linear algebra. For finite groups one may restrict $s\le |E|$ by the argument below.

Indeed $P=A^{1\times s}e$ is a finitely generated projective left $A$-module with $\operatorname{End}_A(P)^{op}=eM_s(A)e$. Fullness of $e$ is equivalent to the free row module being a direct summand of a finite sum of copies of $P$, by factoring its identity through projections to $P$. Thus $P$ is a generator. The basis gives a ring isomorphism $B\simeq\operatorname{End}_A(P)^{op}$, giving the equivalence by the progenerator form of Morita's theorem. Conversely an equivalence sends the regular left $B$-module to a compact projective generator $P$, hence to a summand of a finite rank free module (split a free cover and use compactness). Recover the idempotent and bases by the same identifications. For a plain category equivalence additivity is automatic by biproducts, so require instead a unital ring isomorphism $B\cong eM_s(A)e$ without $k$-linearity.

When $A,B$ are finite dimensional, write $P$ as a sum of indecomposable projectives. Each is a summand of $A$ by Krull–Schmidt. The summand projections in $\operatorname{End}_A(P)$ are linearly independent so there are at most $\dim_k B$ summands. This proves the claimed finite bound. Over a finite field the resulting procedure terminates by enumeration. The test extends the archived semisimple criterion to modular characteristic. It does not assert a tensor equivalence or provide a finite search for arbitrary infinite groups.

The original question appears in [ALGEBRA-5](https://arxiv.org/abs/0805.4077). The prior comparison uses [the archived write-up](https://github.com/sparklesviii23/solved-conjectures/blob/main/results/abstract-algebra/bucharest-algebra-5-agore-2008/README.md) and [the ledger](https://github.com/sparklesviii23/solved-conjectures/blob/main/README.md).

## References and supporting material

A. L. Agore, G. Militaru, *Crossed product of groups. Applications* (2008), [arXiv:0805.4077](https://arxiv.org/abs/0805.4077).

[Problem statement](../problem.md) · [Earlier material](../README.md)
