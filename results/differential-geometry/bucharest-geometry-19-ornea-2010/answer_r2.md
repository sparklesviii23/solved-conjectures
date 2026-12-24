# GEOMETRY-19, round 2: Ugarte's conjecture for non-invariant complex structures

Status: **not peer reviewed.** Partial result. This round adds the cases below to round 1
(answer.md: Theorem A, left-invariant J; Theorem B, complex surfaces; Lemma C; Lemma D). Results
from the literature are marked *(cited)* and are stated precisely in §1. No literature search
was made. The sources used are the local report papers/1002.3473.txt (cited as "the report"),
the local toolkit ../OV47-63/, and standard textbook facts.

Notation as in answer.md §0: M = Γ\G is a compact nilmanifold, J is **any** complex structure on M
(not assumed left-invariant), n = dim_ℂ M ≥ 2, ω is an LCK form, dω = θ∧ω, dθ = 0, and the LCK
structure is strict, [θ] ≠ 0. θ₀ ∈ g* is the left-invariant representative of [θ] (answer.md
Lemma 2.2). (C) is the smooth form of the conjecture: G ≅ H(n−1) × ℝ, so M has a finite cover
diffeomorphic to (Γ_H\H(n−1)) × S¹ (answer.md Lemma D).

## 0. Results of this round

**Theorem E (Vaisman metrics, any J).** If a compact nilmanifold Γ\G, with any complex structure,
carries a Vaisman metric, then G ≅ H(n−1) × ℝ. So (C) holds.

**Corollary E1 (LCK metrics with potential).** If (M, J) is a compact nilmanifold, n ≥ 2, with any
complex structure and a strict LCK metric with potential, then (C) holds.

**Proposition F (holomorphic circles with a Lee period).** Let (M, J, ω) be a strict LCK
nilmanifold, n ≥ 2. Let K be a compact connected Lie group acting on M by biholomorphisms.
Suppose some circle subgroup S ⊂ K has an orbit loop c with ∫_c θ ≠ 0. Then (M, J) carries an LCK
metric with potential, and (C) holds.

**Corollary F1.** (C) holds in each of these cases:
(a) some LCK metric on (M, J) has a holomorphic Killing field ζ with θ(ζ) ≢ 0, for example a
    holomorphic Killing Lee field;
(b) for some X in the centre z of g with θ₀(X) ≠ 0, the flow R_{exp tX} of X is J-holomorphic;
(c) the central torus T_Z = (Γ ∩ Z(G))\Z(G) acts J-holomorphically and θ₀|_z ≠ 0.

**Theorem T (tori; GAP 2 made precise).** Let J be a complex structure on T^{2n}, n ≥ 3, with a
strict LCK metric. Then:
1. (T^{2n}, J) is not Kähler. So J is not a complex-torus structure, and it is not biholomorphic
   to a left-invariant structure.
2. No LCK metric on (T^{2n}, J) has a potential. No LCK metric is Vaisman.
3. Every compact connected group of biholomorphisms has zero Lee periods on its orbit loops. In
   particular, the translations of T^{2n} = ℝ^{2n}/ℤ^{2n} that are J-holomorphic form a closed
   subgroup whose Lie algebra lies in ker θ₀.
For n = 2 no complex structure on T⁴ carries a strict LCK metric (answer.md, Theorem B).

**What remains open (GAP 1′, which contains GAP 2′).** n ≥ 3, and (M, J) is a strict LCK
nilmanifold such that
* no LCK metric on (M, J) has a potential, and
* every compact connected group of biholomorphisms has zero Lee periods on its orbit loops.
For such (M, J) nothing is proved about G. GAP 2′ is the case G = ℝ^{2n} (Theorem T). It contains
the open question whether T^{2n}, n ≥ 3, has non-Kähler complex structures at all. That question
is not decided here.

## 1. Cited facts used in this round

* **(V0)** *(cited: Vaisman)* An LCK metric on a compact complex manifold of Kähler type is globally
  conformally Kähler, so [θ] = 0. (This is also used in answer.md §5.)
