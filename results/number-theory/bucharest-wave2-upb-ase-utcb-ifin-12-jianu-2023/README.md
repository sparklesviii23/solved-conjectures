# WAVE2_UPB_ASE_UTCB_IFIN-12: Open problem 3 (Section 6)

**Status: PROVED**

Source: Marilena Jianu, *On the Roots of a Family of Polynomials* (2023), 10.3390/fractalfract7040339. Field: Number Theory & Combinatorics.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> [Context, from the abstract: a special family of polynomials containing the reliability polynomials of networks created by series-parallel compositions; its root set lies in the two disks of radius the golden ratio φ centred at 0 and 1, and its closure contains two disks centred at 0 and 1 of radius slightly greater than 1.] Some interesting open problems arise naturally: • The real roots are proved to be in (−φ, 0] ∪ [1, 1 + φ), and the points −φ and 1 + φ are proved to be limit points. Is the set of real roots dense in [−φ, 0] ∪ [1, 1 + φ]?

## Result

Yes. The real roots are dense in [−φ,0] ∪ [1,1+φ]. The roots 1+(2^{1/n}−1)^{1/m} (m odd) are dense in [1,2]; the map y ↦ 1+√y keeps the root set and pushes the dense range up to the fixed point 1+φ; z ↦ 1−z gives the left interval.

## Files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Replay

Run from this folder:

```bash
python3 -I code/check.py
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
