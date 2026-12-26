# A strict LCK example with a nonzero first differential

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/differential-geometry/bucharest-ov47-16-ornea-2024/report) · Partial result under specified hypotheses

## Abstract

A punctured Hopf manifold carries a strict locally conformally Kähler metric and has a nonzero first differential in its Frölicher spectral sequence. The construction detects the differential on an explicit class and checks that strictness survives restriction. It answers the existence question without compactness. The compact version requires a different example or a degeneration theorem.

## Introduction

### The problem

Two ways of computing cohomology on a complex manifold can disagree at the first stage of the Frölicher spectral sequence. A noncompact example with a strict locally conformally Kähler metric exhibits the discrepancy. The construction leaves the compact version open.

### Method

A single Dolbeault class with nonzero first differential detects failure of degeneration. Removing a point changes the available classes while preserving a loop along which the Lee period can still be measured.

## Statement of the problem

[Ornea–Verbitsky, Question 47.16, p. 674](https://arxiv.org/pdf/2208.07188v6) asks for LCK manifolds whose Frölicher spectral sequence fails to degenerate at $E_1$. The chapter preface on p. 671 imposes compactness on LCK **with potential** and usually on Vaisman questions. It gives no corresponding blanket convention for LCK, and the next question explicitly adds compactness. The answer for unrestricted LCK is **yes**, even for a non-Kähler manifold with a strict Lee class and only constant global holomorphic functions. The compact variant remains unresolved here. The specific Kato subquestion has a negative answer.

## A punctured Hopf example

Fix $n\ge3$, $X=(\mathbb C^n\setminus0)/\langle z\mapsto z/2\rangle$, and let $U=X\setminus\{a\}$ for one point $a$. Restrict the descended form $|z|^{-2}\omega_{\mathrm{Euc}}$. Its Lee form $-2d\log |z|$ has period $2\log2$ on the contraction loop in any linear Hopf surface cut out by a two-plane avoiding the lift of $a$. The surface lies in $U$ and has $b_1=1$, so $U$ itself admits no Kähler metric. Hartogs and compactness imply $\mathcal O(U)=\mathbb C$.

Nevertheless
\[
 d_1:E_1^{0,n-1}(U)\longrightarrow E_1^{1,n-1}(U)
\]
has infinite rank. Take a small coordinate polydisc $B$ at $a$ with coordinates $w_1,\ldots,w_n$. Mayer–Vietoris for $X=U\cup B$ gives surjectivity of
\[
 H^{n-1}(U,\mathcal O)\longrightarrow H^{n-1}(B\setminus\{a\},\mathcal O),
\]
since $B$ is Stein and $H^n(X,\mathcal O)=0$. For the latter, by Serre duality a nonzero class would require a holomorphic volume form $f(z)\,dz_1\cdots dz_n$ on the cover with $f(z/2)=2^n f(z)$. Hartogs and iteration force $f=0$.

Compute the target via the Stein cover by $\{w_i\ne0\}$, whose intersections are products of discs and punctured discs. The top Čech term consists of Laurent series on the all-punctured product. Coboundaries have zero coefficient at every monomial with all exponents strictly negative because each summand extends in at least one variable. For $r\ge1$ lift the class of
\[
 h_r=w_1^{-r}(w_2\cdots w_n)^{-1}
\]
to $U$. The first Frölicher differential is the map induced by holomorphic exterior differentiation on sheaf cohomology. It commutes with restriction. On $B\setminus\{a\}$ the $dw_1$ component is represented by $-r w_1^{-r-1}(w_2\cdots w_n)^{-1}$. These classes are linearly independent by the same coefficient test for $\Omega^1$. Thus the differentials of the chosen lifts on $U$ are independent.

## The compact case

[Perri, *Hodge decomposition for Kato manifolds*, Theorem 1.2, p. 2](https://arxiv.org/pdf/2601.12113) gives the Hodge number equalities for all Kato manifolds. For compact manifolds they force $E_1$ degeneration because nonzero differentials strictly decrease the total page dimension. The source book also treats LCK with potential and OT manifolds in Corollary 31.28 and Theorem 45.3.

These exclusions persist under generically finite surjective holomorphic maps from any compact manifold with $E_1$ degeneration to a smooth compact target of the same dimension. Indeed pullback on Dolbeault cohomology is injective by integrating against pullbacks of complementary classes and using the nonzero topological degree and Serre duality. On page one the source of the map of manifolds has zero differential, so injectivity forces the target manifold's differential to vanish. Induct on the pages, since both sequences and their map then stay unchanged. This covers ramified maps and smooth bimeromorphic images too.

**Remaining question.** Puncturing creates local cohomology which cannot be kept by putting the missing point back. In particular this calculation gives no compact counterexample. One would need a compact construction outside the excluded classes or a global degeneration theorem. A concrete test on a new candidate would be to look for a holomorphic $p$-form that is not closed, since this would immediately give another nonzero $d_1$.

## References and supporting material

Liviu Ornea, Misha Verbitsky, *Principles of Locally Conformally Kähler Geometry (v6), Chapter 47* (2024), [arXiv:2208.07188](https://arxiv.org/abs/2208.07188).

[Problem statement](../problem.md) · [Earlier material](../README.md)
