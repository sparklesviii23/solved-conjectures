# ALGEBRA-63: Conjecture 4.4

**Status: DISPROVED**

Source: Andreea I. Bordianu, Mircea Cimpoeaş, *Comparing Hilbert depth of I with Hilbert depth of S/I. III* (2024), [arXiv:2407.04759](https://arxiv.org/abs/2407.04759). Field: Commutative Algebra.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Let d ≥ 0 be an integer and let I ⊂ S = K[x1, . . . , xn] be a squarefree monomial ideal with hdepth(S/I) = q. If q < q(d) or n < n(d) then hdepth(S/I) ≥ hdepth(I) − d + 1. [sic as printed; Remark 4.5 reads it as hdepth(I) ≥ hdepth(S/I) − d + 1. n(d), m(d) = smallest integers with hdepth(S/I_{n(d),m(d)}) − hdepth(I_{n(d),m(d)}) = d, q(d) = hdepth(S/I_{n(d),m(d)})]

## Result

False for d = 1 (in the reading of Remark 4.5). A squarefree monomial ideal with 31 generators in 9 variables has hdepth(S/I) = 6 and hdepth(I) = 5, although n = 9 < n(1) = 10 and q = 6 < q(1) = 7. It also contradicts Theorem 2.8 of part II (arXiv:2404.04646); the proof of its Lemma 2.6 uses an inequality in the wrong direction. Exhaustive scan: the true thresholds for d = 1 are n = 9, q = 6.

## Files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Replay

Run from this folder:

```bash
python3 -I code/check_hdepth.py code/realize_9.log && clang -O3 -o fv code/fv.c && ./fv 9
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
