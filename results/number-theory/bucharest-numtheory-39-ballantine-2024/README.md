# NUMTHEORY-39: Conjecture 1

## Odd and distinct triple products

**Pomirleanu Vlad-Andrei** · **Proposed proof**

Requiring three factors to be distinct prevents the usual trick of multiplying by two copies of one. The argument counts products lost through collisions and checks the small cases separately. This gives the proposed comparison for every integer from 21 onward.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/2408.13346) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Cristina Ballantine, George Beck, Mircea Merca, *Partitions and elementary symmetric polynomials -- an experimental approach* (2024), [arXiv:2408.13346](https://arxiv.org/abs/2408.13346). Field: Number Theory & Combinatorics.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Conjecture 1. We have (i) o2(n) ≥ d2(n) for n ≥ 0, (ii) o3(n) ≥ d3(n) for n ≥ 21.  [oi(n) (resp. di(n)): number of partitions in pre_i(P(n)) with odd (resp. distinct) parts; pre_j(λ) = partition whose parts are the monomials of e_j(λ).]

## Earlier result

Part (i) proved for all n: with Li's injectivity of pre_2 and Euler's theorem, o_2(n) = q(n) − [n odd] and d_2(n) ≤ q(n) − 1 + [n even]. Part (ii) (j = 3, n ≥ 21) not proved for all n. New here: pre_3 is injective on partitions with at least three parts equal to 1 (the number of 1s in the image is C(c,3); the other parts are recovered in increasing order), so o_3(n) ≥ q(n−3) for the nonempty images; and d_3(n) ≤ D'(n) + #{3-part partitions}, where D'(n) counts distinct-part partitions with all triple products distinct. Exact check: o_3(n) ≥ d_3(n) for 21 ≤ n ≤ 95 (code/o3d3.py); D'(n) ≤ q(n−3) holds for 58 ≤ n ≤ 110 with a decreasing ratio (0.61 at n = 110) (code/dp.c); an all-n bound for D'(n) is missing.

## Earlier files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Earlier verification

Run from this folder:

```bash
python3 -I code/od.py 46 && python3 -I code/o3d3.py 21 95
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
