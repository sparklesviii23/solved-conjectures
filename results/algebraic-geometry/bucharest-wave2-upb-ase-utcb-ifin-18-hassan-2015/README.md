# WAVE2_UPB_ASE_UTCB_IFIN-18: Open problem (§4.5)

**Status: PROVED**

Source: Z. A. H. Hassan, C. Udriste, V. Balan, *Geometric properties of reliability polynomials* (2015), [arXiv:1507.02122](https://arxiv.org/abs/1507.02122). Field: Algebraic Geometry.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> We further consider in R5 the constant level algebraic hypersurfaces of the reliability polynomial (the equi-reliable hypersurfaces): c = R1 R4 + R2 R5 + R2 R3 R4 − R1 R2 R3 R4 − R1 R2 R4 R5 − R2 R3 R4 R5 + R1 R2 R3 R4 R5 . (4.2) Open problem. How many straight lines are included in each equi-reliable hypersurface? As an example, the constant level zero hypersurface contains the linear varieties OR3 R4 R5 : R1 = 0, R2 = 0; OR1 R3 R5 : R2 = 0, R4 = 0; OR2 R3 : R1 = 0, R4 = 0, R5 = 0.

## Result

Infinitely many, on every level set. On R4 = 0 the polynomial reduces to R2·R5, so for each a ≠ 0 the plane {R2 = a, R4 = 0, R5 = c/a} lies in {F = c}; the lines form a family of dimension at least 3. For 0 < c ≤ 1 infinitely many meet [0,1]^5. The full variety of lines is not computed.

## Files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Replay

Run from this folder:

```bash
python3 -I code/check_lines.py
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
