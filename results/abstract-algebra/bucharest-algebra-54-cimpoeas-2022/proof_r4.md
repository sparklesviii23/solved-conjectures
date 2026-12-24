# ALGEBRA-54, round 4: statement (R) for metabelian tops, for |F(G) : Z(G)| = p², and Conjecture 2.3 up to order 2000

Status: **partial result, not peer reviewed.** Statement (R) of proof_r3.md §6 is proved in the following cases:
- G/F(G) has abelian derived subgroup and the fully ramified character θ of F(G) extends to G (Theorem 2.4); this
  holds in particular for G/F(G) ≅ S_3, for every Z-group G/F(G), and whenever gcd(|G/F(G)|, |F(G)|) = 1 with
  (G/F(G))′ abelian (Corollary 2.6);
- |F(G) : Z(G)| = p² for a prime p, except possibly when G/F(G) is the binary octahedral group of order 48
  (Theorems 2.7, 2.8).
Together with a classification of the possible tops (Proposition 3.2) and two order scans (**GAP**), this gives
P(G, χ) for every solvable core pair of order ≤ 2000, hence **Conjecture 2.3 for every finite group of order
≤ 2000** (Corollary 3.4). The general case of (R) stays open; the exact remaining gap is in §5.

## 0. Setting and what is used

Notation as in proof_r3.md ([R3]); [R2p] = proof_r2.md, [R2r] = relations_r2.md. For Z ≤ Z(G) and λ ∈ Irr(Z):
B_λ = Irr(G|λ), M_λ = the central face of M(G) on B_λ, g_λ = gcd{ψ(1) : ψ ∈ B_λ},
U_λ = {χ ∈ B_λ : χ(1) = g_λ}, NM_λ = the non-monomial characters in B_λ,
Λ = {μ ∈ Lin(G) : Z ≤ ker μ}. For a character x, |x| = Σ_ψ ⟨x, ψ⟩ is its length. [I] = Isaacs, *Character
Theory of Finite Groups*; [Go] = Gorenstein, *Finite Groups*. Results marked *(cited)* are textbook facts.

Used from earlier rounds (all proved there):
- [R2p 1.1, 1.4]: atoms of M(G) are monomial characters; an irreducible character lies in M(G) iff it is monomial,
  and then it is an atom. [R2p 1.3]: M(G) is closed under multiplication by linear characters.
- [R3 Lemma 1.1]: M(G) = ⊕_λ M_λ; the Z-span of M_λ is Z[B_λ].
- [R3 Lemma 1.2, block version]: if M_λ is free, its atoms b_1, …, b_k (k = |B_λ|) are a Z-basis of Z[B_λ]; the
  dual basis φ_j lies in Z[B_λ]; φ_j(1) is a positive multiple of g_λ; every x ∈ M_λ equals Σ_j ⟨x, φ_j⟩ b_j with
  ⟨x, φ_j⟩ ∈ N.
- [R3 Lemma 1.3, block version]: if M_λ is free and χ ∈ U_λ, there is exactly one atom a_χ with ⟨a_χ, χ⟩ ≠ 0;
  ⟨a_χ, χ⟩ = 1, the dual vector of a_χ is χ, and ⟨a_χ, χ′⟩ = 0 for χ′ ∈ U_λ ∖ {χ}. If χ is not monomial, then
  a_χ ≠ χ (atoms are monomial).
- [R3 Lemma 1.5]: if Ind_K^G ν is irreducible (ν ∈ Lin(K)) then Z ≤ K and ν_Z = λ, λ its central character.
- [R3 Theorem 3.6(a) and its proof]: for a solvable core pair (G, χ), with F = F(G), Z = Z(G), V = F/Z: Z(F) = Z is
  cyclic, F′ ≤ Z, for every faithful λ ∈ Irr(Z) the form ⟨xZ, yZ⟩_λ = λ([x, y]) on V is nondegenerate (Setting S),
  there is a unique θ ∈ Irr(F|λ), θ(1)² = |V|, B_λ = Irr(G|θ), and **no character of degree θ(1) in B_λ is
  monomial**.
- [R2r Thm 2] with [R3 Cor 2.4]: if P(G, χ) holds for every solvable core pair with |G| ≤ n, then Conjecture 2.3
  holds for every group of order ≤ n.

Statement (R) [R3 §6]: for every solvable core pair (G, χ) with G/F(G) non-abelian, the central block of χ is
not free. Throughout, Q = G/F(G).

## 1. Two counting criteria (any finite group)

**Theorem 1.1 (counting inequality).** Let Z ≤ Z(G), λ ∈ Irr(Z), g = g_λ, U = U_λ, and suppose M_λ is free.
Then for every ψ ∈ B_λ ∖ U:
  (∗∗)  Σ_{χ ∈ U} ⟨a_χ, ψ⟩ ≤ ψ(1)/g − 1.

