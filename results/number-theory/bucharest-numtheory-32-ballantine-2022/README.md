# NUMTHEORY-32: Conjecture 1

**Status: PROVED**

Source: Cristina Ballantine, Mircea Merca, Cristian-Silviu Radu, *Parity of 3-regular partition numbers and Diophantine equations* (2022), [arXiv:2212.09810](https://arxiv.org/abs/2212.09810). Field: Number Theory & Combinatorics.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Conjecture 1. Let m be a positive integer such that m ≡ 1 (mod 24) and all prime divisors of m are congruent to 1, 5, 7, 11 modulo 24. With the above notation we have N2(m) = 2^{B(m)+k} · (2^{n−B(m)+1} + 4 · (−1)^{n−B(m)})/3 = (2^{n+k+1} + 2^{B(m)+k+2} · (−1)^{n−B(m)})/3.  [N2(m): number of primitive solutions of x^2 + 216y^2 = m; m = p1^{a1}···pk^{ak} q1^{b1}···qn^{bn} with pi ∈ P, qi ∉ P; B(m) := |{bi : bi ≡ 0 (mod 3)}|; P = primes p with x^2 + 216y^2 = jp primitively solvable for some j ∈ {1,4,8}.]

## Result

Proved. The form class group of discriminant −864 is (Z/2)² × Z/3; for m ≡ 1 mod 24 every primitive ideal of norm m lies in the principal genus, so it is principal iff its Z/3-component vanishes. P is exactly the set of primes in ambiguous classes, and counting sign choices gives the conjectured formula. Checked for all 7757 admissible m ≤ 300000.

## Files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Replay

Run from this folder:

```bash
python3 -I code/forms864.py && python3 -I code/check_2212_09810.py
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
