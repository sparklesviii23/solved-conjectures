# ALGEBRA-65: Remark 3.3 (open statement)

**Status: DISPROVED**

Source: Ana Agore, Alexandru Chirvasitu, *On the category of Hopf braces* (2025), [arXiv:2503.06280](https://arxiv.org/abs/2503.06280). Field: Algebra & Yang-Baxter.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> [3, Theorem 3.1] states that the category of Hopf braces is complete and although we do not know whether the statement itself is correct, we point out that there is a flaw in the proof of the aforementioned result. To be more precise, the construction of products provided in the proof of [3, Theorem 3.1] works only for cocommutative Hopf braces and therefore it only implies the completeness of said category.

## Result

The category of Hopf braces is not complete (char k != 2). For Sweedler's 4-dimensional Hopf algebra H4, the trivial brace T = (H4, ., .) and the op brace O = (H4, ., .^op) have no product: if Q were one, the cones (id, unit-counit), (unit-counit, id) and (id, q), with q: g -> g, x -> 0, give elements a, beta, xi of Q, and the map (p2 (x) p1) Delta_Q, which is multiplicative for both products, sends the brace defect D(a, beta, xi) to 4 gx (x) gx, which is not 0. So pullbacks fail too (k is terminal), and by the paper's Corollary 3.2(2) the category is neither cocomplete nor locally presentable; the completeness theorem quoted in Remark 3.3 is false. Also: a Coalg-limit of braces need not be a brace (exact witness), and equalizers exist. Characteristic 2 is not covered.

## Replay

Run from this folder:

```bash
read counter.md and proof_reflect.md; python c_hand_check.py && python c_certificate.py && python reflect_check.py
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