*Proof.* Split the atoms into the |U| distinct atoms a_χ (χ ∈ U) and the set O of the others. No O ∈ O contains
any χ ∈ U, since a_χ is the only atom containing χ. So O ⊂ N[B_λ ∖ U]. O is a Z-basis of Z[B_λ ∖ U]: it is
independent, and if w ∈ Z[B_λ ∖ U] is written w = Σ_χ e_χ a_χ + Σ_O c_O O in the atom basis, pairing with χ ∈ U
gives 0 = e_χ (⟨a_χ, χ⟩ = 1, ⟨a_{χ′}, χ⟩ = 0, ⟨O, χ⟩ = 0). Hence every ψ ∈ B_λ ∖ U has ⟨O, ψ⟩ ≥ 1 for some O ∈ O.
Now x_0 = Ind_Z^G λ is monomial (Z is abelian), and by Frobenius ⟨x_0, ψ⟩ = ψ(1) for ψ ∈ B_λ and 0 otherwise. So
⟨x_0, φ_j⟩ = Σ_ψ ψ(1)⟨ψ, φ_j⟩ = φ_j(1), and x_0 = Σ_j φ_j(1) b_j. The dual vector of a_χ is χ, of degree g; every
φ_O(1) is ≥ g. Pairing with ψ ∈ B_λ ∖ U:
  ψ(1) = g Σ_{χ∈U} ⟨a_χ, ψ⟩ + Σ_{O∈O} φ_O(1)⟨O, ψ⟩ ≥ g Σ_{χ∈U} ⟨a_χ, ψ⟩ + g. ∎

**Lemma 1.2 (translation).** Multiplication by μ ∈ Λ is a monoid automorphism of M_λ. If M_λ is free and χ ∈ U,
then μχ ∈ U and a_{μχ} = μ·a_χ.

*Proof.* μ·M(G) ⊆ M(G) [R2p 1.3], (μψ)_Z = ψ_Z, and μ̄ gives the inverse; so atoms go to atoms. μχ has degree g
and lies in B_λ; μa_χ is an atom containing μχ, so it is a_{μχ} by uniqueness. ∎

**Corollary 1.3 (criterion SC).** Let Λ_0 ≤ Λ be a subgroup. Suppose some χ_0 ∈ U is not monomial and, for every
ψ ∈ B_λ ∖ U,
  [Stab_{Λ_0}(ψ) : Stab_{Λ_0}(ψ) ∩ Stab_{Λ_0}(χ_0)] ≥ ψ(1)/g.
Then M_λ is not free, and I_G ≠ 0.

*Proof.* Suppose M_λ free. a_{χ_0} ≠ χ_0, ⟨a_{χ_0}, χ_0⟩ = 1 and a_{χ_0} contains no other member of U; so a_{χ_0}
has a constituent ψ ∈ B_λ ∖ U. Let S = Stab_{Λ_0}(ψ), T = S ∩ Stab_{Λ_0}(χ_0). For μ ∈ S, Lemma 1.2 gives
⟨a_{μχ_0}, ψ⟩ = ⟨μ a_{χ_0}, ψ⟩ = ⟨a_{χ_0}, μ̄ψ⟩ = ⟨a_{χ_0}, ψ⟩ ≥ 1. The characters μχ_0 (μ ∈ S) are [S : T]
distinct members of U, so Σ_{χ∈U} ⟨a_χ, ψ⟩ ≥ [S : T] ≥ ψ(1)/g, against (∗∗). (If B_λ = U, the first sentence
already contradicts a_{χ_0} ≠ χ_0; this recovers [R3 Cor 1.4].) ∎

**Theorem 1.4 (length criterion LC).** Let Z ≤ Z(G), λ ∈ Irr(Z). If M_λ is free, then
  |B_λ| + |NM_λ| ≤ Σ_{ψ ∈ B_λ} ψ(1)/g_λ.
So if |B_λ| + |NM_λ| > Σ_{ψ∈B_λ} ψ(1)/g_λ, then M_λ is not free and I_G ≠ 0.

*Proof.* M_λ has exactly |B_λ| atoms. An atom of length 1 is an irreducible monomial character; conversely every
monomial ψ ∈ B_λ is an atom [R2p 1.4]. So exactly |B_λ| − |NM_λ| atoms have length 1 and the other |NM_λ| have
length ≥ 2: Σ_j |b_j| ≥ |B_λ| + |NM_λ|. As in Theorem 1.1, x_0 = Ind_Z^G λ = Σ_j φ_j(1) b_j with φ_j(1) ≥ g_λ.
Taking lengths: Σ_ψ ψ(1) = |x_0| = Σ_j φ_j(1)|b_j| ≥ g_λ(|B_λ| + |NM_λ|). ∎

Theorem 1.4 does not use Lemma 1.3 at all; it needs only the dual-basis degree bound.

## 2. Solvable core pairs

