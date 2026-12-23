# Ornea–Verbitsky Question 47.28 — status: DISPROVED in general (dim 3), PROVED for point contractions (all of dim 2)

Source: Ornea–Verbitsky, *Principles of locally conformally Kähler geometry*, arXiv 2208.07188 v6,
Question 47.28 (text line ~33850):

> Let M be a compact LCK manifold, and φ : M → M′ a holomorphic, bimeromorphic map
> [onto a compact complex manifold M′]. Is M′ also LCK? It should not always be LCK.

Conventions (book): LCK = Hermitian ω with dω = θ∧ω, θ closed (Definition 3.16; θ exact, i.e.
globally conformally Kähler, is allowed). "Strict LCK" = Lee class [θ] ≠ 0 (Ch. 47 preamble).
IGCK subvariety Y ⊂ M: j*[θ] = 0 (Definition 37.20). Book results used as black boxes:
Theorem 37.27 ([OVV1]): blow-up of an LCK manifold along a smooth compact IGCK submanifold is LCK,
with Lee class pulled back (its proof keeps c*g outside a neighbourhood of the exceptional set).

Quantifiers. Negative answer: ∃ compact strict-LCK M (dim_C 3) and ∃ holomorphic bimeromorphic
φ: M → M′, M′ a compact complex manifold, such that M′ admits **no** LCK metric (strict or GCK).
Positive answer: ∀ compact LCK M, ∀ holomorphic bimeromorphic φ: M → M′ onto a compact complex
manifold which is biholomorphic over M′∖S with S finite, M′ is LCK. In particular ∀ such φ in dim_C 2.

---

## Theorem A (counterexample, dim_C M = 3)

Let H = (C³∖0)/⟨z ↦ 2z⟩ (Hopf 3-fold, strict LCK, ω = dd^c|z|²/|z|²), x ∈ H, N = Bl_x H,
E ≅ P² the exceptional divisor. Pick in E a line C₁ and a smooth conic C₂ meeting transversally
in two points p ≠ q. Let M′ be Hironaka's modification of N along C₁ ∪ C₂:

* over N∖{q}: blow up C₁, then the strict transform of C₂ ("A-order");
* over N∖{p}: blow up C₂, then the strict transform of C₁ ("B-order");
* glue over N∖{p,q}, where C₁, C₂ are disjoint and both orders give Bl_{C₁⊔C₂} canonically.

Let E_q^B ⊂ M′ be the strict transform (in the B-order) of the fibre over q of the first exceptional
divisor (a smooth P¹), and M := Bl_{E_q^B} M′, φ: M → M′ the blow-down. Then

1. M′ is a compact complex manifold, and φ is holomorphic and bimeromorphic;
2. M is a compact **strict** LCK manifold;
3. M′ admits **no** LCK metric (in particular, it is neither Kähler nor GCK).

So the answer to Question 47.28 is **no**.

### Proof

**(1) M′ is a compact complex manifold.** The two pieces P_A → N∖{q}, P_B → N∖{p} are proper
holomorphic and agree over N∖{p,q}. The glued space is Hausdorff: points in different fibres are
separated by preimages of disjoint open sets of N; points in one fibre lie in a single piece. It is
proper over the compact N, hence compact. φ is a blow-up along a compact smooth curve, so it is
holomorphic and bimeromorphic.

**Local toric model at q.** Near q choose holomorphic coordinates (x,y,z) with C₁ = {y=z=0} and
C₂ = {x=z=0}. (Straighten C₁; C₂ is then (f(s), s, g(s)) after a linear change that fixes the x-axis;
apply (x,y,z) ↦ (x−f(y), y, z−g(y)).) Everything is torus-invariant in C³. Write e₁, e₂, e₃ for the
rays of x, y, z. Blowing up the orbit closure of a smooth 2-cone (a,b) is the star subdivision at a+b.

* A-order (blow up V(e₂,e₃) = C₁, then V(e₁,e₃) = C₂′). Maximal cones:
  (e₁,e₂,e₂+e₃), (e₁,e₁+e₃,e₂+e₃), (e₃,e₁+e₃,e₂+e₃).
* B-order. Maximal cones: (e₁,e₂,e₁+e₃), (e₂,e₂+e₃,e₁+e₃), (e₃,e₂+e₃,e₁+e₃).

