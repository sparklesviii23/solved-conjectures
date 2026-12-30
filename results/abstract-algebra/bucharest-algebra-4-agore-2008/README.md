# ALGEBRA-4: Problem 2

## A factor-map test for rebracketing crossed products

**Pomirleanu Vlad-Andrei** · **Criterion and reduction**

Combining three groups in two stages raises a question about the order of the construction. A test on the three original groups detects when the parentheses can be moved. When the test succeeds, the same maps recover the multiplication rules for the new grouping.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/0805.4077) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: A. L. Agore, G. Militaru, *Crossed product of groups. Applications* (2008), [arXiv:0805.4077](https://arxiv.org/abs/0805.4077). Field: Algebra & Yang-Baxter.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Let H, G and K be three groups and (H, G, α, f) and (H#^f_α G, K, β, g) two crossed systems. Under what circumstances do two crossed systems (G, K, β′, g′) and (H, G#^{g′}_{β′} K, α′, f′) and an isomorphism of groups (H#^f_α G)#^g_β K ≅ H#^{f′}_{α′}(G#^{g′}_{β′} K) exist?

## Earlier result

Criterion via the source's Theorem (E = H #_alpha^f G iff H is isomorphic to a normal subgroup with quotient isomorphic to G): for E = (H # G) # K, the required systems and isomorphism exist iff E has a normal subgroup N isomorphic to H such that E/N has a normal subgroup isomorphic to G with quotient isomorphic to K. A checkable sufficient condition: the weak action of K on H # G maps H x {1} into itself; then H is normal in E, (H#G)/H = G is normal in E/H with quotient K, so E = H # (G # K). This is close to a restatement and gives no condition purely in terms of (alpha, f, beta, g) beyond the sufficient one.

## Earlier verification

Run from this folder:

```bash
(argument only)
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
