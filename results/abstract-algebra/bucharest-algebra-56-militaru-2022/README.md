# ALGEBRA-56: Question 3

**Status: DISPROVED**

Source: G. Militaru, *On the structure and classification of Bernstein algebras* (2022), [arXiv:2203.13627](https://arxiv.org/abs/2203.13627). Field: Algebra & Yang-Baxter.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Let · be a given 4-algebra structure on k^n. Is the set BO(k^n, ·)/≈ non-empty and does it have at most n + 1 elements?

## Result

Question 3 has a negative answer on both parts (k infinite, char k != 2, as in the source). (i) BO can be empty: the 7-dimensional 4-algebra N7 with basis a, b, s1, s2, s3, c, w and products a.a = s1, a.b = s2, b.b = s3, a.s1 = b.s3 = c, s1.s3 = -2w, s2.s2 = w has no Bernstein operator over any field of characteristic != 2 (the c-coefficient of x^2.Omega(x) = 0 forces Omega(a), Omega(b) into N^2, then Omega(s3) = s3 + tw, and x = a + s3 gives x^2.Omega(x) = -2w != 0); so no Bernstein algebra has this barideal. (ii) The bound n + 1 fails: the 5-dimensional 4-algebra N5 (e1.e2 = e2.e2 = z1, e1.e3 = e3.e3 = z2) has infinitely many classes of Bernstein operators over every infinite field, separated by the invariant [0 : a^2 : (a+1)^2]; N4 (e1.e2 = w, e3.e3 = w) has infinitely many over Q (invariant c modulo squares). Positive side: BO is non-empty whenever N^2.N^2 = 0. Gröbner checks and an independent second check confirm each claim.

## Replay

Run from this folder:

```bash
read answer.md; python -I r2_empty.py && python -I r2_classes.py
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
