# The weighted binary matroid correlation constant

[Paper](paper.pdf) · [LaTeX source](paper.tex) · [Run the checks](verify.sh) · [Verification record](verification.txt)

**Partial result.** Let $N_{ij}$ be the total product weight of bases of a binary matroid in which the inclusion indicators of two distinguished elements are $i,j$. Is the supremum of $N_{11}N_{00}/(N_{10}N_{01})$ equal to $8/7$ over positive weights and pairs with positive denominator? The [conjecture of Huh, Schröter and Wang](https://arxiv.org/abs/1806.02675) remains open in unrestricted rank in this work.

## Bounds

- The [small-rank certificates](small-ranks.md) establish the sharp maxima $9/8$ through rank four and $8/7$ through rank five, also by corank. They cover the designated spike pair in every rank.
- The [rank-six calculation](rank6.md) and [additional certificate](rank6-imbalance.md) give a strict bound below $59/50$. The [rank-seven argument](rank7.md) gives a strict bound below $597/500$.
- Under the additional hypothesis of equality in [McBee’s scalar inequality](https://hexagonmath.org/pdf/2612.01434v1), the [support enumeration](scalar.md) proves the target through rank or corank nine.

## Structural results

The unrestricted-rank cases include [short circuits](short.md), [balanced lifts](lifts.md), [dense blocks](boundary.md) and [three-group compositions](glue.md) under their stated hypotheses. The [exchange identity](fibers.md) bounds the discrepancy from scalar equality. At equality the [constant transfer argument](constant.md) and [matrix constraints](rectangles.md) restrict a smallest possible violation. The last part of the matrix argument explicitly requires positivity of the transfers.

## Reproduction

Run `bash verify.sh` in this directory with Python 3.10 or later and GCC with C++17 support. The computations include integer polynomial expansions, finite support searches and checks of the structural formulas. The written reductions require independent review. No Lean formalization is included.
