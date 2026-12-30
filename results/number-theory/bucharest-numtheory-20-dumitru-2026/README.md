# NUMTHEORY-20: Section 13 'Further questions' (Laurberg's conjecture restated)

## Counting nonzero Delannoy residues at every prime power

**Pomirleanu Vlad-Andrei** · **Proposed proof**

Delannoy numbers count paths that can move horizontally, vertically or diagonally. The report counts which entries remain nonzero after division by a prime power. The eventual counting factor has degree one less than the exponent for odd primes and is constant for powers of two.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/2611.17358) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Bogdan Dumitru, Mihai Prunescu, *Automatic $n$-dimensional recurrences over finite $p$-groups with negative predecessor coordinates* (2026), [arXiv:2611.17358](https://arxiv.org/abs/2611.17358). Field: Number Theory & Combinatorics.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Laurberg [2, Section 10.3, Eq. (10.49)] conjectures that, for every prime p and every e ≥ 1, the number of nonzero residues modulo p^e in the square of side p^r is eventually the corresponding count modulo p times a polynomial in r of degree e − 1. The exact-degree assertion requires an exception at p = 2 when e > 1. ... For p = 3 and e = 3, Theorem 12.1 establishes the eventual formula predicted by Laurberg.

## Earlier result

New certified cases of Laurberg's conjecture: e = 2 for p = 3, 5, 7, 11, each with a linear multiplier (e.g. N_9(r) = 8^r(63+6r)/64 for r >= 2, N_25(r) = 21^r(8683+1696r)/9261 for r >= 2); the source's case p = 3, e = 3 is reproduced (same 1362 states, same formula). Method: Christol-type automaton of numerators P/Q^{p^{e-1}} mod p^e, Moore minimisation, and an exact check that (x - c_p)^e annihilates the count sequence on S consecutive terms (S = minimal state count). The general conjecture is open.

## Earlier files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Earlier verification

Run from this folder:

```bash
python3 -I code/dela.py 5 2
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
