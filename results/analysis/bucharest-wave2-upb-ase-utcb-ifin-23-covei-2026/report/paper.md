# A higher barrier can slow convergence

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/analysis/bucharest-wave2-upb-ase-utcb-ifin-23-covei-2026/report) · Proposed counterexample

## Abstract

The comparison principle for a Riccati equation orders solutions when the barrier increases. It gives no corresponding order for the errors measured from their respective limiting levels. Explicit barriers produce strictly ordered limits and a slower rate of convergence to the higher one. The example separates the two assertions of the proposed comparative statics.

## Introduction

### The problem

A higher barrier can raise the limiting level of a solution while slowing its approach to that level. An explicit example separates the size of the limit from the rate of convergence and disproves the proposed joint monotonicity.

### Method

The difference of the two solutions and the difference of their errors from equilibrium obey distinct comparisons. Explicit asymptotics of the errors decide the rate question even when the solution order is strict.

## Comparison of the errors

Conjecture 9.5 asserts that raising the barrier increases the plateau and accelerates convergence. The earlier argument proved order comparison and refuted strict plateau growth for an interior perturbation. Here even a **strictly higher plateau** can come with strictly slower convergence in both absolute and relative error.

Keep $N\ge1,\sigma>0$ fixed. For $r\ge0$ use
\[
 g_1=1-(1+r)^{-1},\qquad
 g_2=g_1+1-(1+r)^{-1/2},\qquad
 Q_i=\sigma^4(r^2 g_i^2+N g_i).
\]
The two $C^1$ barriers vanish at zero, increase strictly, and $g_2>g_1$ everywhere else. They are exactly the unique nonnegative roots of the radial Riccati fields in Proposition 4.2, with $Q_i(0)=0$ and positive limiting quadratic ratios $\sigma^4,4\sigma^4$. Condition (4.3) holds since $q_1+q_2 g_i=-N/r-rg_i$ is continuous, negative and tends to minus infinity at both ends. The regular solutions start at zero and satisfy
\[
 \varphi_i'=(g_i-\varphi_i)\,[r(g_i+\varphi_i)+N/r].
\]
They are nonnegative by the regular linear construction $u'/(ru)$ with $Q_i\ge0$. For $e_i=g_i-\varphi_i$, variation of constants in $e_i'=g_i'-[r(g_i+\varphi_i)+N/r]e_i$ gives $e_i\ge0$ by sending the starting radius down to zero. For large $r$ the coefficient in brackets is at least $cr$. Integrating from $r/2$ bounds the initial contribution by $O(e^{-c' r^2})$ and the remaining integral by $(2/cr)\sup_{[r/2,r]}g_i'$. Hence $e_1=O(r^{-3})$ and $e_2=O(r^{-5/2})$.

It follows that $1-\varphi_1\sim r^{-1}$ whereas $2-\varphi_2\sim r^{-1/2}$. The second error divided by the first diverges, also after normalizing by the plateau heights. Equivalently the radii needed for small absolute tolerance $\epsilon$ grow as $\epsilon^{-1}$ and $\epsilon^{-2}$ respectively. This contradicts the acceleration claim under either usual error convention, independently of any interpretation of financial leverage.

## Relation to earlier work

See [the source](https://arxiv.org/abs/2603.27772), [the prior entry](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/analysis/bucharest-wave2-upb-ase-utcb-ifin-23-covei-2026) and ledger row 453. Review the derivation against the indicated source statements. See [the source text](https://arxiv.org/pdf/2603.27772).

## References and supporting material

Dragos-Patru Covei, *The Triality of Radial Nonlinear Dynamics: Analysis of Riccati, Schrödinger, and Hamilton–Jacobi–Bellman Equations* (2026), [arXiv:2603.27772](https://arxiv.org/abs/2603.27772).

[Problem statement](../problem.md) · [Earlier material](../paper.pdf)
