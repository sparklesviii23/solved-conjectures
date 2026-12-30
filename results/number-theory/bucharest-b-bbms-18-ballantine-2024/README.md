# B-BBMS-18: Conjecture 18

**Status: PROVED**

Source: Cristina Ballantine, George Beck, Mircea Merca, Bruce E. Sagan, *Elementary symmetric partitions* (2024), [arXiv:2409.11268](https://arxiv.org/abs/2409.11268). Field: Number Theory & Combinatorics.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> For n ≥ 0 and k ≥ 2, Δ^{k−1} m4(ImP_k[n, n+1]) = m2(P(n)) + m4(P[n, n+1]), ... , Δ^{k−1} m_p(ImP_k(n)) = m_p(P(n)) [six identities].

## Result

All six identities are proved for every k ≥ 2 and n ≥ 0 when images are counted with multiplicity, by a generating function argument that also gives a formula for every part size c. With distinct images, the identities are checked for k = 2, 3, 4 up to index 32; for k ≥ 3 that reading is not proved.

## Files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Replay

Run from this folder:

```bash
python3 -I code/check18.py
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
