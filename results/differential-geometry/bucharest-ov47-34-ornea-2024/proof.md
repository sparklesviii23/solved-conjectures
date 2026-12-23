# OV47-34 — Ornea–Verbitsky, Questions 47.34 and 47.35 (book arXiv:2208.07188, v6.0)

Date: 2026-12-23. Sources: the book text `papers/2208.07188.txt` only (Ch. 14–16, 32, 33, 37, 47)
and Lemma E of `solve/GEOMETRY-20/solve_65.md`. No literature search was done.
External facts used from memory are listed in §6.

## 0. Verdict

* **Q47.34: answered yes for dim_C M ≥ 3.** Let M be a compact LCK manifold with potential
  and κ(M) ≥ 0. Then M is Vaisman, and every Vaisman metric on M is quasi-regular.
  The proof is elementary once the book's structure theory is granted. It also repairs a
  gap in Remark 47.33 (see §5).
* **Q47.35, literal reading (all LCK manifolds): answered no.** Blow up a point of a
  quasi-regular Vaisman manifold of non-negative Kodaira dimension. The result is LCK
  (Thm 37.16), it is not Vaisman (Exercise 7.5, proved in §4), and κ is unchanged.
* **Q47.35 restricted to LCK manifolds with potential: yes for dim ≥ 3.** This is the
  Theorem below.
* **Gap: dim_C M = 2.** The algebraic-cone theorem (Thm 14.16) needs dim ≥ 3 (book,
  Remark 16.17). A route through the Kodaira classification and Belgun's results is
  sketched in §5.3 but not checked.

## 1. Set-up and quantifiers

M is a compact complex manifold, dim_C M = n ≥ 3, and M admits an LCK metric with potential.
By Thm 12.30 we may take the potential proper. The complex structure is unchanged, and the
conclusions depend only on the complex structure.

Plurigenera: P_k(M) = dim H^0(M, K_M^{⊗k}). κ(M) ≥ 0 means that P_k(M) ≠ 0 for some k ≥ 1.

Structure (Thm 14.16 and its proof):
* M = M̃/⟨γ⟩, where M̃ is the Kähler Z-cover.
* There is a γ-equivariant embedding M̃ ↪ C^N∖0, with γ ↦ A ∈ GL(N), a linear contraction
  (all eigenvalues |α| < 1).
* W := M̃ ∪ {0} is a closed affine subvariety of C^N, and W∖0 = M̃ is a connected manifold.
  So W is irreducible.
* We may assume that W spans C^N. In the book the ambient space is V^*, for a γ-invariant
  space V of γ-finite functions. A linear form on V^* that vanishes on W is an element of V
  that vanishes on W, so it is 0.

G_A ⊂ GL(N) is the Zariski closure of ⟨A⟩. It is a commutative algebraic group. It preserves
W (W is Zariski closed and A-stable) and fixes 0, so it acts on W∖0.

Facts about G_A:
* (F1) G_A^0 = T × U, where T is a torus and U is a vector group. G_A/G_A^0 is finite, and
  G_A = ⟨A⟩·G_A^0.
* (F2) Jordan–Chevalley: A = A_s A_u, with A_s, A_u ∈ G_A. If A_u ≠ 1, write A_u = exp(𝒩)
  with 𝒩 nilpotent and 𝒩 ≠ 0. Then the group {exp(t𝒩) : t ∈ C} ≅ G_a is the Zariski closure
  of ⟨A_u⟩, so it lies in U ⊂ G_A^0.
* (F3) A *positive cocharacter* λ: C^* → T exists. This means that, in a basis e_i of C^N
  diagonalising T, λ(c)e_i = c^{w_i}e_i with every w_i > 0.
  Proof: S^m ∈ T for some m ≥ 1, where S = A_s. Let χ_i ∈ X(T) be the weight of e_i.
  The map ℓ(χ) := −log|χ(S^m)| is R-linear on X(T)⊗R, and ℓ(χ_i) > 0 because the
  eigenvalues of A^m have modulus < 1. Approximate ℓ by a rational point of Y(T)⊗Q, which
  keeps the finitely many strict inequalities, then clear denominators. (This is the
  argument of Thm 14.16 made explicit.)
* Every g ∈ G_A commutes with A, so it descends to a biholomorphism of M. Hence G_A^0 acts
  holomorphically on M by a connected complex Lie group.