Fix a solvable core pair (G, χ), F = F(G), Z = Z(G), V = F/Z, Q = G/F, λ the (faithful) central character of χ,
θ ∈ Irr(F|λ) as in §0. Characters of Q are inflated to G.

**Lemma 2.1 (degrees of monomial characters).** If ψ ∈ B_λ is monomial, there are a subgroup H with F ≤ H ≤ G
and an H-invariant subgroup W ≤ V on which the form ⟨,⟩_λ vanishes, such that
  ψ(1) = [G : H] · θ(1)² / |W|.
If H = G then W = 0 and ψ(1) = θ(1)².

*Proof.* ψ = Ind_K^G ν with ν ∈ Lin(K); Z ≤ K and ν_Z = λ [R3 Lemma 1.5]. Put F_0 = K ∩ F and W = F_0/Z. For
x, y ∈ F_0, λ([x, y]) = ν([x, y]) = 1, so W is isotropic. F_0 ⊴ K, and F_0 ⊴ F because F_0 ⊇ Z ⊇ F′; so F_0 is
normal in H := KF and W is H-invariant. [G : K] = [G : H][H : K] = [G : H][F : F_0] = [G : H]|V|/|W|, and
|V| = θ(1)². If H = G, W is a G-invariant isotropic subgroup; its preimage is an abelian normal subgroup of G
(λ is faithful, so [x, y] = 1 there), hence central, hence W = 0. ∎

(With ψ(1) = θ(1) this is [R3 Lemma 3.2]: [G:H]θ(1) = |W| ≤ θ(1) forces H = G and |W| = θ(1) > 0.)

**Lemma 2.2 (the extension case).** Suppose θ extends to θ̂ ∈ Irr(G). Then β ↦ θ̂β is a bijection
Irr(Q) → B_λ *(cited, Gallagher, [I] Cor 6.17)*; g_λ = θ(1); U_λ = {θ̂μ : μ ∈ Lin(Q)}, and every member of U_λ is
non-monomial [R3 Thm 3.6(a)]; Σ_{ψ ∈ B_λ} ψ(1)/g_λ = Σ_{β ∈ Irr(Q)} β(1); and for μ ∈ Lin(Q), β ∈ Irr(Q):
μ·θ̂β = θ̂·μβ, so Stab_{Lin(Q)}(θ̂β) = Stab_{Lin(Q)}(β) and Stab_{Lin(Q)}(θ̂) = 1.

*Proof.* Degrees are θ(1)β(1), so the gcd is θ(1) (β = 1). The rest is injectivity of the bijection. ∎

**Lemma 2.3 (metabelian groups).** Let Q be a finite group with Q′ abelian. Then every β ∈ Irr(Q) satisfies
  (St)  |Stab_{Lin(Q)}(β)| ≥ β(1).

*Proof.* Put A = Q′ (abelian, normal, Q/A abelian). Let α ∈ Irr(A) lie under β, I = I_Q(α), and ψ ∈ Irr(I|α) with
β = Ind_I^Q ψ (Clifford correspondence *(cited, [I] Thm 6.11)*), so β(1) = [Q : I]ψ(1). Since α is linear and
I-invariant, ψ_A = ψ(1)α for every ψ ∈ Irr(I|α). For ψ, ψ′ ∈ Irr(I|α), (ψ·conj ψ′)_A = ψ(1)ψ′(1)1_A, so A lies in
the kernel of the nonzero character ψ·conj ψ′; I/A is abelian, so ⟨ψ conj ψ′, ν⟩ > 0 for some ν ∈ Lin(I/A), i.e.
⟨ψ, ψ′ν⟩ > 0 and ψ = ψ′ν. So Lin(I/A) acts transitively on Irr(I|α) and all its members have one degree e. Since
Ind_A^I α = Σ_{ψ∈Irr(I|α)} ψ(1)ψ has degree [I : A], |Irr(I|α)| = [I : A]/e², and the stabilizer of ψ in Lin(I/A)
has order e². Restriction Lin(Q/A) → Lin(I/A) is onto with kernel of order [Q : I] (finite abelian groups), so
S = {μ ∈ Lin(Q/A) : μ_I ψ = ψ} has order [Q : I]e². For μ ∈ S, μβ = Ind_I^Q(μ_I ψ) = β *(cited, [I] Ex 5.3)*.
Hence |Stab_{Lin(Q)}(β)| ≥ [Q : I]e² ≥ [Q : I]e = β(1). ∎

**Theorem 2.4 (metabelian top).** Let (G, χ) be a solvable core pair such that Q = G/F(G) has abelian derived
subgroup. Let λ ∈ Irr(Z(G)) be faithful and suppose the character θ = θ_λ ∈ Irr(F|λ) extends to G. Then the central
face M_λ is not free. In particular, if this holds for the central character λ of χ, then P(G, χ) holds and
I_G ≠ 0. (The conditions of Proposition 2.5 do not depend on λ.)

