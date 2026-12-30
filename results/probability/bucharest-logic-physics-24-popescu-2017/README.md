# LOGIC_PHYSICS-24: Conjecture 2

**Status: DISPROVED**

Source: Ionel Popescu, *Free Functional Inequalities on the Circle* (2017), [arXiv:1511.05274](https://arxiv.org/abs/1511.05274). Field: Probability & Potential Theory.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Conjecture 2. For the case Q ≡ 0, LSI(1/2) is true.

## Result

False. For 2πf = 1 + a cos x + c cos 2x one has I − 2E = c(c + a²)/4, negative for −a² < c < 0. Example a = 7/10, c = −1/4: I/E = 262/139 < 2. LSI(1/2) fails arbitrarily close to the uniform measure. Numerically the best constant is at most 0.462.

## Files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Replay

Run from this folder:

```bash
cd code && python3 -I simple.py && python3 -I verify.py && python3 -I direct.py
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