Vaisman criterion (Thm 16.14, Cor 16.15): M is Vaisman if and only if A is semisimple.
Quasi-regular: the leaves of the canonical foliation Σ = ⟨θ♯, Iθ♯⟩ are compact (§10–11).

## 2. Theorem

**Theorem.** Let M be compact LCK with potential, dim_C M ≥ 3, with A and G_A as above.

(a) If dim G_A ≥ 2, then H^0(M, K_M^{⊗k}) = 0 for all k ≥ 1, so κ(M) = −∞.

(b) If dim G_A = 1, then M is Vaisman, and every Vaisman metric on M is quasi-regular.
Moreover, M has a finite cover M_m = (W∖0)/⟨λ(c_0)⟩ that is an elliptic orbifold fibration
over the projective orbifold X = (W∖0)/λ(C^*), and κ(M) = κ(X, K_X + Δ) by Lemma A of
solve_65.

**Corollary (Q47.34, and Q47.35 for LCK with potential).** If κ(M) ≥ 0, then dim G_A = 1.
So M is Vaisman and quasi-regular. In particular, an LCK manifold with potential that is
not Vaisman, or is Vaisman but irregular, has κ = −∞. (Irregular Vaisman forces
dim G_A ≥ 2, by (b).)

The converse fails: diagonal Hopf manifolds with A scalar have dim G_A = 1 and κ = −∞.

## 3. Proof

### 3.1 Invariance (Lemma E of solve_65)

**Lemma E.** A connected complex Lie group H acting holomorphically on a compact complex
manifold M acts trivially on each H^0(M, K^{⊗k}).

*Proof.* Set N(s) = ∫_M |s|^{2/k}. It is continuous, positively homogeneous of degree 2/k,
and positive for s ≠ 0. So {N ≤ 1} is a compact neighbourhood of 0, and it is invariant
under the holomorphic representation ρ of H. Hence ρ(H) is bounded. For each X in the Lie
algebra, z ↦ ρ(exp zX) is a bounded entire map, so it is constant by Liouville. ∎

Let σ ∈ H^0(M, K^{⊗k}), and let σ̃ be its pull-back to W∖0. By Lemma E applied to
H = G_A^0, we get g^*σ̃ = σ̃ for every g ∈ G_A^0.

### 3.2 Degeneration lemma

**Lemma C.** Let σ̃ ∈ H^0(W∖0, K^{⊗k}) and x ∈ W∖0. Let g_j ∈ GL(N) preserve W∖0 and
satisfy g_j^*σ̃ = σ̃. Assume:
1. g_j x → y ∈ W∖0;
2. sup_j ‖g_j‖ < ∞;
3. there is v ∈ T_xW, v ≠ 0, with g_j v → 0.

Then σ̃(x) = 0.

*Proof.* Complete v to a basis v, v_2, …, v_n of T_xW and set w = v∧v_2∧…∧v_n ≠ 0.
For z ∈ W∖0, let ‖σ̃(z)‖ be the norm of σ̃(z) on (Λ^n T_zW)^{⊗k}, using the metric induced
from C^N. It is continuous, so it is bounded near y. By invariance and Hadamard's inequality,

|σ̃(x)(w^{⊗k})| = |σ̃(g_j x)((g_j v ∧ g_j v_2 ∧ … ∧ g_j v_n)^{⊗k})|
              ≤ ‖σ̃(g_j x)‖ · (|g_j v| · Π_i ‖g_j‖ |v_i|)^k → 0. ∎

"Generic x" below means x in a non-empty Zariski-open subset of W, given by the
non-vanishing of some linear maps. Such maps are non-zero on W because W spans C^N.
If σ̃ ≢ 0, the set {σ̃ ≠ 0} is a dense open subset of the connected manifold W∖0, so it
contains a generic x. Hence it suffices to find, for generic x, a sequence g_j ∈ G_A^0 as in
Lemma C. Then σ̃ ≡ 0, so σ = 0.

### 3.3 Case U ≠ 1 (A not semisimple)

Let λ be as in (F3). Let V_w be the λ-weight spaces (w > 0). They are preserved by
u_t := exp(t𝒩), because G_A is commutative. Let x_w be the component of x in V_w.
Let D_w = max{j : 𝒩^j|_{V_w} ≠ 0}, for V_w ≠ 0. Then:

