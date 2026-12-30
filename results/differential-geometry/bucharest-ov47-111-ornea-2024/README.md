# OV47-111: Question 47.111

**Status: DISPROVED**

Source: Liviu Ornea, Misha Verbitsky, *Principles of Locally Conformally Kähler Geometry (v6), Chapter 47* (2024), [arXiv:2208.07188](https://arxiv.org/abs/2208.07188). Field: Complex & Differential Geometry.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Let B be a Mall bundle on a Hopf manifold M . If B is non- resonant, B admits a flat holomorphic connection (Theorem 27.32). However, the non-resonance condition is not always necessary. For example, if B is a line bundle, it also admits a flat holomorphic connection (Proposition 27.29). In fact we have no example of a Mall bundle that does not admit a holomorphic connection. Do all Mall bundles admit a holomorphic connection?

## Result

Answered negatively (paper.pdf): not every Mall bundle admits a holomorphic connection. On the classical Hopf surface (C^2 minus 0)/<z -> a z>, 0 < |a| < 1, the Mall bundle with automorphy factor M(z) = [[mu1, z1^2],[0, mu2]], mu1 = mu2 a^2, has none. A holomorphic connection d + Gamma must satisfy M Gamma = (A^* Gamma) M + dM; degree by degree, the (2,1), (1,1), (2,2) entries force Gamma_21 = Gamma_11 = Gamma_22 = 0 (|mu1 a^{k+1}| < |mu2|, |a| < 1), and the (1,2) entry in degree 1 reads (mu1 - mu2 a^2) Gamma_12,1 = 2 z1 dz1 != 0, impossible. Exact check over Q (a = 1/2, mu2 = 1, mu1 = 1/4): the system is inconsistent; control with non-resonant mu1 = 1/3 is solvable (code/check.py, code/control.py).

## Files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Replay

Run from this folder:

```bash
cd code && python3 -I check.py && python3 -I control.py
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