*Proof.* Corollary 1.3 with Λ_0 = Lin(Q) and χ_0 = θ̂ (non-monomial, Lemma 2.2). For ψ = θ̂β ∈ B_λ ∖ U_λ (β
non-linear): ψ(1)/g_λ = β(1), Stab(χ_0) = 1, and the index is |Stab_{Lin(Q)}(β)| ≥ β(1) by Lemma 2.3. ∎

More generally the proof gives (R) whenever θ extends and Q satisfies (St) for all β ∈ Irr(Q).

**Proposition 2.5 (when θ extends).** θ extends to G if, for every prime p and P/F ∈ Syl_p(Q), one of:
(a) P/F is cyclic; (b) the Schur multiplier of P/F is trivial (e.g. P/F generalized quaternion); (c) p ∤ |F|.

*Proof (cited).* θ is G-invariant (it is the only member of Irr(F|λ), and λ is G-invariant). By Gallagher's Sylow
criterion *(cited, [I] Cor 11.31)* it suffices that θ extends to each P. (a) [I] Cor 11.22; (b) [I] Thm 11.7 (an
invariant character extends when the Schur multiplier of the quotient is trivial; used in [R3 Thm 4.3]); the Schur
multiplier of a generalized quaternion group is trivial *(cited, standard: it has periodic cohomology of period 4)*;
(c) gcd(|F|, |P : F|) = 1, [I] Cor 8.16. ∎

**Corollary 2.6 (families).** (R) holds for every solvable core pair (G, χ) with Q = G/F(G) in each of:
(a) Q ≅ S_3, with F(G) arbitrary — the round-3 "next test (1)";
(b) Q a Z-group (every Sylow subgroup cyclic), e.g. D_{2m} with m odd, Frobenius groups C_n ⋊ C_m with n, m
    coprime and the action fixed-point-free: Z-groups are metacyclic *(cited, Hölder–Burnside–Zassenhaus,
    e.g. Robinson, A Course in the Theory of Groups, 10.1.10)*, so Q′ is cyclic;
(c) Q with Q′ abelian and gcd(|Q|, |F(G)|) = 1;
(d) Q with Q′ abelian whose Sylow 2-subgroup is cyclic or generalized quaternion and whose Sylow p-subgroups for
    odd p | |F(G)| are cyclic (e.g. Q_8, binary dihedral groups).

*Proof.* Proposition 2.5 and Theorem 2.4. ∎

**Theorem 2.7 (Q ≅ SL(2,3)).** Let (G, χ) be a solvable core pair with |V| = p² (p prime) and Q ≅ SL(2,3). Then
every faithful central face M_λ is not free; P(G, χ) holds.

*Proof.* Q ≤ Sp(V) ≅ SL(2,p) acts faithfully (Lemma 3.1(a) below), so p is odd. The Sylow subgroups of Q are Q_8
(trivial multiplier) and C_3, so θ extends (Proposition 2.5) and Lemma 2.2 applies: B_λ = {θ̂β : β ∈ Irr(Q)}, with
Irr(Q) = {1, ω, ω̄ (linear); η_0, η_1, η_2 (degree 2); τ (degree 3)}. We show all seven characters of B_λ are
non-monomial. The θ̂μ: Lemma 2.2. For ψ = θ̂β monomial, Lemma 2.1 gives β(1) = [Q : H̄]·p/|W| with H̄ = H/F and
|W| ∈ {1, p} (an isotropic subgroup of the plane V has order 1 or p).
- β = η_k: |W| = 1 gives 2 = [Q : H̄]p, impossible for odd p; |W| = p gives [Q : H̄] = 2, but SL(2,3) has no
  subgroup of index 2.
- β = τ, |W| = p: [Q : H̄] = 3, so H̄ = O_2(Q) ≅ Q_8 fixes the line W. But Q_8 acts faithfully on V, and a
  reducible faithful 2-dimensional F_pQ_8-module (p odd) would be a sum of two 1-dimensional ones (Maschke),
  making Q_8 abelian.
- β = τ, |W| = 1: then 3 = [Q : H̄]p, so p = 3, H = G, K ∩ F = Z and KF = G (notation of the proof of Lemma 2.1),
  so K/Z ≅ G/F ≅ Q. By Frobenius, ⟨Ind_K^G ν, θ̂β′⟩ = ⟨ν·conj(θ̂_K), β′_K⟩, and ν·conj(θ̂_K) is trivial on Z; so
  Ind_K^G ν = θ̂·γ with γ = ν·conj(θ̂_K) read as a character of Q. γ = τ forces θ̂_K = ν·conj(τ_K) to be
  irreducible of degree 3. Let K_2 ≤ K be the preimage of O_2(Q) ≅ Q_8 (index 3). Every irreducible character of
  K_2 has degree ≤ 2, since Z ≤ Z(K_2) and [K_2 : Z] = 8 *(cited, [I] Cor 2.30)*; so by Clifford *(cited, [I] Thm
  6.2)* θ̂_{K_2} is a sum of three linear characters ν_i, each restricting to λ on Z. Two of them differ by a linear
  character of K_2/Z ≅ Q_8, which is trivial on Q_8′. Take k ∈ K_2 whose image generates Q_8′ ≠ 1: all ν_i(k) are
  equal, so k acts as a scalar in a representation ρ affording θ̂. Then ρ(kfk⁻¹) = ρ(f) for f ∈ F; ρ_F affords θ,
  which is faithful (a nontrivial normal subgroup of the nilpotent group F meets Z(F) = Z, and θ_Z = θ(1)λ with λ
  faithful). So k centralizes F, k ∈ C_G(F) ≤ F *(cited, [Go] Thm 6.1.3)*, against kF ≠ 1.
