# OV Question 47.63: answers by part and reading

Source: Ornea–Verbitsky, arXiv:2208.07188 v6, Question 47.63 (l. 34309–34333). Not peer
reviewed. Independent check: check.md (every headline answer upheld).

**Conventions.**
* "K = L^a" means reading (W): K_M ≅ L^a ⊗ (unitary flat) holomorphically, i.e. a
  holomorphic volume form Ω̃ on the universal cover with |γ*Ω̃/Ω̃| = χ^{−a}. The strict
  reading has no unitary twist.
* The intended sign, from the header of part 1 and from parts 3–4, is a < 0. The model is
  the Hopf manifold, which is transversally Fano.
* Part 2's literal "Ric = α d^cθ, α < 0" is equivalent to K = L^{+|α|}, the opposite sign.
* **Gauges.** In the *preferred gauge*, π*ω = dd^cφ/φ. In the *conformal-class reading*,
  ω is any metric in a conformal class that has a potential; this property is conformally
  invariant (OV l. 7696).
* **Factor 2.** The book's Def. 3.30 and its Ex. 31.24 differ by a factor of 2 in the
  exponent. proof.md uses Def. 3.30; counter.md uses Ex. 31.24, so a_counter = 2·a_proof.
  No sign and no answer depends on this.
* All LCK structures are assumed to have [θ] ≠ 0.

| Part | Reading (gauge; sign) | Answer | Proved in |
|---|---|---|---|
| 1 | ω₀ = d^cθ of the given metric fixed; Ric = −αω₀; any real α | **Yes**: exists, unique | proof.md Thm 1A |
| 1 | Einstein type Ric(ω′) = −α d^cθ′; α < 0 as stated (transversally Fano) | **No** in general: Tot°(K_X)/λ^ℤ, X = Bl_p P². Not unique on Hopf manifolds | proof.md Thm 1B(ii) |
| 1 | Einstein type; α > 0 (sign reversed) | **Yes**: exists, unique (transverse Aubin–Yau) | proof.md Thm 1B(i) |
| 2 | preferred gauge; literal sign α < 0 (K = L^{\|α\|}) | **Yes**: ω is Vaisman | proof.md Thm 2 |
| 2 | conformal-class reading; literal sign α < 0 | **No** at metric level | proof.md Prop 2′; counter.md Prop 3 |
| 2 | manifold level, dim 2; literal sign α < 0 | **Yes**: M carries a Vaisman metric | counter.md Rem 3′ |
| 2 | preferred gauge; sign of parts 3–4 (Ric = +α d^cθ, α > 0) | **No** at metric level: φ_ε = \|z\|² + ε Re z₁² on (ℂⁿ∖0)/⟨2⟩ | proof.md Remark §3; check.py Ex5.3 |
| 2 | conformal-class reading; sign of parts 3–4 | **No**, even at manifold level: non-diagonal Hopf H_A | counter.md Prop 2 |
| 2 | preferred gauge, manifold level; sign of parts 3–4 | **Open** | — |
| 3 | K = L^{−α}, α > 0 (W); dim_ℂ M = 2 | **Yes**: M is a Hopf surface and carries an LCK potential. Whether the given ω has one is not decided | counter.md Thm 4; proof.md Thm 3 |
| 3 | K = L^{−α}, α > 0 (W); dim ≥ 3 | **Open**: OT manifolds, Inoue-type examples, blow-ups and Kato manifolds all fail the hypothesis | counter.md §5; proof.md §4 |
| 3 | sign flipped, K = L^{+α} (strict) | **No**: Inoue S⁺ with t real has K_M ≅ L and no potential | counter.md Ex 6 |
| 4 | K = L^{−α}, α > 0 (strict, hence also W); LCK with potential | **No**: H_A = (ℂⁿ∖0)/⟨λ(I+N)⟩, λ real, N ≠ 0 nilpotent | counter.md §1; proof.md Thm 4 |

## Replay

```
cd state/jobs/bucharest-unsolved/solve/OV47-63
python3 -I counter_check.py   # 15 checks, ALL PASS
python3 -I check2.py          # C1–C5, ALL PASS
python3 -I check.py           # Lemma2 PASS (3e-8), Ex5.3 PASS
```

All three were rerun on 2026-12-23 after the second check fixes. All pass.
