# Strict LCK nilmanifolds and the Lee direction

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/differential-geometry/bucharest-geometry-19-ornea-2010/report) · Partial result

## Abstract

Let $V$ be the real span of the real parts of closed holomorphic one-forms on a compact strict locally conformally Kähler manifold $M$. The action of a finite group of biholomorphisms on $H^1(M,\mathbb R)/V$ has a nonzero fixed vector. In particular twice the complex dimension of the space of closed holomorphic one-forms is at most $b_1(M)-1$. This restriction applies without translation invariance and leaves the proposed covering classification open.

## Introduction

### The problem

The proposed classification of compact locally conformally Kähler nilmanifolds must allow metrics that are not invariant under translations. A restriction on the Lee direction survives without invariance. The argument does not yet force the proposed Heisenberg covering in every case.

### Method

An invariant metric is unavailable in the general question. Passing to cohomology permits averaging under a finite group. The point that requires proof is that the averaged Lee class remains nonzero after quotienting by the real parts of holomorphic forms.

## The fixed subspace

**Scope.** In [Ornea–Verbitsky, Conjecture 2](https://arxiv.org/abs/1002.3473), Remark 1.2 explicitly excludes globally conformally Kähler examples. The intended smooth conclusion is a finite cover by a compact Heisenberg nilmanifold times a circle. The earlier GEOMETRY-19 notes prove it for invariant complex structures, surfaces, structures with potential and certain circle actions. They also explain why the smooth and holomorphic product statements differ.

**Additional obstruction independent of invariance.** Let $V$ be the real span in $H^1(M,\mathbb R)$ of real parts of closed holomorphic one-forms. For any compact strict LCK manifold (hence any candidate nilmanifold), the action of every finite group of biholomorphisms on $H^1(M,\mathbb R)/V$ has a nonzero fixed vector. In particular
\[
 2\dim_\mathbb C H^0_{\rm closed}(M,\Omega^1)\le b_1(M)-1 .
\]
Indeed real parts give a real-linear injection: an exact real part $df$ forces $dd^cf=0$, so $f$ is constant by compactness, and a $(1,0)$-form is determined by its real part. For a fixed Gauduchon metric $\eta$, the functional $[\alpha]\mapsto\int d^c\alpha\wedge\eta^{n-1}$ is well-defined and kills $V$. By [Gentili–Otiman, Theorem 1.1](https://arxiv.org/abs/2612.03955) it is strictly positive on every translate of the Lee class, so their average is invariant and survives modulo $V$. Freeness of the finite action is unnecessary. The same restriction applies on every connected finite unramified cover, since pullback of a nonzero real Lee class remains nonzero by transfer.

On $\Gamma\backslash G$ this is an explicit test on the real abelianization of the Lie algebra by Nomizu's theorem. For example, on a putative nonstandard strict LCK complex torus of real dimension $2n$, even without any invariant complex structure there can be at most $n-1$ independent closed holomorphic one-forms. Any finite-order holomorphic symmetry inducing $-1$ on the quotient just defined excludes the structure entirely.

**Gap.** Vanishing of twisted de Rham cohomology only yields a twisted primitive, not a twisted $dd^c$ potential. The positivity obstruction does not yield a Lee-period circle or the Heisenberg bracket for arbitrary non-invariant complex structures in higher dimensions.

## References and supporting material

Liviu Ornea, Misha Verbitsky, *A report on locally conformally Kähler manifolds* (2010), [arXiv:1002.3473](https://arxiv.org/abs/1002.3473).

[Problem statement](../problem.md) · [Earlier material](../answer.md)
