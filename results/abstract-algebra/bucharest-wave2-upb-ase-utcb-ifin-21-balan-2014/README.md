# WAVE2_UPB_ASE_UTCB_IFIN-21: Question (end of §3)

**Status: DISPROVED**

Source: Adriana Balan, *On Hopf adjunctions, Hopf monads and Frobenius-type properties* (2014), [arXiv:1411.2236](https://arxiv.org/abs/1411.2236). Field: Algebra & Yang-Baxter.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> In view of the previous remark, it seems natural to ask the following question: For a linearly distributive adjunction (U, V ) ⊣ (R, L) between monoidal categories, is it always the case that not only U and V are strong monoidal, but also that (U, V ) is a degenerate linearly distributive functor, in the sense that U and V are isomorphic as (strong) monoidal functors (in the spirit of [30])? Notice that [2, Proposition 15] gives a positive answer, under the additional assumption that the categories involved are autonomous.

## Result

Negative answer. Between thin monoidal categories (ordered monoids) C = {e,a} (a^2 = a, discrete) and D = {e,b,z} (b^2 = b, z absorbing, b <= z), the maps U(a) = b, V(a) = z, R = L (b,z -> a) form a linearly distributive adjunction (U,V) -| (R,L); U and V are strong monoidal but U(a) != V(a), so U and V are not isomorphic. In a thin category all coherence conditions hold automatically and the axioms become inequalities, checked mechanically; an exhaustive search finds 12 such examples on ordered monoids of size <= 3. Consistent with the known positive answer for autonomous categories.

## Files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Replay

Run from this folder:

```bash
python3 -I code/example.py
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
