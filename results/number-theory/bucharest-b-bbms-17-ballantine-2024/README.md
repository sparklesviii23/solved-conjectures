# B-BBMS-17: Conjecture 17

**Status: PROVED**

Source: Cristina Ballantine, George Beck, Mircea Merca, Bruce E. Sagan, *Elementary symmetric partitions* (2024), [arXiv:2409.11268](https://arxiv.org/abs/2409.11268). Field: Number Theory & Combinatorics.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> If p is prime then r_{p,1}(n) − r_{p,2}(n) = 0 if p | n, 1 otherwise.

## Result

Proved. For a prime p, pre_k(λ) is p-regular if and only if λ is p-regular. With the injectivity of pre_2 (S. J. Li, arXiv:2508.00971), r_{p,1}(n) − r_{p,2}(n) counts the p-regular partitions of n of length 1, which is 1 if p does not divide n and 0 otherwise.

## Files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Replay

Run from this folder:

```bash
python3 -I code/check17.py
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