They share (e₃,e₁+e₃,e₂+e₃). The rest is the cone over the quadrilateral e₁, e₂, e₂+e₃, e₁+e₃,
with the relation e₁ + (e₂+e₃) = e₂ + (e₁+e₃). The A-order splits it along the diagonal
(e₁, e₂+e₃); the B-order splits it along (e₂, e₁+e₃). This is the Atiyah flop. The A-flopping curve
V(e₁,e₂+e₃) is E_q^A, the strict transform of the fibre over q of the first exceptional divisor.
The B-flopping curve V(e₂,e₁+e₃) is E_q^B. Star subdivision of either fan at
v = e₁+e₂+e₃ gives the same fan, with the unimodular cones (e₁,e₂,v), (e₂,e₂+e₃,v),
(e₁,e₁+e₃,v) and (e₁+e₃,e₂+e₃,v). Hence

  Bl_{E_q^A}(A-order) = Bl_{E_q^B}(B-order) over a neighbourhood of q,

and the identification is the identity on the dense torus. So it is compatible with all maps to N
and with the gluing over N∖{q}.

**(2) M is strict LCK.** Let N_A := blow-up of N along C₁, then along the strict transform C₂′,
done globally in the A-order. By the toric step, M ≅ Bl_{E_q^A} N_A: both equal N_A over N∖{q},
and both equal the common flop resolution near q. So M is obtained from H by blowing up, in turn,
a point, C₁ ≅ P¹, C₂′ ≅ P¹ and E_q^A ≅ P¹. Each center is compact, smooth and simply connected,
so H¹(center) = 0 and the center is IGCK. Theorem 37.27, applied four times, shows that M is LCK.
Its Lee class is the pullback of the Hopf Lee class, which is nonzero because pullback is injective
on H¹ for a surjective holomorphic bimeromorphic map. So M is strict LCK.

**(3) M′ is not LCK.** Write π: M′ → N.

*Homology relation.* Let ℓ₁ be the class of the π-fibre over a general point of C₁, and ℓ₂ the class
over a general point of C₂.

* Over N∖{q} (A-order), C₂′ meets the first exceptional divisor F₁ transversally in one point, over p.
  So the exceptional divisor D₁ over C₁ is Bl_{pt} F₁. Its fibre over p is the reduced cycle
  E_p^A + L_p^A, where L_p^A = D₁ ∩ D₂ is the fibre of the P¹-bundle D₂ → C₂′.
* D₁ → C₁∖{q} is a proper family over a connected base, so ℓ₁ = [E_p^A] + [L_p^A].
* D₂ → C₂′ is a P¹-bundle, so [L_p^A] = ℓ₂. Hence ℓ₁ = [E_p^A] + ℓ₂.
* Symmetrically, over N∖{p} (B-order): ℓ₂ = [E_q^B] + ℓ₁.

Hence [E_p^A] + [E_q^B] = 0 in H₂(π⁻¹(V), Z) for any neighbourhood V of C₁ ∪ C₂, because all the
families lie in π⁻¹(C₁∪C₂). This is Hironaka's argument, localised.

*The Lee form is exact near the curves.* Let V be a tubular neighbourhood of E ≅ P² in N, so
π₁(V) = 1. If Y is a compact connected submanifold of codim ≥ 2 in X, then π₁(Bl_Y X) = π₁(X).
(Reason: π₁(X∖Y) ≅ π₁(X), since Y has real codim ≥ 4. Also π₁(X̃∖Ỹ) → π₁(X̃) is onto, since the
exceptional divisor Ỹ has real codim 2.) Hence:

* φ⁻¹π⁻¹(V) ⊂ M is an iterated blow-up of V, so it is simply connected;
* φ⁻¹π⁻¹(V) = Bl_{E_q^B}(π⁻¹(V)), so π⁻¹(V) is simply connected too.

Suppose M′ carries an LCK form ω′ with Lee form θ′. Then θ′ = df on π⁻¹(V), and Ω := e^{−f}ω′ is a
Kähler form on π⁻¹(V). Therefore

 0 < ∫_{E_p^A} Ω + ∫_{E_q^B} Ω = ⟨[Ω], [E_p^A] + [E_q^B]⟩ = 0,

a contradiction. ∎

Remarks.
* Replacing H by P³ (or any projective 3-fold) gives the classical Hironaka pair: M projective, M′
  Moishezon and non-Kähler. Under the book's convention (Kähler ⊂ LCK) this alone answers the
  question negatively. Theorem A gives the strict-LCK version, which the question really asks for.
* M′ carries an LCK current, φ_*ω, so M′ is "LCK Fujiki class C" without being LCK, as the authors
  expected. The same pair gives M, an LCK manifold such that a blow-down of it along a smooth
  rational curve is not LCK.
* Higher dimensions (not written out): use Bl_x of an n-dimensional Hopf manifold, with C₁, C₂ in a
  P² ⊂ E ≅ P^{n−1}. The same relation ℓ₁ = ℓ′_p + ℓ₂ holds for lines in the P^{n−2} fibres. M needs
  a common smooth toric refinement by star subdivisions, centred over q. That step is unchecked.

---

## Theorem B (positive answer for point contractions; all surfaces)

