# OV47-14: Question 47.14

## Finite free quotients and invariant Lee classes

**Pomirleanu Vlad-Andrei** · **Partial result**

A finite group action on a locally conformally Kähler manifold need not visibly preserve a chosen metric. Preserving its Lee cohomology class suffices for the descent argument. The case of first Betti number one is settled by a sign argument. The unresolved step is whether a suitable invariant class must always exist.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/2208.07188) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Liviu Ornea, Misha Verbitsky, *Principles of Locally Conformally Kähler Geometry (v6), Chapter 47* (2024), [arXiv:2208.07188](https://arxiv.org/abs/2208.07188). Field: Complex & Differential Geometry.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Let G be a finite group acting freely and holomorphically on a compact LCK manifold M . When M is Vaisman, the quotient M/G is also Vais- man; if M is LCK with potential, M/G is LCK with potential (Exercise 29.25). For a general LCK manifold, the answer is not immediately clear. It is not hard to see that M/G admits an LCK structure if G preserves the Lee class. Does the quotient M/G admit an LCK structure without this assumption?

## Earlier result

Q47.14 (free finite quotient M/G of a compact LCK manifold LCK without G preserving the Lee class?). Reduction: M/G is LCK iff the Lee set 𝓛(M) ⊂ H^1(M,R) meets H^1(M,R)^G; so the answer is yes whenever 𝓛(M) has a nonempty convex G-invariant subset (Kähler type, Vaisman, LCK with potential in dim >= 3, OT (s,1), Inoue S^0). New: yes for every compact complex surface — on a non-Kähler surface all Gauduchon degree maps are positive multiples of one linear form λ on H^1 that is positive on every Lee class and invariant under finite-order biholomorphisms, so for b1 = 1 every finite group acts trivially on H^1 (Hopf, Inoue, Kato), and for b1 >= 3 M/G is non-Kähler with κ >= 0, hence LCK. In any dimension with b1 = 1 the answer is yes under condition (★) (no Gauduchon metric has [d^c ω^{n−1}] = 0), and without (★) when no element acts by −1 (e.g. |G| odd). Open: dim >= 3 with b1 >= 2.

## Earlier verification

Run from this folder:

```bash
read proof.md
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
