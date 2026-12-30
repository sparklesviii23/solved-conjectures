# B-BBMS-19ii: Conjecture 19(ii)

**Status: PROVED**

Source: Cristina Ballantine, George Beck, Mircea Merca, Bruce E. Sagan, *Elementary symmetric partitions* (2024), [arXiv:2409.11268](https://arxiv.org/abs/2409.11268). Field: Number Theory & Combinatorics.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> For n ≥ 0, χ(ImB_2(n)) = A126236(n).

## Result

Proved for all n >= 2 (A126236 undefined for n <= 1). chi(ImB_2(n)) = floor(log2 n) + floor(log2(2n/3)) (direct argument), and Hickerson's 2006 OEIS conjecture A126236(n) = floor(log2 n) + floor(log2(2n/3)) is proved here for every tie rule: a forced pairing phase (merged weights 3m with height 1 + nu_2(m)) followed by a FIFO phase on a strictly increasing list with max < sum of the two smallest; a case analysis on n mod 3 and the position of 2^{a+1} gives the formula. Arnav Garg (arXiv:2606.09321) reduced this part to Hickerson's conjecture; an independent proof was announced by K. Szewczyk. Checks: Huffman with four tie rules n <= 2000, proof recipe n <= 20000.

## Files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Replay

Run from this folder:

```bash
python3 -I code/huffman_proof_check.py
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
