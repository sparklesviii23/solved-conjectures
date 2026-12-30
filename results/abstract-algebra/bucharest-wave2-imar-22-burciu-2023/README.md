# WAVE2_IMAR-22: Question 12.3

**Status: PROVED**

Source: Sebastian Burciu, Sebastien Palcoux, *Burnside type results for fusion categories* (2023), [arXiv:2302.07604](https://arxiv.org/abs/2302.07604). Field: Algebra & Yang-Baxter.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Question 12.3. Is there a commutative nilpotent fusion ring without an RN dual?

## Result

Question 12.3 is answered yes: there is a commutative nilpotent fusion ring without an RN dual. Example: a rank-49 commutative fusion ring of FPdim 625, nilpotent of class 3 (upper central series 49, 29, 25, 1), graded by Z/5; its trivial component is the character ring of the Heisenberg group of order 125, and each of the four other components has five objects of dimension 5, with products between components given by two explicit functions. Its dual (eq. (2.10), mu_1 = FPdim) has the structure constant (5 - 4 sqrt 5)/25 < 0: the trivial component contributes +25 and each other component -5 sqrt 5. All fusion-ring axioms, nilpotency and the full character table over Q(zeta_50) are verified exactly; every admissible normalisation gives 150 negative dual constants. Being integral of prime-power FPdim, it has no categorification (such categories are group-theoretical, hence unitary with RN duals; see WAVE2_IMAR-21).

## Replay

Run from this folder:

```bash
read answer.md; python -I r2_verify.py
```
