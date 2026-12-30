# ANALYSIS-22: Section 5 (gap question)

## An explicit series and error bound for the interior multipolar Hardy gap

**Pomirleanu Vlad-Andrei** · **Proposed proof**

Several singularities in a domain change the best constant in Hardy’s inequality. An absolutely convergent series expresses the gap using information about the domain and the positions of the singularities. The truncation estimate specifies how much error remains after finitely many terms.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/1402.5933) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Cristian Cazacu, *New estimates for the Hardy constants of multipolar Schrödinger operators* (2014), [arXiv:1402.5933](https://arxiv.org/abs/1402.5933). Field: Analysis / PDE / Operator Algebras.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> We have seen in bounded domains with interior singularities that there is a gap between µ (Ω) and µ⋆ (RN ) = (N − 2)2 /n2 when n ≥ 3. It would be very interesting to determine ⋆ that gap explicitly.

## Earlier result

Section 5 gap question (interior poles, N >= 3, n >= 3) settled in precise form; no closed formula in Ω exists. With µ0 = (N−2)^2/n^2 and µω = (N−2)^2/(4n−4): for each fixed pole configuration, the set of values of µ*(Ω) over bounded connected domains containing the poles is exactly (µ0, µω], so the gap µ* − µ0 ranges exactly over (0, (N−2)^2(n−2)^2/(4n^2(n−1))]; the top value is reached by thin star domains (small balls joined by thin tubes). µ*(Ω) is the zero of the ground-state energy of −Δ−µV, or µω when that energy stays >= 0; µ* is attained iff µ* < µω. The weak Hardy inequality holds at µω itself. Correction to the paper: µ*(R^N) = µ0 is attained, by Π|x−a_i|^{-(N−2)/n}, when n >= 3. Large balls: µ*(B_R) = µ0 + (N−2)|S^{N−1}|R^{2−N}/∫Vφ^2 + o(R^{2−N}). Open: whether every configuration has a ball with µ* = µω (seen numerically only).

## Earlier verification

Run from this folder:

```bash
read proof.md; cd code && python fem_ball.py && python integrals.py; independent_checks/*.py
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
