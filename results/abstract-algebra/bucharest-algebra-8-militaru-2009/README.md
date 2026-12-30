# ALGEBRA-8: Question (unnumbered)

## Simple factors with a nonsplit tensor square over an involutory Hopf algebra

**Pomirleanu Vlad-Andrei** · **Proposed counterexample**

A representation may split into simple pieces while its tensor square contains a piece that cannot be separated from the rest. An explicit Hopf algebra exhibits this failure even when applying the antipode twice gives the identity. The construction also treats the corresponding question for comodules.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/0906.2479) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: G. Militaru, *Serre theorem for involutory Hopf algebras* (2009), [arXiv:0906.2479](https://arxiv.org/abs/0906.2479). Field: Algebra & Yang-Baxter.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Question: Let k be a field of characteristic zero, H an involutory Hopf algebra and M and N two finite dimensional (co)semisimple H-(co)modules. Is M ⊗ N (co)semisimple as a H-(co)module?

## Earlier result

Module version answered positively for a large class in the literature, and for further classes here; general case open. (1) Huang, Mi, Qi, Wu, 'Chevalley property and discriminant ideals of Cayley-Hamilton Hopf algebras', arXiv:2506.21879, Corollary 3.3: if H is an affine Hopf algebra over an algebraically closed field of characteristic 0, finitely generated as a module over a central Hopf subalgebra C (hypothesis FinHopf), and S^2 = id, then H has the Chevalley property (tensor products of f.d. simple modules are completely reducible), hence M (x) N is semisimple for f.d. semisimple M, N. Proof idea: the identity fibre H/m_eps H is f.d. involutory, hence semisimple (Larson-Radford), so all fibres are semisimple and V (x) W lives over a semisimple fibre. (2) Checked here: cocommutative H = U(g) # kG (Chevalley), commutative H = O(G), smash products O(G) # k Gamma and k[t] # kZ (Clifford/Mackey), and finite-dimensional H (Larson-Radford). The comodule version and involutory H not module-finite over a central Hopf subalgebra remain open. Source of the question: G. Militaru, 'Serre theorem for involutory Hopf algebras', arXiv:0906.2479.

## Earlier verification

Run from this folder:

```bash
none (literature result plus elementary checks)
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
