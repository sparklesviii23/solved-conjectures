# Excluding four surviving modular dimension types of size 57600

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/abstract-algebra/bucharest-wave2-imar-19-burciu-2023/report) · Partial result

## Abstract

Four candidate lists of simple dimensions for a perfect integral modular fusion category of total dimension $57\,600$ are excluded. The obstruction uses the orthogonality relations for characters of formal codegree four. It applies to the complete lists under consideration without a numerical approximation to the modular data. Other lists and the full question about rank below twenty-two remain open.

## Introduction

### The problem

A hypothetical small perfect modular fusion category must obey stringent arithmetic restrictions on the dimensions of its simple objects. A character argument rules out four candidate lists of total dimension 57,600. Other possibilities remain in the low-rank problem.

### Method

A list of dimensions must be compatible with a single character table. Three characters of formal codegree four have small squared norms. The limited possible contributions to these norms can be compared with the requirement of pairwise orthogonality.

## Orthogonality of characters

Question 11.8 asks whether a nontrivial perfect integral modular fusion category can have rank below 22 or Frobenius–Perron dimension below 3600. Earlier work gives exclusion below dimension 3600 and a separate search for small rank. Here is a hand obstruction eliminating **all four types** left by its interrupted dimension-57600 calculation in [round 2, §6](https://github.com/sparklesviii23/solved-conjectures/blob/main/results/abstract-algebra/bucharest-wave2-imar-19-burciu-2023/answer_r2.md). This does not exhaust the dimension or larger ranks of that search.

Each type has exactly one unit, three simple objects of dimension 120, no other invertibles, and its remaining dimensions lie in
\[
 \{6,10,12,15,20,24,30,60\}.
\]
In fact no integral modular category can have these properties and global dimension $57600$.

Use the positive spherical structure for an integral fusion category and its unnormalized modular matrix $S$. The standard character and orthogonality identities used in the archive give, for each dimension-120 label $X$, a fusion-ring character $h(Y)=S_{XY}/120$ satisfying
\[
 h(1)=1,\qquad \sum_Y|h(Y)|^2=57600/120^2=4,\qquad
 \sum_Y d_Y h(Y)=0.
\]
Distinct rows are orthogonal. Values are algebraic integers as eigenvalues of integral fusion matrices, lying in a common cyclotomic field. Every Galois conjugate of the norm equation holds since conjugation commutes with the Galois group. The average of $|\sigma(z)|^2$ over all embeddings is at least one for every nonzero algebraic integer $z$, by its nonzero integral norm and AM–GM. Thus $h$ has at most three nonzero entries besides the unit.

The dimensions on those entries must have gcd one by the last equation, since a rational algebraic integer is integral. Each available nonunit dimension, including 120, is divisible by at least two of $2,3,5$. Thus all three entries are required, one omitting each prime. Their dimensions are
\[
 a\in\{6,12,24\},\quad b\in\{10,20\},\quad c=15.
\]
Consequently the norm averages all achieve equality, so all conjugates of all three values have modulus one. Write these values as $u,v,z$. For each embedding $\sigma$, subtraction gives $a(u-\sigma u)\in5\mathcal O$. Since $(a,5)=1$, the difference is divisible by five, and the same norm bound makes it zero. Thus $u$ is rational and $u=\pm1$. Similarly subtraction modulo three proves $v=\pm1$. Then $z$ is rational and also a sign.

Checking the six choices for $(a,b)$ in $1+au+bv+15z=0$ gives precisely the signed triples
\[
 (-6,-10,+15),\quad(-6,+20,-15),\quad(+24,-10,-15).
\]
Two rows using the same triple cannot be orthogonal: the unit contributes one and every shared nonunit label contributes one. Thus three rows require all three patterns. But the second and third patterns have no shared dimension except 15, with the same sign there. Their inner product is at least one, a contradiction.

This obstruction uses neither simplicity nor a subgroup classification. It does not exclude other dimension types at $57600$ or treat all larger dimensions with rank below 22.

The original question appears in [WAVE2_IMAR-19](https://arxiv.org/abs/2302.07604). The prior comparison uses [the archived write-up](https://github.com/sparklesviii23/solved-conjectures/blob/main/results/abstract-algebra/bucharest-wave2-imar-19-burciu-2023/README.md) and [the ledger](https://github.com/sparklesviii23/solved-conjectures/blob/main/README.md).

## References and supporting material

Sebastian Burciu, Sebastien Palcoux, *Burnside type results for fusion categories* (2023), [arXiv:2302.07604](https://arxiv.org/abs/2302.07604).

[Problem statement](../problem.md) · [Earlier material](../answer.md)