* Since 𝒩 ≠ 0, some D_w ≥ 1. Set r := max_w D_w/w > 0.
* For real t → +∞, set g_t := λ(t^{-r})u_t ∈ G_A^0.
* ‖(g_t z)_w‖ ≤ C t^{−rw}(1+t)^{D_w}|z|, so ‖g_t‖ is bounded.
* g_t x → y, where y_w = 𝒩^{D_w}x_w/D_w! if D_w = rw, and y_w = 0 otherwise.
  For generic x, 𝒩^{D_{w*}}x_{w*} ≠ 0 at a weight w* where the maximum is attained,
  so y ≠ 0. Since W is closed and G_A^0-stable, y ∈ W∖0.
* v := 𝒩x is tangent to the curve u_t x ⊂ W, and v ≠ 0 for generic x.
  g_t v = λ(t^{-r})𝒩u_t x has w-component of size O(t^{−rw}(1+t)^{D_w−1}) = O(1/t), so g_t v → 0.

Lemma C applies.

### 3.4 Case U = 1 and dim T ≥ 2 (A semisimple, dim G_A ≥ 2)

T ⊂ GL(N) acts faithfully and diagonally, with weight set Ξ ⊂ X(T). Faithfulness means Ξ
generates X(T). The cocharacter λ ∈ Y(T) is positive on Ξ. So the cone C = R_{≥0}Ξ is
strictly convex, rational, and of full dimension dim T ≥ 2.

Choose a facet F of C. Then F ≠ 0, F is generated by Ξ∩F ≠ ∅, and Ξ ⊄ F. Let ν ∈ Y(T)
be its primitive inner normal: ⟨χ,ν⟩ ≥ 0 on Ξ, with equality exactly on Ξ∩F.

For t → 0, set g_t := ν(t) ∈ T ⊂ G_A^0. Then:

* ‖g_t‖ ≤ 1 for |t| ≤ 1.
* g_t x → y := (orthogonal projection of x onto ⊕_{χ_i∈F} C e_i). For generic x, y ≠ 0,
  so y ∈ W∖0.
* v := (d/dt)|_{t=1} ν(t)x = Σ⟨χ_i,ν⟩x_i e_i is tangent to W, and v ≠ 0 for generic x.
  g_t v = Σ⟨χ_i,ν⟩t^{⟨χ_i,ν⟩}x_i e_i → 0.

Lemma C applies.

By (F1), dim G_A ≥ 2 implies U ≠ 1 or dim T ≥ 2. This proves (a).

### 3.5 Proof of (b)

Suppose dim G_A = 1. Then G_A^0 = λ(C^*) is a torus. A_u ∈ G_A and A^m ∈ G_A^0 for
m = |G_A/G_A^0|, so A_u^m = (A^m)_u = 1. A unipotent element of finite order is 1, so
A_u = 1 and A is semisimple. By Cor 16.15, M is Vaisman.

Write A^m = λ(c_0). Since A^m is a contraction, |c_0| < 1. Set M_m = (W∖0)/⟨λ(c_0)⟩; it is
an m:1 cover of M.

* M_m embeds in the diagonal Hopf manifold H = C^N∖0/⟨λ(c_0)⟩, which is Vaisman (Thm 16.3).
* By Prop 16.18, the leaves of Σ_H are the orbits of e^{C log|λ(c_0)|} = λ(C^*).
* W∖0 is λ-stable, so the Lee field of H is tangent to M_m. Hence the induced Vaisman
  structure on M_m has Lee field equal to that of H, and its leaves are λ(C^*)-orbits.
  These are compact, since λ(C^*)/⟨λ(c_0)⟩ is an elliptic curve up to finite stabilisers.
* Let g be any Vaisman metric on M, pulled back to M_m. By Prop 32.1, the Lee field is fixed
  by the complex structure up to a real factor. So Σ_g lifts to the same foliation by
  compact leaves, and its leaves on M are compact images of these.

The formula κ(M) = κ_orb(X) is Lemma A of solve_65, with ζ the generator of λ(S^1). ∎

## 4. Q47.35 for general LCK manifolds: counterexample