So |NM_λ| = |B_λ| = 7 and Σ_ψ ψ(1)/g_λ = Σ_β β(1) = 3 + 6 + 3 = 12 < 14. Theorem 1.4. ∎

(For SL(2,3) neither (St) nor Corollary 1.3 holds: the η_k have trivial stabilizer in Lin(Q).)

**Theorem 2.8 (|F(G) : Z(G)| = p²).** Let (G, χ) be a solvable core pair with |F(G)/Z(G)| = p², p prime, and
Q = G/F(G) non-abelian. Unless Q is the binary octahedral group 2.S_4^− of order 48 (which needs p ≡ ±1 mod 8,
p ≥ 7), every faithful central face M_λ is not free; P(G, χ) holds.

*Proof.* Q embeds in Sp(V) ≅ SL(2, p) and, V being a plane, acts irreducibly (every line is isotropic; Lemma
3.1(b)). For p = 2, SL(2,2) ≅ S_3 and Q ≅ S_3: Corollary 2.6(a). For p odd, Dickson's classification *(cited,
[Go] Thm 2.8.4)* lists the solvable non-abelian irreducible subgroups of SL(2, p): binary dihedral groups Q_{4m}
(m ≥ 2), SL(2,3), and 2.S_4^− (only for p ≡ ±1 mod 8). (r4_sl2.txt checks the list for p = 3, 5, 7, **GAP**.)
A binary dihedral group has a cyclic subgroup of index 2, so Q′ is abelian; every 2-subgroup of SL(2, p) has a
unique involution, hence is cyclic or generalized quaternion *(cited, [Go] Thm 5.4.10(ii))*; its Sylow q-subgroups
for odd q ≠ p lie in a torus and are cyclic, and those for q = p have order ≤ p. So θ extends (Proposition 2.5) and
Theorem 2.4 applies. Q ≅ SL(2,3): Theorem 2.7. ∎

## 3. All solvable core pairs of order ≤ 2000

**Lemma 3.1 (structure of V).** For a solvable core pair:
(a) Q acts faithfully on V, preserving the form; V = ⊥_p V_p with V_p = (F_p Z)/Z an F_p-space of even dimension
    with a nondegenerate symplectic form, and |G| = |Z|·|V|·|Q|; every prime dividing |V| divides |Z|.
(b) V has no nonzero Q-invariant isotropic subgroup; each V_p is an orthogonal sum of irreducible nondegenerate
    F_pQ-modules; O_p(Q) acts trivially on V_p.

*Proof.* (a) If g ∈ G acts trivially on V, f ↦ f⁻¹f^g is a homomorphism F → Z trivial on Z. Composed with λ it is
a character of V, so by nondegeneracy there is y ∈ F with λ(f⁻¹f^g) = λ([f, y]) = λ(f⁻¹f^y) for all f ∈ F; λ is
faithful, so f^g = f^y, gy⁻¹ ∈ C_G(F) ≤ F, g ∈ F. The decomposition: F = Π F_p with F_p = E_p ∘ R_p, R_p ≤ Z
[R3 Thm 3.6(a)]; elements of coprime order commute; V_p ≅ E_p/Z(E_p) is elementary abelian; Z(E_p) ≤ Z(F) = Z.
(b) Preimages of Q-invariant isotropic subgroups are abelian normal subgroups (λ faithful), hence central, hence
the subgroup is 0. A minimal Q-invariant subspace X ≠ 0 of V_p has X ∩ X^⊥ = 0 (otherwise X is isotropic), so
V_p = X ⊥ X^⊥; induct. O_p(Q) fixes a nonzero vector of each irreducible summand X (a p-group acting on a
nontrivial p-group fixes a nonidentity element, by orbit counting); C_X(O_p(Q)) is Q-invariant, so it is X. ∎

**Proposition 3.2 (tops of small core pairs).** Let (G, χ) be a solvable core pair with |G| ≤ 2000 and Q
non-abelian. Then (G, χ) satisfies Theorem 2.8, or Theorem 2.4 via Proposition 2.5, except possibly in the two
configurations
  (E1) |V| = 16, |Z| = 2, Q ≅ S_3 × S_3, |G| = 1152;
  (E2) |V| = 16, |Z| = 6, |Q| = 18, |G| = 1728.

