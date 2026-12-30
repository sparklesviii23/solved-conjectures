# OV47-63: Question 47.63

## Canonical weight, signs and descent from an elliptic alteration

**Pomirleanu Vlad-Andrei** · **Partial result**

The canonical bundle records how complex volume forms change between coordinate charts. Its behavior constrains which locally conformally Kähler geometries can occur. The argument treats the case where algebraic dimension is one below complex dimension and separates the remaining higher-dimensional question.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/2208.07188) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Liviu Ornea, Misha Verbitsky, *Principles of Locally Conformally Kähler Geometry (v6), Chapter 47* (2024), [arXiv:2208.07188](https://arxiv.org/abs/2208.07188). Field: Complex & Differential Geometry.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Let (M, ω, θ) be a Vaisman manifold with trivial canonical bun- dle. From Theorem 32.2 it follows that any volume form on M can be realized as the volume form of a Vaisman metric with (M, ω ′ , θ′ ) with the Lee class [θ′ ] proportional to [θ]. The volume form on a complex manifold determines its Ricci curvature (Definition 41.10). Then Theorem 32.2 implies that a Vaisman manifold with trivial canonical bundle admits a unique Vaisman metric with a given Lee class and Ricci curvature equal to any given exact (1, 1)-form. The Kähler ana- logue of this statement is the Calabi–Yau theorem for c1 (M ) = 0. What about c1 (M ) negative? Let L be the weight bundle of a Vaisman manifold, and suppose KM = L⊗α , where α ∈ R<0 . 1. Let ω0 = dc θ be the standard transversally Kähler form Will M admit a Vaisman metric ω such that the Ricci curvature of ω is −αω0 ? We expect that the answer is affirmative: the same as for Kähler–Einstein manifolds with anti-ample canonical bundle, there exists a unique Vaisman metric ω on M that satisfies Ricω = −αω0 . It should follow from a transversal version of the Aubin–Calabi–Yau theorem ([El]) and the same argument as used to prove Theorem 32.2. 2. Would a similar result hold for other LCK manifolds? Suppose (M, ω, θ) is an LCK manifold with potential that satisfies Ricω = αdc θ, α ∈ R<0 . Is it Vaisman? 3. Let (M, ω, θ) be an LCK manifold, and L its weight bundle. Suppose that L−α = KM , when α ∈ R>0 . Will it imply that M is LCK with potential? 4. 

## Earlier result

Signs: with the book's conventions K_M = L^a gives Ric = -a d^c(theta) + (1/2) dd^c u, so a < 0 is the transversally Fano case. Part 1: with omega_0 fixed, a Vaisman metric with the same Lee class and Ric = -a omega_0 exists and is unique for every real a (Theorem 32.2); in the Einstein reading it fails for a < 0 (Tot(K_X) minus zero section mod Z, X = Bl_p P^2; Hopf manifolds give infinitely many solutions) and holds uniquely for a > 0 (transverse Aubin-Yau). Part 2: yes for metrics dd^c(phi)/phi with the literal sign; no for conformal changes, and no with the sign of parts 3-4 (non-diagonal Hopf). Part 3: yes in dimension 2 (such surfaces are Hopf surfaces); open in dimension >= 3, where the families checked are excluded: a volume form with Ric <= 0 rules out the hypothesis (Lemma N), covering all Oeljeklaus-Toma manifolds and almost abelian solvmanifolds; for compact quotients G/Gamma with left-invariant complex structure and invariant Lee class the answer is yes for every unimodular G: an invariant LCK structure with a < 0 is Vaisman (Theorem R2.5), and for solvable G the case a < 0 cannot occur (Theorem R2.6, Conjecture S of the write-up); all Kato manifolds give yes (a non-trivial modification makes the hypothesis impossible, since no cover then carries a nowhere-zero holomorphic n-form; a trivial one gives a Hopf manifold); yes whenever a Gauduchon LCK metric has holomorphic Lee field (such a metric is Vaisman); on G/Gamma without invariant Lee class the problem reduces to a closed holomorphic 1-form sigma (sigma = 0 gives yes); the S^1-criterion is proved from first principles (a holomorphic field zeta with L_zeta omega = 0 and theta(zeta) != 0 gives an explicit LCK potential, Theorem R5.3), so every compact torus action that moves |Omega| gives yes; the closed-1-form statement (V) holds on every manifold that carries some LCK metric with potential (b_1 = 1, Theorem R5.1, using the Ornea-Verbitsky embedding theorem), so any counterexample to (V) is a counterexample to part 3; yes when the Gauduchon metric is in the Ricci gauge (Theorem R5.7, with a new integral identity); for n >= 3 the answer is yes exactly when M has a holomorphic circle action whose orbits have weight != 1 (Theorem R6.4; one direction uses the cited embedding theorem); every LCK structure on a holomorphic bundle with primary Hopf fibre has a potential (Theorem R6.11); quotients of (C^m minus 0) x X with X compact Kähler of dimension >= 2 carry no LCK metric; remaining in dimension >= 3: the general non-homogeneous case, in particular manifolds without holomorphic vector fields; the sign-flipped version fails for Inoue S^+. Part 4: no, non-diagonal Hopf manifolds A = lambda(I+N).

## Earlier verification

Run from this folder:

```bash
read answers.md, proof.md, counter.md, part3_higher.md, part3_round2.md to part3_round4.md, part3_round5_S1.md, part3_round5_V.md and part3_round5_main.md and part3_round6.md; python counter_check.py && python check2.py && python ot_check.py && python round2_check.py 6 30 4 1 1 && python r3_check.py && python r4_check.py && python r5_S1_check.py && python r5_V_check.py && python r5_main_check.py && python r6_check.py
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
