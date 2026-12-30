# ALGEBRA-55: Conjecture 4.1

**Status: DISPROVED**

Source: Mircea Cimpoeaş, Alexandru F. Radu, *On the monomial algebra associated to the monomial characters of a finite group* (2022), [arXiv:2205.13597](https://arxiv.org/abs/2205.13597). Field: Algebra & Yang-Baxter.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Let G := SL(2, 2^n), the special linear group of order 2, over F_{2^n}. Then: R_G = K[x_1, x_1 x_{2^{n−1}+2}, x_{2^{n−1}+3}, · · · , x_{2^n+1}, u_2, . . . , u_{2^{n−1}+1}, v, w] ⊂ K[x_1, . . . , x_{2^n+1}], where u_k = (x_2 x_3 · · · x_{2^n+1})/x_k for 2 ≤ k ≤ 2^{n−1} + 1, v = x_2 x_3 · · · x_{2^{n−1}+1} and w = v · x_{2^{n−1}+2}. In particular, the group G is almost monomial.

## Result

Conjecture 4.1 fails for n = 6. For L = SL(2,4) < G = SL(2,64), the monomial character 1_L^G = 1 + St + (21 degree-65 characters once, 10 twice) + (26 of the 32 degree-63 characters once) is in M(G) (GAP 4.16.1, code/sl64.g). It is not a nonnegative integer combination of the conjectured generators: the degree-63 coordinates force 31D + 32(eps+zeta) = 26, which has no nonnegative integer solution (code/member.py). A character-table computation shows the same obstruction for every n = 3m with m >= 2.

## Files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Replay

Run from this folder:

```bash
cd code && gap -q sl64.g && python3 -I member.py
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
