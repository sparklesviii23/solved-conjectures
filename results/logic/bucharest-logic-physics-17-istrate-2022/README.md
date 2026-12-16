# LOGIC_PHYSICS-17: Open Problem 2

**Status: PARTIAL**

Source: Gabriel Istrate, *Some Remarks on Almost Periodic Sequences and Languages* (2022), [arXiv:2211.14613](https://arxiv.org/abs/2211.14613). Field: Logic / Proof Mining / Optimization.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Open Problem 2 What is the decidability status of this problem for families Mf , SM2 , IS ?

## Result

Answered for M_f and SM_2 (decidable), open for IS (paper.pdf). The problem: decide whether L = Sub(alpha) for an almost periodic infinite word alpha. For L in M_f: if L is finite, no; otherwise effective pumping gives a nonempty w with w^n in Sub(L) for all n, and by Istrate's Theorem 1 the answer is yes iff L = Sub(w^+). L subset Sub(w^+) is decidable (closure under intersection with regular sets plus decidable emptiness); Sub(w^+) subset L is decidable because Sub(w^+) is a finite union of bounded sets s w* t and the length sets of L intersect s w* t are effectively semilinear. This avoids the undecidable general equality test with regular languages. SM_2 is contained in M_f (simple matrix grammars have finite index). Relies on standard properties of finite-index matrix languages (Dassow-Paun) that are cited, not reproved here. IS (internal contextual with choice) is not closed under intersection with regular sets; open.

## Files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.

## Replay

Run from this folder:

```bash
none (proof in paper.pdf)
```
