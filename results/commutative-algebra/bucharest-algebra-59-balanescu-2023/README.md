# ALGEBRA-59: Conjecture 3.4

**Status: PROVED**

Source: Silviu Bălănescu, Mircea Cimpoeaş, *On the Hilbert depth of certain monomial ideals and applications* (2023), [arXiv:2306.11015](https://arxiv.org/abs/2306.11015). Field: Commutative Algebra.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> With the above notations, we have hdepth(I) = ⌊(N + r)/2⌋. [I = (x_1..x_{n1}) ∩ (x_{n1+1}..x_{n1+n2}) ∩ ··· ∩ (..x_N) ⊂ K[x_1..x_N], N = n_1+···+n_r; floor brackets lost in PDF text, read from the proved upper bound hdepth(I) ≤ (N+r)/2]

## Result

Proved for all r and all n_i: hdepth(I) = ⌊(N+r)/2⌋. The alternating sums β_k are coefficients of (1−u)^{−E}·Π P_{n_i}(u); after pairing the even n_i, every factor has nonnegative coefficients. With the source's upper bound (Theorem 3.3) this gives equality.

## Files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Replay

Run from this folder:

```bash
python3 -I code/lemma_check.py && python3 -I code/hd.py 16 && python3 -I code/fast.py 45
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
