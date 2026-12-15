# 265 · Décoppet and Stroiński, Question 2.34 - Braided Drinfeld centers do not determine Morita equivalence of finite pre-tensor categories

**Status: Disproved**

Two finite pre-tensor categories can have equivalent braided Drinfeld centers and fail to be Morita equivalent.

The examples use the directed cycles of lengths four and five.
In each path algebra, every path of length two is set to zero.
The construction uses presheaves on a category of bimodules.
Both centers are equivalent to the category of linear maps between finite-dimensional vector spaces.
The tensor product acts on the source and the target of each map separately.

A Morita equivalence would require an algebra with at least five isomorphism classes of nonprojective indecomposable modules.
The projective bimodules on the other side allow only four.

This example concerns finite pre-tensor categories with a nonrigid center.
The result for finite tensor categories still applies under its stated assumptions.

## Files

- [Question, definitions and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Finite check](verify.py) and [recorded output](verification.txt)

Run `sh verify.sh` here with Python 3 and shasum.
The check computes morphism dimensions and tests the projective tensor products in the examples.
The written proof supplies the category equivalences and the obstruction.
