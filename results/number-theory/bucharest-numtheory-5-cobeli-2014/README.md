# NUMTHEORY-5: Open problem (Section 1)

## A closed arithmetic formula for the Farey-chain constant

**Pomirleanu Vlad-Andrei** · **Proposed proof**

A lattice count associated with neighboring Farey fractions eventually becomes constant. The proposed formula computes that constant using a fixed number of arithmetic operations, including powers and floors. The price is that the intermediate integers can be very large.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/1411.1321) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Cristian Cobeli, Alexandru Zaharescu, *On the geometry behind a recurrent relation* (2014), [arXiv:1411.1321](https://arxiv.org/abs/1411.1321). Field: Number Theory & Combinatorics.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Open problem. We leave open the question of whether there exists a closed formula for C(r) for all r, or at least for r large enough.  [C(r): eventual constant value of δr(n) − ... ; first values C(1)=0, C(2)=3, C(3)=15, C(4)=41, C(5)=84, C(6)=153, C(7)=247, C(8)=367, C(9)=523, C(10)=721, ..., C(20)=5761.]

## Earlier result

An exact formula for every r >= 1 is proved: C(r) = sum_{D=3}^{r+1} (r+2-D) N(D) - (r-1), equivalently C(r+2) - 2C(r+1) + C(r) = N(r+3), where N(D) counts, over all orders Q, the gaps of the cyclic Farey sequence F_Q between consecutive fractions of denominator exactly Q that contain exactly D - 1 fractions; each gap length has an explicit floor/gcd formula and only Q <= 8 r^3 contribute, so C(r) is a finite explicit sum. The proof also shows that delta_r(n) is eventually constant. The formula reproduces the published C(1..20) (now all rigorous) and gives C(21..399), e.g. C(100) = 703171. Proved further: the sharp bound Q <= 6g - 11 (so C(1..999) are rigorous), and C(r) ~ c r^3 with c = pi^4 M/54 = 0.69348763..., M an explicit series of sieve densities. Open: whether C(r) is eventually a quasi-polynomial; this happens only if the explicit constant kappa = 4.1609258... is rational with kappa P^2 an integer for the period P, and no rational with denominator below 988 lies in the certified bracket, so any period is at least 32.

## Earlier verification

Run from this folder:

```bash
read formula.md and round3.md; see their replay sections (r2_* and r3_* scripts)
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
