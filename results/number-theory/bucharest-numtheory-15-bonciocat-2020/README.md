# NUMTHEORY-15: Conjecture (Section 1, attributed to Dujella)

## Regular extensions cannot solve any of the eight exceptional cases

**Pomirleanu Vlad-Andrei** · **Partial result**

In a Diophantine quadruple, multiplying any two entries and adding a fixed number must give a square. An identity rules out the usual regular fourth entries for every nonsquare parameter. A separate exact search treats other extensions of bounded triples without putting a size limit on the fourth entry. The general conjecture remains open.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/2010.09200) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Nicolae Ciprian Bonciocat, Mihai Cipu, Maurice Mignotte, *There is no Diophantine $D(-1)$--quadruple* (2020), [arXiv:2010.09200](https://arxiv.org/abs/2010.09200). Field: Number Theory & Combinatorics.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Conjecture. There exists no D(n)–quadruple for n ∈ {−4, −3, −1, 3, 5, 8, 12, 20}.

## Earlier result

Partial results; no exceptional n settled outright besides those in the source. Proved: no D(n)-quadruple for n = 2 mod 4; every element of a D(12)-quadruple is even and halving is a bijection onto D(3)-quadruples, so the cases n = 12 and n = 3 are equivalent (same argument for all n = 12 mod 16, and for n = -4 it proves the source's remark reducing D(-4) to D(-1)); a D(8)-quadruple has at least three odd elements, all congruent mod 8, and at most one even element (2-adic valuation 2 or 3); for n = -3 and 5 all elements are 2 mod 4; for n = 3 at most one element is even (and it is 2 mod 4); a D(5)-quadruple gives a D(20)-quadruple, and a D(20)-quadruple has at most two odd elements with even elements 4 mod 8; 3-adic and 5-adic structure lemmas; and no congruence argument alone can settle any case (a_i = u + iM is a quadruple modulo every M). Evidence: no quadruple with maximal element <= 10^8 for any of n = -3, 3, 5, 8, 12, 20, and none of the rare triples found extends with a fourth element <= 10^18. Open: n = -3, 3, 5, 8, 20 (12 is equivalent to 3).

## Earlier verification

Run from this folder:

```bash
read answer.md; see its replay section (dquad.c, ext.c, local_check.py, brute_check.py)
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
