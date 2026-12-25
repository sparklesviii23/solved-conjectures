# Finite free quotients and invariant Lee classes

**Pomirleanu Vlad-Andrei**

Bucharest report 485 · 25 December 2026 · Partial result

**Abstract.** A finite group action on a locally conformally Kähler manifold need not visibly preserve a chosen metric. Preserving its Lee cohomology class suffices for the descent argument. The case of first Betti number one is settled by a sign argument. The unresolved step is whether a suitable invariant class must always exist.

## Question and argument

**Target.** [Question 47.14](https://arxiv.org/abs/2208.07188): does $M/G$ admit LCK for every free finite holomorphic action on a compact LCK manifold? The archived proof reduced this to the existence of an invariant Lee class and gave an extra Gauduchon hypothesis in the case $b_1=1$ in higher dimension. This hypothesis can now be dropped.

**Proof for $b_1=1$, and a general restriction.** Fix any Gauduchon metric $\eta$ on $M$. The functional
\[
 \ell([\alpha])=\int_M d^c\alpha\wedge\eta^{n-1}
\]
is well-defined on real de Rham degree one by integration by parts. By [Gentili–Otiman, Theorem 1.1](https://arxiv.org/abs/2612.03955) it is strictly positive on *every* strict Lee class. Thus the orbit of such a class has convex hull avoiding zero. Its average is a nonzero invariant vector, so $b_1(M/G)\ge1$ by transfer. If $b_1(M)=1$ every group element must act by $+1$: the finite scalar alternatives are $\pm1$ and the negative choice contradicts strict positivity. This also applies whenever the orbit spans a line. If an LCK metric is globally conformal to Kähler, average the Kähler representative directly.

Given an invariant Lee class, average its closed representative over the group, obtaining $\theta'=\theta+df$. Then $e^f\omega$ has Lee form $\theta'$ and all its translates have the *same form*. Average these positive forms and descend to obtain LCK. This identifies the exact point where invariance is required.

**Remaining gap.** For higher-dimensional Lee orbits the nonzero invariant average of cohomology classes need not be known to be a Lee class. Positivity on Gauduchon metrics is necessary, and no sufficiency argument has been established here. The known surface and potential cases are unaffected.

## Sources and evidence

[Original question](https://arxiv.org/abs/2208.07188) · [Problem statement](../problem.md) · [Earlier material](../proof.md)
