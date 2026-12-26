# The three Hermitian classes, including the surface exception

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/differential-geometry/bucharest-b-ov-1-ornea-2024/report) · Proposed counterexample

## Abstract

Consider the existence of balanced, locally conformally Kähler and strong Kähler with torsion metrics on a compact complex manifold. The metrics in a pair may differ. In complex dimension two a Hopf surface contradicts the unrestricted implication from two of the three conditions to Kählerness. For dimension at least three, the cited results give the implication for each pair. The surface exception occurs for the pair that omits the balanced condition.

## Introduction

### The problem

Three conditions on Hermitian metrics impose different restrictions on a complex manifold. This paper examines which conditions can hold on the same manifold, even for different metrics. Complex surfaces give an exception that changes the answer when no dimension restriction is imposed.

### Method

In dimension two the balanced equation is the Kähler equation itself. This settles two pairs of conditions at once. The pair involving torsion and local conformal geometry requires a separate example.

## Statement of the problem

[Ornea–Verbitsky, Conjecture 1.9, p. 4](https://arxiv.org/pdf/2407.04623) asks whether any two of balanced, LCK and SKT on the **same compact complex manifold** imply the existence of a Kähler metric. The metrics may differ. The paper starts with complex dimension $n\ge 2$ and includes surfaces explicitly in Remark 1.4. The conjecture as printed is false. The restriction to $n\ge3$ is true for all three pairs, on the basis of the December 2026 results below.

## Dimension two

A balanced form is closed in dimension two. Both pairs containing balanced therefore give a Kähler metric. For the other pair take
\[
 X=(\mathbb C^2\setminus\{0\})/\langle z\longmapsto z/2\rangle,\qquad
 \omega=|z|^{-2}\omega_{\mathrm{Euc}}.
\]
The action is free, proper and cocompact by polar coordinates. Both factors in the quotient defining the form scale equally, so it descends. The closed Lee form is $-2d\log |z|$. Its period on the contraction loop is $2\log 2\ne0$. Moreover
\[
 i\partial\bar\partial\omega
 =i\partial\bar\partial(|z|^{-2})\wedge\omega_{\mathrm{Euc}}=0.
\]
The last wedge is proportional to the Euclidean Laplacian of $r^{-2}$ times the volume. In four real dimensions this Laplacian is $6r^{-4}-6r^{-4}$. Take $\omega$ for LCK and $2\omega$ for SKT. Even nonproportional forms are possible by adding a small $i\partial\bar\partial$ of a smooth bump to the SKT form. The diffeomorphism $X\simeq S^3\times S^1$ gives $b_1=1$, contrary to Hodge symmetry for compact Kähler manifolds.

## Every dimension at least three

* If one metric is LCK and the other is SKT or balanced, the Lee form is exact. A proof for both pairs, including the necessary estimate for the SKT case, is in [the companion calculation for 448](https://github.com/sparklesviii23/solved-conjectures/blob/main/results/differential-geometry/bucharest-ov47-89-ornea-2024/report/paper.md). It specializes the scalar flow of [K. Liu and L. Zhang, Hexagon 2612.07753v2, Corollaries 1.1–1.2 and Sections 2–3](https://hexagonmath.org/pdf/2612.07753v2). This identifier belongs to Hexagon. It is unrelated to the arXiv identifier with the same digits. For an exact Lee form $\theta=df$ of an LCK form $\omega$, one checks $d(e^{-f}\omega)=0$ directly.
* If one metric is balanced and the other SKT, apply [S. Chen and F. Zheng, arXiv:2612.25977v2, Theorem 1, p. 2](https://arxiv.org/pdf/2612.25977v2). Their balanced equation $d\eta^{n-1}=0$ and pluriclosed equation $\partial\bar\partial\beta=0$ are exactly the two assumptions, with different metrics allowed. There is no assumption on $c_1$ in the theorem. That assumption occurs in the flow corollary. See also [arXiv:2612.39756v1, Theorem A, p. 1](https://arxiv.org/pdf/2612.39756v1).

All applications can be made componentwise. The positive assertions use preprints as theorem inputs. The disproof of the printed statement is elementary and unconditional.

**Scope of the argument.** Replay by computing $\Delta_{\mathbb R^{2n}}r^{-2}=(8-4n)r^{-4}$ and checking the stated hypotheses and page numbers. The Hopf calculation stops working for $n>2$. A next independent test of the literature dependency would be to audit the passage from an Aeppli maximizing sequence to a Kähler current in the balanced–SKT proof.

## References and supporting material

Liviu Ornea, Misha Verbitsky, *Balanced metrics and Gauduchon cone of locally conformally Kähler manifolds* (2024), [arXiv:2407.04623](https://arxiv.org/abs/2407.04623).

[Problem statement](../problem.md) · [Earlier material](../README.md)