*Proof.* |Q| ≥ 6 and |Z| ≥ rad|V| (Lemma 3.1(a)), so |V|·rad|V| ≤ 333, i.e. |V| ∈ {4, 9, 16, 25, 36, 64, 81}.
- |V| ∈ {4, 9, 25}: Theorem 2.8 (2.S_4^− needs |G| ≥ 7·49·48 > 2000).
- |V| = 36 = 4·9: |Z| ≥ 6, |Q| ≤ 9. Q acts irreducibly on V_2 ≅ F_2² (image ⊇ C_3) and on V_3 ≅ F_3² (image C_4, Q_8
  or SL(2,3)), so 12 | |Q|: impossible.
- |V| = 64: |Q| ≤ 15 and O_2(Q) = 1 (Lemma 3.1(b)); the non-abelian groups of order ≤ 15 with O_2 = 1 are S_3, D_10,
  D_14, all Z-groups: Corollary 2.6(b).
- |V| = 81 = 3⁴: |Q| ≤ 8, O_3(Q) = 1, so Q ∈ {D_8, Q_8} (S_3 has O_3 ≠ 1); |Z| = 6 would give |Q| ≤ 4, so |Z| = 3
  and gcd(|Q|, |F|) = 1: Corollary 2.6(c).
- |V| = 16: Q is conjugate in Sp(4,2) to a group of r4_sp42.txt (**GAP**: all solvable non-abelian subgroups of
  Sp(4,2) with no nonzero invariant isotropic subspace, up to conjugacy): D_10, three groups of order 18
  ((C_3×C_3):C_2, C_3×S_3 twice), C_5:C_4, two classes of S_3×S_3, (C_3×C_3):C_4, and one of order 72. All but the
  last have abelian derived subgroup; |Z| ≥ 2 is even and |Q| ≤ 2000/(16|Z|) ≤ 62 excludes order 72. Proposition
  2.5 holds except: Sylow 2-subgroup C_2 × C_2 (multiplier C_2), i.e. S_3 × S_3, which needs |Z| = 2 (E1); Sylow
  3-subgroup C_3 × C_3 with 3 | |Z|, i.e. order 18 with |Z| = 6 (E2) (|Z| ≥ 12 would give |Q| ≤ 10). D_10, C_5:C_4
  have cyclic Sylow subgroups; (C_3×C_3):C_4 occurs only with |Z| = 2, where 3 ∤ |F|. ∎

**Theorem 3.3 (computer-assisted, the two exceptional configurations).** P(G, χ) holds for every solvable core
pair of order 1152 or 1728 (**GAP**).

*Computation.* r4_scan.g applies to every SmallGroup of order 1152 (157877 groups, 385 s) and 1728 (47937 groups,
65 s) the necessary conditions Z(G) cyclic, Z(G) ≤ F(G), Z(F(G)) = Z(G), |F/Z| a square > 1, G/F non-abelian, and
then the exact group condition (every abelian normal subgroup central): 22 groups of order 1152 and 16 of order
1728 remain (r4_scan_1152.txt, r4_scan_1728.txt). r4_sc.g (r4_sc_scan.txt) records Q, whether Q′ is abelian, and
whether θ extends (some character of degree θ(1) in the faithful blocks):
- all 38 have Q′ abelian; θ extends in 30 of them, which are covered by Theorem 2.4;
- 1728_30138, 1728_30141 (Q ≅ (C_3×C_3):C_2, θ does not extend, block degrees 12, 12): every faithful
  character is monomial (r4_core_1728ne.txt), so they carry no core pair;
- 1152_157464–157466, 157475–157477 (Q ≅ S_3 × S_3, θ does not extend, block degrees 8,8,8,8,8,16): every
  character of the faithful block is non-monomial (r4_core_scfail.txt), so LC holds (|B| + |NM| = 12 > 7,
  r4_lc.log), and independently the round-3 companion test UK holds (r4_tests_scfail.log).

(For the six groups of order 1152 the non-monomiality of the degree-8 characters also follows from Lemma 2.1:
8 = [G:H]·16/|W| needs |W| = 2[G:H] ≤ 4, so an index-2 subgroup of S_3 × S_3 — which contains C_3 × C_3 — would fix
a Lagrangian; GAP is used only for the block degrees.)

**Corollary 3.4.** P(G, χ) holds for every solvable core pair of order ≤ 2000. Hence Conjecture 2.3 holds for every
finite group of order ≤ 2000.

*Proof.* Q abelian: [R3 Thm 3.6(b)]. Q non-abelian: Proposition 3.2 with Theorems 2.4, 2.8, 3.3. Then [R2r Thm 2]
and [R3 Cor 2.4]. ∎

