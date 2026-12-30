# 250 · Yao, Conjecture 2.7.7 - Inverse projection of fine mixed subdivisions along an edge

**Status: Proved**

Every prescribed lift of the unmixed simplices can be realized over the given fine mixed subdivision. The result holds in every dimension in the question.

One edge of the projected simplex gives an order for the labels. Each required position depends only on earlier labels in this order. A permutation can therefore be built one label at a time. Yao’s wedge construction with this permutation gives the required triangulation of the product of two simplices.

- [Question and reference](problem.md)
- [Written proof](paper.pdf) and [TeX source](paper.tex)
- [Finite check](verify.py) and [recorded output](verification.txt)

Run `sh verify.sh` here with Python 3. The check covers all 23,548 systems of predecessor subsets and ranks for a fixed order on one to five labels. The geometric argument is in the written proof.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
