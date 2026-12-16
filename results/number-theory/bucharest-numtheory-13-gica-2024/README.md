# NUMTHEORY-13: Strong Conjecture

**Status: PARTIAL**

Source: Alexandru Gica, *Class numbers, Ono invariants and some interesting primes* (2024), [arXiv:2401.10930](https://arxiv.org/abs/2401.10930). Field: Number Theory & Combinatorics.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Strong Conjecture: If n > 163 is a positive integer, there exist the positive integers a, b such that n = a + b, the length Ω(ab) is an even number and any prime divisor of ab is smaller than n/4.

## Result

Checked for all 164 ≤ n ≤ 10^8. Proved for every n > 163 except possibly n ∈ {p, 2p, 3p} with p in an explicit set R of primes (p ≡ 3 mod 4 and nine Legendre symbol conditions; about 1.6% of primes, contains 163). The proof uses Gica's weak theorem and diagonal forms of idoneal discriminants.

## Files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Replay

Run from this folder:

```bash
cd code && clang -O3 -o gica gica.c && ./gica 100000000 && python3 -I forms.py && python3 -I cover.py 300000
```
