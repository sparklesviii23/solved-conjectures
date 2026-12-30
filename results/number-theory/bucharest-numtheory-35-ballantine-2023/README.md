# NUMTHEORY-35: Conjecture 4

**Status: DISPROVED**

Source: Cristina Ballantine, Mircea Merca, *$6$-regular partitions: new combinatorial properties, congruences, and linear inequalities* (2023), [arXiv:2302.01253](https://arxiv.org/abs/2302.01253). Field: Number Theory & Combinatorics.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Conjecture 4. For n, k ⩾ 0, (i) Σ_{j=0}^{3k} ρ_j b6(n − j(j + 1)/2) ⩾ β_n, with strict inequality if n ⩾ (3k + 1)(3k + 2)/2; (ii) Σ_{j=0}^{3k+2} ρ_j b6(n − j(j + 1)/2) ⩽ β_n; with strict inequality if n ⩾ (3k + 2)(3k + 3)/2.  [β_n = (−1)^m if n = m(3m − 2), m ∈ Z, else 0.]

## Result

As printed, the strictness in part (ii) fails for every k (equality for T_{3k+2} ≤ n < T_{3k+3}; e.g. k = 0, n = 3: 3 − 4 + 1 = 0 = β_3). Proved: part (i) as stated, and part (ii) with upper index 3k+1 and the printed threshold.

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

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