Let (M, ω, θ) be compact LCK, M′ a compact complex manifold of dim n ≥ 2, and φ: M → M′ holomorphic
and bimeromorphic, biholomorphic over M′∖S with S finite. Then M′ is LCK, with Lee class
corresponding to [θ] under φ* (so strict iff M is strict).

**Corollary.** In complex dimension 2, Question 47.28 has a positive answer. The meromorphic inverse
φ⁻¹ has indeterminacy of codimension ≥ 2 in the smooth M′, i.e. a finite set S, and φ is
biholomorphic over M′∖S. Consequence: Bl_p(S⁺), with Belgun's non-LCK Inoue surface S⁺, is not LCK.
This is the the suggested claim (i), proved without averaging.

### Proof
Fix p ∈ S, a small coordinate ball B ∋ p, and F = φ⁻¹(p). If dim F = 0, then φ is finite of degree 1
over the normal B, hence biholomorphic over B. Assume dim F ≥ 1.

1. *θ is exact near F.* φ⁻¹(B)∖F ≅ B∖{p} is connected and simply connected (n ≥ 2). It is the
   complement of a proper analytic subset, so its π₁ surjects onto π₁(φ⁻¹(B)) = 1. Hence θ = df_p on
   φ⁻¹(B). With a cutoff χ ≡ 1 near the φ⁻¹(B̄′) (B′ ⋐ B, balls disjoint for different p), replace ω
   by e^{−Σχ f_p} ω. This is LCK (Remark 3.17), with Lee form θ − dΣχ f_p, and it is Kähler on each
   φ⁻¹(B′).
2. *Potential.* T := φ_*ω on B′ is a closed positive (1,1)-current, smooth and strictly positive on
   B′∖{p}. By the ∂∂̄-Poincaré lemma for currents on a ball, T = dd^c u with u psh. u is smooth on
   B′∖{p}, by elliptic regularity of u minus a local smooth potential.
3. *u(p) = −∞.* u∘φ is psh, and dd^c(u∘φ) = Ω + R, with R = 1_F·dd^c(u∘φ) ≥ 0 (here Ω = ω on
   φ⁻¹(B′)). Take a smooth point a of a positive-dimensional component of F. Near a, F is a
   submanifold Σ, and h := u∘φ − w is psh, with w a smooth local potential of Ω. If u(p) were finite,
   then h|_Σ = u(p) − w|_Σ would be finite and psh on Σ. But dd^c(h|_Σ) = −Ω|_Σ < 0, a contradiction.
   So u(p) = −∞. By upper semicontinuity, u(z) → −∞ as z → p.
4. *Gluing.* Take 0 < r₁ < r₂ < r₃ inside B′. Choose C with |z|² − C < u − 1 on {r₂ ≤ |z| ≤ r₃}
   (possible because u is continuous there). Shrink r₁ so that u < −C − 1 on {|z| < r₁}. The
   regularized maximum (Demailly) ũ := max_η(u, |z|² − C), with η < 1, is smooth and strictly psh.
   (dd^c max_η ≥ t·dd^c u + (1−t)·dd^c|z|², with t ∈ [0,1].) It equals |z|² − C near p and u near
   |z| = r₃.
5. Set ω′ := dd^c ũ on {|z| < r₃}, and ω′ := (φ⁻¹)*ω elsewhere. Set θ′ := (φ⁻¹)*θ, extended by 0
   over S (it vanishes on B′∖{p}). Then ω′ is a smooth Hermitian form with dω′ = θ′∧ω′, and
   φ*[θ′] = [θ]. ∎

---

## Why the two results fit together
In Theorem A, φ contracts a divisor (P¹×P¹) onto a curve, E_q^B. That is the only way left to fail,
by Theorem B. The obstruction is a positive combination of curves, E_p^A + E_q^B, that is
null-homologous inside a region where every closed 1-form is exact.

## Gaps / dependencies (all standard; no new proof gap)
* Theorem 37.27 of the book ([OVV1]) is used as a black box: blow-up along an IGCK submanifold
  preserves LCK.
* Standard facts are used without proof:
  * the toric blow-up/star-subdivision dictionary;
  * the Atiyah flop common resolution;
  * Hausdorffness of the Hironaka gluing;
  * π₁ invariance under blow-up;
  * the ∂∂̄-Poincaré lemma for currents;
  * Demailly's regularized maximum;
  * purity of indeterminacy (codim ≥ 2) for the surface corollary.
* Not checked: the higher-dimensional (n ≥ 4) version of Theorem A.
* Not done: a literature check on whether Theorem B or Theorem A is already known (Vuletescu or
  others). No literature search was made, by instruction.

Replay: no computation. The certificate is the fan check above; the quadrilateral relation and the
unimodularity of the four cones at v = e₁+e₂+e₃ can be re-verified by hand.