Let X be projective with κ(X) ≥ 0 (for example K_X ample), dim X = n−1 ≥ 1, and let L be
ample on X. Then M = (Tot(L^{−1})∖0)/⟨q⟩, with 0 < |q| < 1, is a regular Vaisman manifold:
a principal elliptic bundle over X. Here K_M = π^*K_X. By Lemma E applied to the
elliptic-curve action, sections of K_M^k are fibre-invariant, so P_k(M) = P_k(X) and
κ(M) = κ(X) ≥ 0. (This is also Lemma A with Δ = 0.)

Let M̌ = Bl_p M. Then:
* M̌ is LCK by Thm 37.16 [Tr, Vu1].
* κ(M̌) = κ(M) ≥ 0, since plurigenera are bimeromorphic invariants.
* M̌ is not Vaisman (Exercise 7.5). Proof: compact complex submanifolds of a Vaisman
  manifold are Vaisman, with the Lee field tangent to them (quoted in the proof of
  Thm 16.14). The Lee field of a Vaisman metric has constant non-zero length, so it would
  give a nowhere-vanishing vector field on E ≅ P^{n−1}. This is impossible, because
  χ(P^{n−1}) = n ≠ 0.

So the literal Q47.35 has a negative answer. Remark 12.9 says M̌ has no LCK potential,
which is consistent with the Theorem.

A possible repaired version is still open: is every *minimal* LCK manifold with κ ≥ 0
(with no holomorphic bimeromorphic contraction, Q47.26) Vaisman?

## 5. Remarks

### 5.1 The gap in Remark 47.33
Remark 47.33 argues that X is uniruled, so κ(M) = −∞. This uses κ(K_X) = −∞. But the
correct invariant is κ(K_X + Δ), with orbifold boundary Δ (Lemma A of solve_65; Exercise
33.24 gives only κ(M) ≤ κ(X)), and uniruledness of X alone does not give κ(K_X + Δ) = −∞.
The degeneration argument of §3.4 replaces this step. It works on the smooth manifold W∖0
and never uses the orbifold X.

### 5.2 Why the hypotheses enter
* Lemma E needs compactness of M, which gives G_A^0-invariance.
* Lemma C needs a degeneration inside G_A^0 that has a limit in W∖0 *and* collapses one
  tangent direction. When G_A^0 = λ(C^*), the only degenerations go to the apex 0, or to
  ∞ when the exponent is negative. That is why case (b) survives, and κ can be ≥ 0 there.

### 5.3 Dimension 2 (gap)
Thm 14.16 is not available for surfaces. A plausible route:
* A compact LCK surface is non-Kähler, so b_1 is odd.
* By the Kodaira classification, κ ≥ 0 with b_1 odd means a Kodaira surface (κ = 0) or a
  properly elliptic surface with b_1 odd (κ = 1), possibly blown up.
* An LCK surface with potential should be minimal (Remark 12.9 / Thm 37.24 style).
* Belgun shows these surfaces are Vaisman, and the canonical foliation should be the
  elliptic fibration.

None of this is checked here.

## 6. External facts used (from memory, not re-proved)

* Jordan–Chevalley decomposition in linear algebraic groups.
* Structure of connected commutative algebraic groups over C: torus × vector group.
* The Zariski closure of ⟨u⟩, for unipotent u ≠ 1, is exp(C log u).
* The faces of a rational polyhedral cone are rational and generated by generators.
* Bimeromorphic invariance of plurigenera.
* χ(P^{n−1}) = n, and the Poincaré–Hopf obstruction.

Book results used: Thm 12.30, 14.16 (with proof), 16.3, 16.14, Cor 16.15, Prop 16.18,
Prop 32.1, Thm 37.16, Remark 12.9; Exercise 7.5 (proved in §4).

## 7. Next tests

* Re-derive Prop 32.1's use in §3.5 for the pulled-back metric. It is short, but it is the
  only place where quasi-regularity of an *arbitrary* Vaisman metric is claimed.
* Settle dim 2 (§5.3).
* Optional sanity check: on a concrete non-diagonal Hopf manifold and a cone over P^1 × C
  with a unipotent A, verify symbolically that λ-weight-0 G_a-invariant k-canonical forms
  vanish.

## Corrections still to be made
M1: n >= 3 enters through Thm 13.21. M2: replace Prop 16.18 by Thm 16.3 + Thm 15.15. M3: cite Thm 7.34(i). M4: cite Thm 7.34(iii) in §4.
M5: dim 2 closed in dim2.md; update §0, §5.3, §6.
