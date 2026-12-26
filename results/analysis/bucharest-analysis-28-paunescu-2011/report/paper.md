# Extremality does not imply ergodicity on the full Loeb space

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/analysis/bucharest-analysis-28-paunescu-2011/report) · Result from the literature

## Abstract

The permutation commutant of a sofic representation acts on the associated Loeb probability space. Ergodicity of this action is a stronger requirement than extremality of the representation class. An example of Arzhantseva and Păunescu supplies an extreme class with a nonergodic action on the full space. The distinction between the full measurable algebra and the smaller algebra used in a related characterization resolves the apparent conflict.

## Introduction

### The problem

An extreme representation cannot be decomposed as a nontrivial convex mixture. This rigidity might appear to rule out invariant measurable subsets of intermediate size. An example of Arzhantseva and Păunescu shows why the implication fails on the full Loeb space.

### Method

Extremality tests decompositions of a representation class. Ergodicity tests invariant measurable sets. The implication between these tests depends on the measurable algebra in which invariant projections are sought.

## Extremality and the commutant

For each sofic representation $\Theta$, does extremality of $[\Theta]$ force the action of its permutation commutant on the full Loeb space in Notation 2.6 to be ergodic? No. The literature goes further than the modified characterization in the earlier release.

[Arzhantseva–Păunescu, Constraint metric approximations and equations in groups, Corollary 3.15](https://arxiv.org/pdf/1708.00691#page=16) constructs a representation $\theta:F_2\to\prod_\omega S_{n_k}$ with extreme class and **trivial** permutation commutant. The reference there to Question 2.14 uses the published numbering. The assertion itself applies directly to the present arXiv Question 2.11.

Indeed $n_k\to_\omega\infty$ since the free group is infinite and embeds. The Loeb set represented by the first $\lfloor n_k/2\rfloor$ points has measure $1/2$. Every element of the commutant fixes this set modulo null sets, because a representative of the identity moves only $o_\omega(n_k)$ points. Thus $\alpha(\theta)$ is nonergodic. This does not conflict with the later positive equivalence for the restricted action on the invariant algebra.

## Relation to earlier work

See [the source](https://arxiv.org/abs/1112.2195), [the prior entry](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/analysis/bucharest-analysis-28-paunescu-2011) and ledger row 410. Review the derivation against the indicated source statements. See [the source text](https://arxiv.org/pdf/1112.2195).

## References and supporting material

Liviu Păunescu, *A convex structure on sofic embeddings* (2011), [arXiv:1112.2195](https://arxiv.org/abs/1112.2195).

[Problem statement](../problem.md) · [Earlier material](../README.md)