* **(V1)** *(cited: Dragomir–Ornea, Locally conformal Kähler geometry, 1998; the report, §2.1)* Let g
  be a Vaisman metric (∇θ = 0) on a compact complex manifold, normalised so that |θ| = 1, with
  ω(X, Y) = g(JX, Y). Then B := θ^♯ and JB are Killing and holomorphic, [B, JB] = 0, and
  θ^c := −θ∘J satisfies dθ^c = θ∧θ^c − ω.
  (The model (h_{2n−1} ⊕ ℝ, J_st) satisfies these sign conventions exactly; see check_r2.log,
  Part 1, for n = 2, 3, 4.)
* **(V2)** *(cited: Ornea–Verbitsky [OV2], as stated in the report, p. 7)* The Vaisman structure of a
  compact manifold can be deformed to a quasi-regular one. That is, the same smooth manifold
  carries a Vaisman structure (J₁, g₁) whose canonical foliation F₁ (tangent to B₁ and J₁B₁) is
  quasi-regular, and M then fibres in elliptic curves over a Kähler orbifold. We use only this
  consequence: **every leaf of F₁ is compact.**
* **(V3)** *(cited: Ornea–Verbitsky [OV7], Theorem 2.15 of the report)* A compact LCK manifold with
  potential (Definition 2.1 of the report: a Kähler cover with automorphic potential), of complex
  dimension ≥ 3, has a complex deformation that admits a Vaisman metric. A deformation keeps
  the underlying smooth manifold.
* **(R5.3)** ../OV47-63/part3_round5_S1.md, Theorem R5.3 (proved and independently checked in that job). Let
  (M, ω, θ) be compact connected LCK, n ≥ 2. Let ζ be a real holomorphic vector field with
  L_ζω = 0 and θ(ζ) ≢ 0. Then M carries an LCK metric with potential with Lee form θ.
* **(L1)** *(cited: Myers–Steenrod)* Isom(M, g) of a compact Riemannian manifold is a compact Lie
  group. The closure of a connected abelian subgroup is a torus.
* **(L2)** *(cited: principal orbit theorem; Bredon, Introduction to Compact Transformation Groups,
  Ch. IV.3)* For a smooth action of a compact Lie group K on a connected manifold, there is an open
  dense set of points with isotropy conjugate to one group H, and every isotropy group contains a
  conjugate of H.
* **(L3)** *(cited: Smith–Borel fixed-point theory; Bredon, op. cit., Ch. III and VII)* Every
  continuous action of the circle group on a Euclidean space ℝ^m has a fixed point.
* **(L4)** *(cited: quotient manifold theorem; Lee, Introduction to Smooth Manifolds, Thm 21.10;
  holomorphic version for complex Lie groups)* A free proper smooth action of a Lie group H on a
  manifold P makes P → P/H a smooth principal H-bundle. If H is a complex Lie group acting
  holomorphically on a complex manifold, then P/H is a complex manifold and the projection is
  holomorphic.
