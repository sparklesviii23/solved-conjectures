# Finite free quotients and invariant Lee classes

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/differential-geometry/bucharest-ov47-14-ornea-2024/report) · Partial result

## Abstract

A finite free holomorphic quotient of a compact locally conformally Kähler manifold admits a metric of the same kind if the action fixes a Lee class. A sign argument using a Gauduchon form supplies the required invariance when the first Betti number is one. For larger first Betti number an invariant cohomology class need not be known to arise from a Lee form. The quotient problem in this range remains open.

## Introduction

### The problem

A finite group action on a locally conformally Kähler manifold need not visibly preserve a chosen metric. Preserving its Lee cohomology class suffices for the descent argument. The case of first Betti number one is settled by a sign argument. The unresolved step is whether a suitable invariant class must always exist.

### Method

Averaging the pullbacks of a metric works after the Lee forms have been made equal by conformal changes. A fixed cohomology class permits exactly this adjustment. In one real dimension a sign test determines the action on the class.

## Averaging and the Lee class

**Target.** [Question 47.14](https://arxiv.org/abs/2208.07188): does $M/G$ admit LCK for every free finite holomorphic action on a compact LCK manifold? The archived proof reduced this to the existence of an invariant Lee class and gave an extra Gauduchon hypothesis in the case $b_1=1$ in higher dimension. This hypothesis can now be dropped.

**Proof for $b_1=1$, and a general restriction.** Fix any Gauduchon metric $\eta$ on $M$. The functional
\[
 \ell([\alpha])=\int_M d^c\alpha\wedge\eta^{n-1}
\]
is well-defined on real de Rham degree one by integration by parts. By [Gentili–Otiman, Theorem 1.1](https://arxiv.org/abs/2612.03955) it is strictly positive on *every* strict Lee class. Thus the orbit of such a class has convex hull avoiding zero. Its average is a nonzero invariant vector, so $b_1(M/G)\ge1$ by transfer. If $b_1(M)=1$ every group element must act by $+1$: the finite scalar alternatives are $\pm1$ and the negative choice contradicts strict positivity. This also applies whenever the orbit spans a line. If an LCK metric is globally conformal to Kähler, average the Kähler representative directly.

Given an invariant Lee class, average its closed representative over the group, obtaining $\theta'=\theta+df$. Then $e^f\omega$ has Lee form $\theta'$ and all its translates have the *same form*. Average these positive forms and descend to obtain LCK. This identifies the exact point where invariance is required.

**Remaining gap.** For higher-dimensional Lee orbits the nonzero invariant average of cohomology classes need not be known to be a Lee class. Positivity on Gauduchon metrics is necessary, and no sufficiency argument has been established here. The known surface and potential cases are unaffected.

## References and supporting material

Liviu Ornea, Misha Verbitsky, *Principles of Locally Conformally Kähler Geometry (v6), Chapter 47* (2024), [arXiv:2208.07188](https://arxiv.org/abs/2208.07188).

[Problem statement](../problem.md) · [Earlier material](../proof.md)
