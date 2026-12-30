# B-BBMS-16: Conjecture 16

**Status: DISPROVED**

Source: Cristina Ballantine, George Beck, Mircea Merca, Bruce E. Sagan, *Elementary symmetric partitions* (2024), [arXiv:2409.11268](https://arxiv.org/abs/2409.11268). Field: Number Theory & Combinatorics.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> The value of r_{d,2}(n) − r_{d,3}(n) for d = 2, 3, 4, and 5 [is given by the table: periodic in n mod 2, 6, 4, 10; e.g. n≡0: ⌊(n+2)/4⌋, 2⌊n/6⌋, ⌊n/4⌋, 3⌊n/10⌋].

## Result

False as stated. The d=5 column fails at n=2 (value 1, table 0). With distinct images, the d=2,3,4 columns fail at n=31, 14, 16 because pre_3 is not injective, e.g. pre_3(25,3,3)=pre_3(15,15,1)=(225). With images counted with multiplicity, the d=2,3,4 columns are true for all n, and the d=5 column is true after a shift of one row (proof in the note).

## Files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Replay

Run from this folder:

```bash
python3 -I code/check16.py && python3 -I code/twopart.py
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