This replaces the order-by-order searches of round 2 and round 3 (search_r2.md, [R3 §5]) for orders ≤ 1000 by
the same argument; those searches remain an independent check for |G| ≤ 1000. Orders 1024 (2-groups) and 1536
(408 641 062 groups) need no search.

## 4. Checks (**GAP** 4.16.1; sanity checks of the theorems, not used in the proofs except where stated)

- r4_sc_le768.txt: the 85 solvable core groups of order ≤ 600 or 768 ([R3 §5]). The 37 with Q non-abelian (as many
  as the 35 + 2 groups that needed the UK test in round 3; the other 48 have Q abelian) all have Q′ abelian (Q ∈ {S_3, Q_8, D_10, C_3×S_3,
  (C_3×C_3):C_2}), θ extending, and SC true — as Theorem 2.4 predicts.
- r4_scan_{648,1296,1944}.txt and r4_sc_scan.txt: the core groups with Q non-abelian of orders 648 (4), 1296 (7),
  1944 (5). The SL(2,3) ones (648_531–533, 1296_2893–2895, 1944_2293, 2294, 3448) fail SC, have θ extending, and
  all seven characters of every faithful block are non-monomial (r4_core_scfail.txt), as the proof of Theorem 2.7
  shows; every one of their 30 faithful blocks passes LC (r4_lc.log, one line per distinct block type of a
  group) and UK (r4_tests_scfail.log, 19 distinct blocks). The others (Q ≅ Q_8, S_3) pass SC.
- r4_lc.log: LC (with GAP's monomiality flags) holds for all 100 solvable entries (distinct block types of each
  group) in r2r_core*.txt, r3_core768.txt and r4_core_scfail.txt (TOTAL solv_LC = 100 of 100); it fails for all 33
  non-solvable entries, which need no block certificate ([R3 Cor 2.2]).
- r4_sl2.txt: the solvable non-abelian irreducible subgroups of SL(2, p), p = 3, 5, 7, agree with Dickson's list.

## 5. What is proved, and the remaining gap

Proved (quantifiers as stated):
- For every finite G, Z ≤ Z(G), λ ∈ Irr(Z): the counting inequality (∗∗) (Theorem 1.1), criterion SC (Corollary
  1.3) and the length criterion LC (Theorem 1.4).
- (R) for every solvable core pair with (G/F(G))′ abelian and θ extending to G (Theorem 2.4); explicit families
  (Corollary 2.6), including G/F(G) ≅ S_3 for every F(G).
- (R) for every solvable core pair with |F(G) : Z(G)| = p², except possibly G/F(G) ≅ 2.S_4^− (Theorems 2.7, 2.8).
- With GAP for Sp(4,2) and two order scans: P(G, χ) for all solvable core pairs of order ≤ 2000, and Conjecture 2.3
  for all groups of order ≤ 2000 (Corollary 3.4).

Remaining gap: (R) for solvable core pairs in which
  (G1) Q = G/F(G) has non-abelian derived subgroup (smallest open shapes: Q ≅ S_3 ≀ C_2 on 2^{1+4}, order ≥ 2304;
       Q ≅ 2.S_4^− on p^{1+2}, p ≡ ±1 mod 8; Q = SL(2,3) acting on larger V), or
  (G2) Q′ is abelian but θ does not extend to G (the obstruction needs a Sylow subgroup of Q with nontrivial Schur
       multiplier at a prime dividing |F|; first instances are the six groups of order 1152, settled by LC).
In case (G2) the least-degree characters of the block can be monomial (1728_30138), so Lemma 2.2 has no analogue;
in case (G1) (St) fails (SL(2,3), S_4, 2.S_4^−).

## 6. Failed attempts

1. SC alone does not reach SL(2,3): the three degree-2 characters form one free Lin(Q)-orbit, and (∗∗) only forces
   a_{θ̂} = θ̂(1 + η_j) for one j. The Weil-type element of [R3 Prop 4.4] and Ind from the C_3 subgroup together
   exclude only two of the three values of j. The length criterion with Lemma 2.1 replaced this.
2. LC alone fails for 2.S_4^−: all eight characters of the block are non-monomial (Lemma 2.1, for p ≥ 7), but
   |B| + |NM| = 16 < 18 = Σ β(1); SC fails as well (three characters with stabilizer smaller than their degree).
3. The projective (non-extension) analogue of Lemma 2.2: Theorem 1.1 holds, but U_λ need not consist of
   non-monomial characters, and the stabilizer of the least-degree characters need not be trivial.
4. Products M_λ · M_1 ⊆ M_λ (M(G) is a semiring, by Mackey) give further linear constraints (a_χ · π ∈ M_λ for
   inflated permutation characters π); for SL(2,3) with π = Ind_{Q_8} 1 or Ind_{C_3} 1 they give no contradiction.

## 7. Replay

From this folder, GAP = gap, PY = python3.

