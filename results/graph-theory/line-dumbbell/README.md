# A small-order counterexample to the line-graph dumbbell conjecture

**Original question.** Must the extremal line-graph Wiener index at every order be attained by the proposed dumbbell construction?

**Research thread:** [Research thread #3](https://github.com/sparklesviii23/solved-conjectures/issues/3).

**Disproved** · Counterexample · Graph theory · Verified 2026-11-27

At order three, every dumbbell under the two-clique construction has line-graph Wiener index 1. The triangle has score 3. This addresses the all-orders statement.

[PDF](paper.pdf) · [Lean](Proof.lean) · [Python](verify.py) · [Audit](verification.txt) · [TeX](paper.tex) · [Replay](verify.sh) · [Notes](notes/) · [Code and data](replay/)

Question posed by Martin Knor, Riste Škrekovski, Aleksandra Tepeh in Selected topics on Wiener index, Ars Mathematica Contemporanea, Conjecture 7.9 (2016); restated as Conjecture 69 (2024) ([arXiv:2303.11405](https://arxiv.org/abs/2303.11405)).

## Statement

At order three, every dumbbell under the two-clique construction has line-graph Wiener index 1. The triangle has score 3. This addresses the all-orders statement.

## Verification

Lean 4.34.0-rc1 (Lean core and Std) compiles every module with warnings as errors. Lean scope: finite certificate for all dumbbell parameters at order three.

```text
'LineDumbbell.orderThree' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Replayed by Lean and leanchecker. A separate Python program reproduces finite checks.

Review status: Not yet independently refereed.

## Reproduce

From the repository root:

```sh
bash results/graph-theory/line-dumbbell/verify.sh
```

[Back to the catalog](../../../README.md)
