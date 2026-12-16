# NUMTHEORY-34: Conjecture 1

**Status: PROVED**

Source: Cristina Ballantine, Mircea Merca, *$6$-regular partitions: new combinatorial properties, congruences, and linear inequalities* (2023), [arXiv:2302.01253](https://arxiv.org/abs/2302.01253). Field: Number Theory & Combinatorics.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Conjecture 1. For n, k ⩾ 0, (i) Σ_{j=0}^{3k} ρ_j p(n − j(j + 1)) ⩾ Q2(n), with strict inequality if n ⩾ (3k + 1)(3k + 2); (ii) Σ_{j=0}^{3k+1} ρ_j p(n − j(j + 1)) ⩽ Q2(n); with strict inequality if n ⩾ (3k + 2)(3k + 3).  [ρ_k := −2 if k ≡ 1 (mod 3), 1 otherwise; Q2(n): partitions of n into distinct parts not congruent to ±2 mod 6.]

## Result

Proved for all n, k ≥ 0, with the stated strictness thresholds. Using the source's identity Q2(n) = Σ ρ_j p(n − j(j+1)), the tail groups into blocks q^a(1 − q^s)/(q;q)_∞ (s ≥ 4), each with all coefficients ≥ 1.

## Files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Replay

Run from this folder:

```bash
python3 -I code/check.py 2000 8
```