```bash
$GAP -q -o 4g r4_sp42.g < /dev/null        # -> r4_sp42.txt (anisotropic subgroups of Sp(4,2), <1 s)
$GAP -q -o 2g r4_sl2.g  < /dev/null        # -> r4_sl2.txt  (<1 s)
$GAP -q -o 4g r4_sc_le768_run.g < /dev/null  # -> r4_sc_le768.txt (85 groups, 21 s)
for n in 648 1152 1296 1728 1944; do
  (echo "N:=$n;; LO:=1;; HI:=NrSmallGroups($n);; OUTF:=\"r4_scan_$n.txt\";;"; cat r4_scan.g) > r4_scan_run_$n.g
  $GAP -q -o 4g r4_scan_run_$n.g < /dev/null   # 1152: 385 s; 1728: 65 s; others < 10 s
done
$GAP -q -o 6g r4_sc_scan_run.g < /dev/null   # -> r4_sc_scan.txt (54 groups, 64 s)
$GAP -q -o 8g r4_core_run.g  < /dev/null     # -> r4_core_scfail.txt (15 groups, 61 s)
$GAP -q -o 8g r4_core_run2.g < /dev/null     # -> r4_core_1728ne.txt (19 s)
$PY -I r3_tests.py r4_core_scfail.txt > r4_tests_scfail.log          # TOTAL {'UK': 25}
$PY -I r4_lc.py r2r_core300.txt r2r_core400.txt r2r_core384.txt r2r_core460.txt r2r_core600.txt \
    r2r_core576.txt r3_core768.txt r4_core_scfail.txt > r4_lc.log      # solv_LC = 100 of 100
```

r4_sc_scan_run.g, r4_core_run.g and r4_core_run2.g are r4_sc.g / r4_core.g with the id list prepended (the lists
are the ids of r4_scan_*.txt, resp. the SC failures and the two non-extension groups of order 1728).

## 8. Handoff

- **Goal.** Prove (R): every solvable core pair with G/F(G) non-abelian has a non-free central block; equivalently
  finish Conjecture 2.3 (I_G = 0 ⇒ G monomial).
- **Assumptions.** Textbook character theory *(cited)*: Clifford and Gallagher theory, extension criteria
  ([I] 6.17, 8.16, 11.7, 11.22, 11.31), [I] Cor 2.30, C_G(F(G)) ≤ F(G), Dickson's subgroups of SL(2,p),
  Hölder–Burnside–Zassenhaus, trivial Schur multiplier of generalized quaternion groups, [Go] 5.4.10. Round-2/3
  results listed in §0. GAP 4.16.1 and its SmallGroups library for §3–4.
- **Result.** Criteria SC and LC (any group). (R) for metabelian tops with θ extending (S_3, Z-groups, coprime
  metabelian, binary dihedral, Q_8, …), for |F(G):Z(G)| = p² except the binary octahedral top, and — with GAP for
  Sp(4,2) and the orders 1152, 1728 — for all solvable core pairs of order ≤ 2000. Conjecture 2.3 holds for every
  group of order ≤ 2000.
- **Failed attempts.** §6.
- **Evidence.** r4_sp42.txt, r4_sl2.txt, r4_sc_le768.txt, r4_scan_{648,1152,1296,1728,1944}.txt, r4_scan_1152.time,
  r4_sc_scan.txt, r4_core_scfail.txt, r4_core_1728ne.txt, r4_tests_scfail.log, r4_lc.log; scripts r4_*.g, r4_lc.py.
- **Replay command.** §7.
- **Next test.** (1) Non-extension case (G2) for metabelian Q: use the character-triple isomorphism to a central
  extension of Q and redo Lemmas 2.2–2.3 for projective characters, together with Lemma 2.1 for non-monomiality;
  the 1152 family is the model. (2) Non-metabelian Q: combine (∗∗) with LC orbit by orbit (a weighted LC) and test
  it on 2^{1+4}_+.(S_3 ≀ C_2) (order 2304, constructible as GL(2,3) ∘ GL(2,3) extended by the swap) and on
  7^{1+2}.2.S_4^− with UK. (3) An independent check of Theorem 2.7 and Proposition 3.2.


## Corrections after a second check

* R1: all faithful blocks in the cases treated are Galois-conjugate; this is used implicitly and is
  now stated.
* R2: the parenthetical after Theorem 3.3 stops at "would fix a Lagrangian". It continues: C_3 × C_3
  acts on F_2⁴ as V_a ⊥ V_b with non-isomorphic irreducible planes, so its only invariant planes are
  V_a and V_b, which are non-degenerate (no invariant Lagrangian). The conclusion of Theorem 3.3 is
  unaffected.
* R3: a typo in §4 (see the second check report for the exact place).
* The order-≤2000 claim was re-checked independently: Proposition 3.2 is a theorem for every order;
  order 1024 has no core pair, order 1536 is covered by Corollary 2.6(a); only orders 1152 and 1728
  need scans, and the second check's own scans found the same groups.
