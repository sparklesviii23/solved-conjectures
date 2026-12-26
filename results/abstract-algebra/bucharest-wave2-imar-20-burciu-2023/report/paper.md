# Transfer of the formal-codegree-four obstruction to Hopf algebras

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/abstract-algebra/bucharest-wave2-imar-20-burciu-2023/report) · Partial result

## Abstract

For a complex semisimple factorizable Hopf algebra the representation category transfers ordinary dimensions to Frobenius–Perron dimensions. The character obstruction for formal codegree four then excludes four candidate degree lists at dimension $57\,600$. This transfer leaves open the existence of other perfect examples with fewer than twenty-two irreducibles or with smaller dimension.

## Introduction

### The problem

Conditions on a factorizable Hopf algebra transfer to its category of representations. An obstruction involving formal codegrees therefore excludes four proposed lists of irreducible dimensions. The argument leaves other possibilities for an algebra with few irreducible representations.

### Method

Factorizability supplies the modular structure, and perfectness restricts the invertible objects. The obstruction can therefore be tested on the list of ordinary irreducible degrees before trying to construct a Hopf algebra with that list.

## Passage to the representation category

Question 11.9 asks whether a nontrivial semisimple factorizable perfect complex Hopf algebra can have fewer than 22 simple representations or dimension below 3600. The prior analysis addresses the second alternative and leaves a high-dimension, low-rank problem.

For such an algebra $H$, its representation category is integral, with simple dimensions the ordinary representation degrees and global dimension $\sum d_i^2=\dim H$. Factorizability gives nondegeneracy of the braiding, semisimplicity in characteristic zero gives the ordinary spherical dimensions, and perfection in the question excludes nontrivial one-dimensional representations. These are precisely the hypotheses needed in the [character argument for 542](https://github.com/sparklesviii23/solved-conjectures/blob/main/results/abstract-algebra/bucharest-wave2-imar-19-burciu-2023/report/paper.md). Hence no such $H$ of dimension $57600$ has three irreducibles of degree 120 and all other nontrivial degrees in $\{6,10,12,15,20,24,30,60\}$. In particular the four exceptional lists in [the archived search, §6](https://github.com/sparklesviii23/solved-conjectures/blob/main/results/abstract-algebra/bucharest-wave2-imar-19-burciu-2023/answer_r2.md) cannot arise.

The contradiction is from the orthogonality of three characters of the fusion ring having squared norms four. It uses no numerical precision or unverified group catalogue. The argument does not rule out smaller ranks with different dimensions, so it leaves the general first alternative open.

The original question appears in [WAVE2_IMAR-20](https://arxiv.org/abs/2302.07604). The prior comparison uses [the archived write-up](https://github.com/sparklesviii23/solved-conjectures/blob/main/results/abstract-algebra/bucharest-wave2-imar-20-burciu-2023/README.md) and [the ledger](https://github.com/sparklesviii23/solved-conjectures/blob/main/README.md).

## References and supporting material

Sebastian Burciu, Sebastien Palcoux, *Burnside type results for fusion categories* (2023), [arXiv:2302.07604](https://arxiv.org/abs/2302.07604).

[Problem statement](../problem.md) · [Earlier material](../answer.md)
