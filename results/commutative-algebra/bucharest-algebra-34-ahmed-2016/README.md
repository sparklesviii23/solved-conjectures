# ALGEBRA-34: Question 16

**Status: DISPROVED**

Source: Malik Tusif Ahmed, Tiberiu Dumitrescu, *Domains with invertible-radical factorization* (2016), [arXiv:1612.01477](https://arxiv.org/abs/1612.01477). Field: Commutative Algebra.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Is every one-dimensional ISP-domain an SP-domain ?

## Result

No: there is a one-dimensional ISP-domain that is not an SP-domain. Let E be the lattice-ordered group of bounded integer sequences that are even at all but finitely many places, and D a Bezout domain with group of divisibility E (Krull-Jaffard-Ohm-Kaplansky). The maximal ideals of D correspond to the points of the Stone-Cech compactification of N (value a(n) at n, (lim_q a)/2 at a free ultrafilter q); every localisation is a DVR, so D is one-dimensional and almost Dedekind. Nonzero ideals correspond to their valuation profiles, products add profiles, and radical ideals are the indicator functions of closed sets. Every proper ideal is a principal ideal (profile 2 floor(phi/2)) times a finite product of radical ideals, so D is ISP; the element with value 2 at every n is not a product of radical ideals, so D is not SP.

## Replay

Run from this folder:

```bash
read answer.md (written proof; no computation)
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
