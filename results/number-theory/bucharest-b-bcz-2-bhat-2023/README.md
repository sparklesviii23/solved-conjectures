# B-BCZ-2: Problem 1

**Status: PARTIAL**

Source: Raghavendra N. Bhat, Cristian Cobeli, Alexandru Zaharescu, *Filtered rays over iterated absolute differences on layers of integers* (2023), [arXiv:2309.03922](https://arxiv.org/abs/2309.03922). Field: Number Theory & Combinatorics.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Let P ≥ 0 and C ≥ 1 be integers. Find u ∈ L(N), for some N ≥ 1, such that the sequence {H_n(u)}_{n≥1} of layers of the helicoid H(u) has exactly P + C distinct layers, grouped in a precycle of length P, and followed by the endless repetition of a cycle of length C.

## Result

Proved here: C is always a power of 2, so Problem 1 has no solution otherwise; and for C = 2^k, k ≤ 11, every P ≥ 0 is realised (drift lemma + certificates code/cert.py, cert2.py). A sequence with C = 2^17 was found. Open: whether every power of 2 occurs as a cycle length.

## Files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.