* **(N1)** *(cited: Mal'cev; Raghunathan, Discrete subgroups of Lie groups, Ch. II)* A torsion-free
  finitely generated nilpotent group is a lattice in a unique simply connected nilpotent Lie group
  (its Mal'cev completion). A finite-index subgroup of a lattice has the same completion. If L is a
  closed connected normal subgroup of G and Γ ∩ L is a lattice in L, then ΓL/L is a lattice in
  G/L. For simply connected nilpotent G, the centraliser of γ is exp(ker(Ad γ − 1)), which is
  connected. A closed connected subgroup that contains a lattice is G.
* **(N2)** *(cited: e.g. Segal, Polycyclic groups, Ch. 1)* A finitely generated nilpotent group has
  a torsion-free normal subgroup of finite index.
* **(N3)** *(cited: Nomizu)* For a nilmanifold Γ\G, the inclusion of left-invariant forms induces
  H*(g) ≅ H*_dR(Γ\G). This is natural for maps Γ\G → Γ'\G' induced by Lie group homomorphisms
  G → G' with Γ ↦ Γ'.
* **(K1)** *(cited: Deligne–Griffiths–Morgan–Sullivan)* Compact Kähler manifolds are formal.
  Formality depends only on the real homotopy type.
* **(K2)** *(cited: Hasegawa, Proc. AMS 1989)* A formal nilmanifold Γ\G has G abelian.
* **(T1)** *(cited: Hatcher, Algebraic Topology, Prop. 1B.9 and Thm 1B.8)* For a connected CW complex
  X and a K(π, 1) space Y, homotopy classes of based maps X → Y correspond to homomorphisms
  π₁(X) → π. Two K(π, 1) CW complexes are homotopy equivalent by a map that induces any given
  isomorphism of π₁. For aspherical spaces, cohomology is group cohomology, naturally.

## 2. Proof of Theorem E

Let (J, g) be a Vaisman structure on M = Γ\G. Its Lee form is parallel and non-zero, so θ is
harmonic and [θ] ≠ 0. By (V2) we may replace (J, g) by a quasi-regular Vaisman structure on the
same smooth manifold. G and Γ do not change, and the conclusion concerns only G. Scale g by a
constant so that |θ| = 1. Use the notation B, JB, θ^c of (V1). Then B and JB are orthonormal at
every point. Put

  ω_T := ω − θ∧θ^c.

**Step 1 (the transversal Kähler form).** By (V1), ω_T = −dθ^c. So ω_T is closed and exact. For any
tangent vector X, θ^c(JX) = θ(X) and θ(JX) = −θ^c(X). So

  ω_T(X, JX) = |X|² − θ(X)² − θ^c(X)² ≥ 0,

with equality iff X ∈ span(B, JB). (B, JB is an orthonormal pair with θ = B^♭ and θ^c = (JB)^♭.)
So ω_T is a real (1,1)-form (ω and θ∧θ^c are J-invariant), it is positive transversally to
span(B, JB), and ι_Bω_T = ι_{JB}ω_T = 0. Since dω_T = 0, L_Bω_T = L_{JB}ω_T = 0. So ω_T is basic
for the foliation F spanned by B and JB.

**Step 2 (the torus action).** B and JB are complete, commuting, holomorphic Killing fields. They
define an action Φ of ℝ² on M, Φ_{(a,b)} := the time-1 flow of aB + bJB. Its orbits are connected
2-dimensional immersed submanifolds tangent to F, so they are the leaves of F. The leaves are
compact (V2). Let K be the closure of Φ(ℝ²) in Isom(M, g). By (L1), K is a torus T^k. Each
K-orbit is the closure of an ℝ²-orbit, which is that compact orbit itself. So every K-orbit has
dimension 2, and every isotropy group K_x has dimension k − 2. By (L2), and because K is abelian,
there is a subgroup H ⊂ K that lies in every isotropy group and equals the isotropy group on an
open dense set. Then H fixes M pointwise, and K ⊂ Isom(M) acts effectively, so H = {1}. A point
with trivial isotropy has a k-dimensional orbit, so k = 2, and every K_x is finite. The
homomorphism ρ: ℝ² → K has dense image, and its differential is onto (the ℝ²-orbits are
2-dimensional). So ρ is a covering homomorphism onto K = T², and Λ_M := ker ρ is a lattice in ℝ².

**Step 3 (the lifted action; injectivity).** Lift B and JB to the universal cover G. The lifts are
complete, commute and are Γ-invariant, so they define an ℝ²-action Φ̃ on G that commutes with Γ.
For v ∈ Λ_M, Φ̃_v covers Φ_v = id. So it is a deck transformation, ev(v) ∈ Γ. Then
ev: Λ_M → Γ is a homomorphism, and its image Λ̄ is central in Γ, because Φ̃_v commutes with Γ.

*ev is injective.* Suppose ev(v) = 1 for some v ≠ 0. Then s ↦ Φ̃_{sv}, s ∈ ℝ/ℤ, is a smooth circle
action on G ≅ ℝ^{2n}. By (L3) it has a fixed point. So the generating field, a lift of
aB + bJB with (a, b) = v ≠ 0, vanishes somewhere. But |aB + bJB| = |v| ≠ 0 everywhere. This is a
contradiction. So Λ̄ ≅ ℤ².

*Φ̃ is free.* If Φ̃_v x̃ = x̃, then Φ_v x = x, so ρ(v) ∈ K_x is finite, of order m say, and
mv ∈ Λ_M. Then ev(mv) = Φ̃_{mv} fixes x̃. Deck transformations act freely, so ev(mv) = 1, mv = 0
and v = 0.

*Φ̃ is proper.* Let x̃_i → x̃ and Φ̃_{v_i}x̃_i → ỹ. Write v_i = u_i + λ_i with u_i in a compact
fundamental domain D of Λ_M and λ_i ∈ Λ_M. The points Φ̃_{u_i}x̃_i lie in a compact set C, and
ev(λ_i)C meets a fixed compact neighbourhood of ỹ. Γ acts properly discontinuously, so the
ev(λ_i) lie in a finite set. By injectivity the λ_i do too, so (v_i) is bounded.

**Step 4 (the Kähler quotient).** Identify ℝ² with ℂ by (a, b) ↦ a + ib. Since B̃ is real
holomorphic, the action Φ̃ is the holomorphic ℂ-action given by the complex flow of the
holomorphic vector field B̃^{1,0}. By (L4), X̃ := G/ℝ² is a complex manifold of dimension n − 1,
and p: G → X̃ is a holomorphic principal ℝ²-bundle. Its fibre is contractible, so π_k(X̃) = π_k(G)
= 0 for all k, and X̃ is contractible (Whitehead). The lift ω̃_T is basic (Step 1), so
ω̃_T = p*ω_X for a closed real (1,1)-form ω_X on X̃. For u ≠ 0 tangent to X̃, take a lift ũ.
Then ω_X(u, J_Xu) = ω̃_T(ũ, J̃ũ) > 0, because ũ ∉ span(B̃, J̃B̃). So (X̃, ω_X) is Kähler.

Γ commutes with Φ̃ and preserves J̃ and ω̃_T. So Q := Γ/Λ̄ acts on X̃ by holomorphic isometries
(Λ̄ acts trivially, since ev(v)x̃ = Φ̃_v x̃). The action is properly discontinuous. Indeed, let
C ⊂ X̃ be compact and C̃ ⊂ G a compact set with p(C̃) = C. If qC ∩ C ≠ ∅, then γΦ̃_v C̃ ∩ C̃ ≠ ∅
for some representative γ of q and some v. Write v = u + λ as above and γ' := γ·ev(λ), which
also represents q. Then γ'(Φ̃_D C̃) ∩ C̃ ≠ ∅, and only finitely many γ' do this. The quotient
X̃/Q = M/T² is compact.

By (N2), Q has a torsion-free normal subgroup Q' of finite index. Q' acts freely on X̃, because its
isotropy groups are finite subgroups of a torsion-free group. So X' := X̃/Q' is a compact Kähler
manifold of complex dimension n − 1. It is aspherical, with π₁(X') = Q'.

**Step 5 (G/L is abelian).** Let Γ'' ⊂ Γ be the preimage of Q'. It has finite index and contains
Λ̄. By (N1), Λ̄ ⊂ Z(Γ) is central in G: the centraliser of each element of Λ̄ is connected and
contains the lattice Γ. Let ℓ ⊂ z be the span of log Λ̄. It is 2-dimensional, because Λ̄ ≅ ℤ² is
discrete in the vector group Z(G) = exp z. L := exp ℓ is a closed central subgroup, and Λ̄ is a
lattice in L. Γ'' ∩ L is discrete in L and contains Λ̄, so (Γ'' ∩ L)/Λ̄ is finite. It embeds in the
torsion-free group Q', so Γ'' ∩ L = Λ̄. By (N1), Q' = Γ''/Λ̄ ≅ Γ''L/L is a lattice in G/L. So
G/L is the Mal'cev completion of Q', and N' := Q'\(G/L) is a nilmanifold.

X' and N' are both K(Q', 1) spaces. By (T1) there is a homotopy equivalence h: X' → N' that
induces the identity of Q'. X' is compact Kähler, hence formal (K1). So N' is formal, and G/L is
abelian (K2). Hence q := g/ℓ is abelian, and [g, g] ⊂ ℓ.

**Step 6 (the Lee period).** For v = (a, b) ∈ Λ_M, the orbit loop c_v(s) = Φ_{sv}(x), s ∈ [0, 1],
represents ev(v) up to conjugation. By (V1), θ(B) = 1 and θ(JB) = g(B, JB) = 0, so
∫_{c_v}θ = a. On the other hand θ = θ₀ + df. Let φ: G → ℝ be the homomorphism with dφ = θ₀. Then
∫_{c_v}θ = ∫_{c_v}θ₀ = φ(ev(v)) = θ₀(log ev(v)). Λ_M is a lattice in ℝ², so some v ∈ Λ_M has
a ≠ 0. Hence θ₀|_ℓ ≠ 0. Since dθ₀ = 0, θ₀ vanishes on [g, g]. Therefore

  [g, g] ⊂ ℓ ∩ ker θ₀ =: ℝZ,

which is a line. Choose T ∈ ℓ with θ₀(T) ≠ 0 and a complement q̃ of ℓ in g, which projects
isomorphically onto q. Then ℓ = span(Z, T) is central, and [x, y] = σ(x, y)Z for x, y ∈ q̃, with
σ ∈ Λ²q*.

**Step 7 (σ is non-degenerate).** Let M'' := Γ''\G, a finite cover of M. The equivariant map
p: G → X̃ induces π: M'' → X', and π*ω_{X'} is the lift of ω_T. ω_T = −dθ^c is exact, so

  π*[ω_{X'}] = 0 in H²(M''; ℝ).

The projection G → G/L induces p_N: M'' → N'. Both h∘π and p_N induce the quotient map
Γ'' → Q' on π₁. So h∘π ≃ p_N by (T1), and ker π* = h*(ker p_N*) on H². By (N3), p_N* on H² is
the inflation H²(q) → H²(g), and H²(q) = Λ²q* because q is abelian.

**Lemma E.4.** The kernel of the inflation Λ²q* → H²(g) is ℝσ.
*Proof.* Take α ∈ g* with α(Z) = 1, α(T) = 0, α|_{q̃} = 0. With dα(x, y) = −α([x, y]), dα = −p*σ.
So σ lies in the kernel. Conversely, write γ ∈ g* as γ_q + aα + bτ, with γ_q vanishing on ℓ and τ
dual to T. Then dγ_q = 0 and dτ = 0, because all brackets lie in ℝZ. So dγ = −a p*σ. If
p*β = dγ, then β = −aσ. ∎ (Exact check for dim q = 2, 4, 6 with degenerate and non-degenerate σ:
check_r2.log, Part 2.)

So [ω_{X'}] = c·h*σ for some c ∈ ℝ. X' is compact Kähler of complex dimension n − 1, so
∫_{X'}ω_{X'}^{n−1} > 0. Hence c^{n−1}h*(σ^{n−1}) ≠ 0. Since h* is a ring isomorphism,
σ^{n−1} ≠ 0 in Λ^{2n−2}q*. Since dim q = 2n − 2, σ is non-degenerate.

**Conclusion.** h := q̃ ⊕ ℝZ is an ideal with [x, y] = σ(x, y)Z and σ symplectic. A Darboux basis
of σ shows h ≅ h_{2n−1}. T is central and g = h ⊕ ℝT, so g ≅ h_{2n−1} ⊕ ℝ, and G ≅ H(n−1) × ℝ.
answer.md Lemma D gives the finite cover. ∎

Remarks. (i) No invariance of J or of g was used. The left-invariant structure of G enters only
through Mal'cev theory, Nomizu and Hasegawa. (ii) The statement of Theorem E is recalled as known
in the literature (Bazzoni, "Vaisman nilmanifolds", 2017, through Sasakian geometry). This is from
memory only, not checked. The proof above is independent of it.

## 3. Proof of Corollary E1, Proposition F and Corollary F1

*Corollary E1.* For n = 2 this is answer.md Theorem B. For n ≥ 3, (V3) gives a complex structure J₁
on the same smooth manifold M with a Vaisman metric. Theorem E applies to (M, J₁). ∎

**Lemma F.0 (averaging over holomorphic symmetries).** Let K be a compact connected Lie group of
biholomorphisms of a compact LCK manifold (M, J, ω, θ), n ≥ 2. Then there is a K-invariant LCK
metric ω_K whose Lee form θ_K is K-invariant and cohomologous to θ.
*Proof.* Let dk be the normalised Haar measure. Put θ_K := ∫_K k*θ dk. It is closed, and it is
K-invariant because dk is bi-invariant. Each k is homotopic to id (K is connected), so
θ_K − θ = df for a function f. ω₁ := e^f ω has dω₁ = (df + θ)∧ω₁ = θ_K∧ω₁. Put
ω_K := ∫_K k*ω₁ dk. Then dω_K = ∫ k*θ_K∧k*ω₁ dk = θ_K∧ω_K. Each k*ω₁ is a positive (1,1)-form,
because k is holomorphic. So ω_K is positive (1,1), K-invariant and LCK. Since n ≥ 2, wedging with
ω_K is injective on 1-forms, so θ_K is its Lee form. ∎

*Proof of Proposition F.* Apply Lemma F.0. Let ζ generate S with period 1. L_ζθ_K = 0 and dθ_K = 0
give d(θ_K(ζ)) = 0, so θ_K(ζ) ≡ κ is constant. The period-1 path s ↦ exp(sζ)·x, x ∈ c, traverses
the loop c some m ≥ 1 times (m is the order of the isotropy at x). So κ = m∫_cθ_K = m∫_cθ ≠ 0,
because θ_K and θ are cohomologous. ζ is real holomorphic and L_ζω_K = 0. By (R5.3), (M, J)
carries an LCK metric with potential, and Corollary E1 applies. ∎

*Proof of Corollary F1.* (a) Apply (R5.3) to ζ, then Corollary E1. For the Lee field B: L_Bω = 0
because B is holomorphic and Killing, and θ(B) = |θ|² ≢ 0. (b) The J-holomorphic elements of the
compact torus T_Z form a closed subgroup, because a uniform limit of biholomorphisms is
holomorphic. Its identity component K' is a subtorus. Its Lie algebra k' contains X and is spanned
by k' ∩ log(Γ ∩ Z(G)) *(cited: N1; Γ ∩ Z(G) is a lattice in Z(G))*. Since θ₀(X) ≠ 0, some
u ∈ k' ∩ log(Γ ∩ Z(G)) has θ₀(u) ≠ 0. The orbit loops of the circle exp(su), s ∈ [0, 1], represent
exp u, so their θ-period is θ₀(u) ≠ 0 (Step 6 of §2). Apply Proposition F. (c) This is a special
case of (b). ∎

Consistency: for left-invariant J the central torus acts holomorphically, because Ad(z) = id. On
(h_{2n−1} ⊕ ℝ, J_st), θ₀(T) ≠ 0 with T central. So F1(c) agrees with Theorem A.

## 4. Proof of Theorem T

Let J be a complex structure on T^{2n} with a strict LCK metric. (1) If (T^{2n}, J) were Kähler,
(V0) would give [θ] = 0. Left-invariant J give complex tori, which are Kähler (answer.md
Theorem A.2). (2) An LCK metric with potential would give G ≅ H(n−1) × ℝ by Corollary E1. But
G = ℝ^{2n}, because π₁ = ℤ^{2n} determines G (N1). The same holds for Vaisman metrics, by
Theorem E. (3) This is Proposition F, and the argument of F1(b) with Z(G) = ℝ^{2n} and
Γ ∩ Z(G) = ℤ^{2n}. ∎

So a counterexample to the conjecture on a torus would need a non-Kähler complex structure on
T^{2n}, n ≥ 3. That structure would have no LCK potential and no holomorphic translation in a
Lee direction. Whether T^{2n}, n ≥ 3, has any non-Kähler complex structure is not decided here.
That question is not known to this work to be settled.

## 5. Failed attempts (this round)

* **Symmetrising a non-invariant Vaisman structure with μ.** One could prove Theorem E on the Lie
  algebra by averaging θ^c, but μ is not multiplicative. ∫θ₀∧θ^c∧(dθ^c)^{n−1} ≠ 0 survives
  (θ − θ₀ = df gives an exact difference, because (dθ^c)^n = (−ω_T)^n = 0). But it cannot be moved
  to μ(θ^c). Abandoned in favour of the topological route of §2.
* **Forcing holomorphy of the central flows from the LCK condition.** Nothing in dω = θ∧ω links the
  right action of Z(G) to J. No mechanism found.
* **Topological obstructions on T^{2n}.** Morse–Novikov cohomology vanishes (answer.md Lemma C), and
  ∫ω^n = −n∫θ∧η∧ω^{n−1} for ω = d_θη gives no sign constraint. Cohomology alone does not exclude
  strict LCK structures on tori.
* **Using Corollary 2.1 of the report (π₁ of LCK manifolds with potential).** The exact sequence
  0 → G' → π₁ → π₁^{orb}(X) → 0 does not by itself say that the extension is central with a
  non-degenerate class. Theorem E's proof replaces it.
* **Avoiding (L3) by Lee periods.** ev(v) = 1 forces a = 0 by Step 6. The remaining case, a JB-circle
  with null-homotopic orbits, is Hamiltonian on the Kähler cover with moment map ∝ e^{−φ}, and that
  gives no contradiction by itself. So (L3) is kept.

## Handoff

* **Goal:** close GAP 1 (non-invariant J, n ≥ 3) and GAP 2 (tori) of answer.md, or prove the
  strongest conditional results.
* **Assumptions:** compact nilmanifold Γ\G, any complex structure J, strict LCK ([θ] ≠ 0),
  n ≥ 2. Cited facts (V0–V3), (L1–L4), (N1–N3), (K1–K2) and (T1) are stated in §1. (R5.3) is from
  ../OV47-63/part3_round5_S1.md.
* **Result:** partial. Theorem E: a Vaisman metric for any J gives (C). Corollary E1: an LCK metric
  with potential gives (C) (n ≥ 3 by (V3); n = 2 by Theorem B). Proposition F and Corollary F1: a
  compact holomorphic symmetry group with a non-zero Lee period gives (C), for example a
  holomorphic central flow in a Lee direction or a holomorphic Killing Lee field. Theorem T: a
  torus counterexample must be non-Kähler, without potential, and without holomorphic Lee-direction
  symmetries.
* **Still open:** GAP 1′ and GAP 2′ (§0). These are strict LCK nilmanifolds, n ≥ 3, with no LCK
  potential and no holomorphic symmetry with a Lee period. The question whether every complex
  structure on a nilmanifold is left-invariant is not decided here.
* **Failed attempts:** §5.
* **Evidence:** check_r2.py and check_r2.log. These are exact sympy checks. Part 1 checks the
  Vaisman sign conventions of (V1) and the kernel and positivity of ω_T on the model, n = 2, 3, 4.
  Part 2 checks Lemma E.4 (the inflation kernel is ℝσ, and σ^{m} ≠ 0 iff σ is non-degenerate) for
  dim q = 2, 4, 6 with random σ. Output: ALL OK.
* **Replay:** `python3 -I check_r2.py`
  in this folder.
* **Next test:** (1) An independent second check pass on §2: Step 2 (K = T²), Step 3 (injectivity via
  (L3), properness) and Step 7 (the identification of π* with inflation). (2) Check the exact
  statements of (V2) and (V3) in [OV2] and [OV7]. Only the report's summaries were used.
  (3) For GAP 1′: decide whether every strict LCK nilmanifold with n ≥ 3 has a holomorphic
  T_Z-action. For example, test a non-invariant deformation of (h_5 ⊕ ℝ, J_st) through Kuranishi
  theory.


## Correction after a second check

* Theorem T(3), §0 and GAP 1′: "orbit loops" means orbit loops of circle subgroups of K, which is what
  Proposition F covers. (For a general compact connected K the statement extends because π₁(K) has
  finite-index image in π₁(K·x) and π₁(T) → π₁(K) is onto for a maximal torus T; this extension is
  noted in the second check report and not proved here.)
* (V3): the quasi-regular deformation keeps the smooth manifold (Ehresmann), so G and Γ are unchanged.
