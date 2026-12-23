# GEOMETRY-16 — products of compact complex spaces and strict lcK structures

Source: M. Stanciu, *On products of locally conformally Kähler manifolds*, arXiv:2609.05964
(paper text: `papers/2609.05964.txt`, read in full). Final section, Question:

> If X, Y are positive dimensional compact complex spaces, can X × Y admit a strict lcK structure?

**Verdict: PARTIAL.** No counterexample exists in a large class, which includes every
construction built from non-normal gluing (nodal or cuspidal curves, P^n with points or
subvarieties identified, and so on). The full answer "no" is proved when:

* (Theorem B) one factor contains a positive-dimensional irreducible compact subvariety W
  whose resolution W' has b_1(W') = 0. Examples: a rational curve, a nodal or cuspidal
  rational curve, or a factor whose normalisation is simply connected; or
* (Theorem A) **both** factors contain a positive-dimensional irreducible compact subvariety
  whose resolution is a compact Kähler manifold. In particular this holds when **both
  factors contain a compact curve**, so it covers every product of two singular curves, a
  curve times any space that contains a curve, and products of compact Kähler spaces,
  Moishezon spaces and Fujiki class C spaces.

The case left open: neither factor has a subvariety as in Theorem B, and one factor contains
no positive-dimensional subvariety with a Kähler resolution (so it contains no compact curve).
Section 7 describes this case and names the missing steps.

No literature was consulted, as the task required. The definitions of Preda–Stanciu
(PS23b, PS26) are not reproduced in 2609.05964. Section 1 therefore fixes a definition and
shows that the usual variants agree on products.

---

## 0. Conventions

* A complex space is reduced, paracompact and Hausdorff. An lcK structure only sees the
  reduction, and (X × Y)_red = X_red × Y_red. X and Y are compact and connected, with
  dim X, dim Y ≥ 1. If they are not connected, apply everything to each product of
  connected components.
* A smooth function or form on a complex space is locally the restriction of a smooth
  function or form under a local embedding into some C^N. Smooth partitions of unity exist.
  The pull-back of a smooth form by a holomorphic map, from a manifold or from a space, is
  well defined.
* A **Kähler form** on an open set U of a complex space is a form that is locally
  ω = i∂∂̄φ, where φ is the restriction of a smooth strictly plurisubharmonic (psh)
  function on an ambient open set of C^N. Here are the consequences used below.
  (K1) The restriction of ω to a closed subspace is again Kähler.
  (K2) If F: M → U is holomorphic and M is a manifold, then F^*ω = i∂∂̄(φ∘F) is a smooth,
       closed, semipositive (1,1)-form.
  (K3) At a point where F is an immersion, F^*ω is positive on the image of dF.
  (K4) At a regular point of U, ω is a positive definite Hermitian form.
  Defining Kähler forms instead by potentials with pluriharmonic differences, or as
  restrictions of ambient Kähler forms, gives the same (K1)–(K4) locally. Nothing else is
  used.
* Complex spaces are triangulable, hence locally contractible, so covering-space theory
  applies. Also Ȟ^1(P, R) = H^1(P, R) = Hom(π_1(P), R) for connected P.

## 1. lcK structures on spaces, the weight character, strictness

**Definition (homothety form).** An lcK structure on a complex space Z consists of an open
cover (U_i), Kähler forms ω_i on U_i, and constants c_ij > 0 such that ω_i = c_ij ω_j on
U_i ∩ U_j.

**Definition (conformal form, Preda–Stanciu style).** Here the data are a smooth Hermitian
form Ω on Z, an open cover (U_i) and smooth f_i: U_i → R such that e^{-f_i} Ω is Kähler on
U_i.

*The two forms are equivalent on Z = X × Y.* In the conformal form, set
ω_i = e^{-f_i} Ω. On overlaps ω_i = e^{f_j - f_i} ω_j, and both forms are closed. Let g be
f_j - f_i and let A be a local irreducible component of Z. On the regular part of A,
d(e^{g} ω_j) = 0 gives dg ∧ ω_j = 0. Every local irreducible component of X × Y has complex
dimension ≥ 2, being a product of local components of positive dimensions. In dimension
≥ 2, wedging with a Hermitian form is injective on 1-forms, so dg = 0 on the connected set
Reg(A). The function g is continuous and locally the germ of Z is a connected union of
local components through the point, so g is locally constant. This gives homothety data.

Conversely, given homothety data, use a smooth partition of unity to solve
h_i - h_j = log c_ij with smooth h_i (the sheaf of smooth functions is fine). Then
Ω := e^{-h_i} ω_i is global, and f_i := -h_i. Hence the two definitions agree on products,
and they also agree with the covering description below.

**Weight character.** The constants c_ij form a Čech 1-cocycle in the constant sheaf R_{>0},
so they define a class in H^1(Z, R_{>0}) = Hom(π_1 Z, R_{>0}). Concretely, pull everything
back to the universal cover p: Z̃ → Z. There the class dies, so there are locally constant
a_i on p^{-1}(U_i) such that

  ω̃ := e^{a_i} p^*ω_i

is a global Kähler form on Z̃, unique up to a positive constant. For each deck
transformation γ, the form γ^*ω̃ is again locally a constant times p^*ω_i, so
γ^*ω̃ = χ(γ) ω̃ for a constant χ(γ) > 0. The map χ: π_1(Z) → R_{>0} is a homomorphism,
called the **weight character**.

The same construction works for **semi-lcK data** on any connected space P: closed
semipositive smooth local forms ω_i' with ω_i' = c_ij ω_j'. It is natural. If G: P → Z is
holomorphic, then the data G^*ω_i with cocycle c_ij∘G have character χ∘G_*.

On a manifold M, semi-lcK data give a global form Ω' = e^{-h_i} ω_i' and a closed 1-form
θ = -dh_i with dΩ' = θ ∧ Ω'. The periods of θ are the logarithms of χ (up to a fixed
sign), so χ = 1 if and only if θ is exact.

**Strict.** The structure is globally conformally Kähler (gcK) if some Kähler form ω' on Z
is conformal to it: ω'|U_i = e^{u_i} ω_i with u_i smooth. It is strict lcK if it is not gcK.

**Lemma 1.1.** On Z = X × Y, an lcK structure is strict if and only if χ ≠ 1.

*Proof.* If χ = 1, then ω̃ is π_1-invariant and descends to a Kähler form conformal to the
ω_i, so the structure is gcK. If the structure is gcK with ω', the dimension argument above
makes u_i locally constant. Then p^*ω' and ω̃ are both locally constant multiples of p^*ω_i.
Their ratio is locally constant on the connected Z̃, hence a constant. Since p^*ω' is
deck-invariant, χ = 1. ∎

**Splitting.** π_1(X × Y) = π_1(X) × π_1(Y), so χ(a, b) = χ_X(a) χ_Y(b). Here χ_X is the
character of the induced structure on the slice X × {y_0}, and likewise for χ_Y. Thus a
strict lcK structure on X × Y induces lcK data on every slice, with characters χ_X and χ_Y.

## 2. Slice lemma: the volume of compact slices is a deck invariant

**Lemma 2.1 (slice lemma).** Let X × Y carry an lcK structure with character
χ = χ_X · χ_Y. Let S be a compact connected complex manifold of dimension d ≥ 1, and let
s: S → X be holomorphic and birational onto a positive-dimensional irreducible subvariety
W ⊂ X. (A resolution of W is the standard choice; generically finite onto W is enough.)
Suppose χ_X ∘ s_* = 1 on π_1(S). Then χ_Y = 1. The same holds with the roles of X and Y
exchanged.

*Proof.*
1. *A closed form on S × Ỹ.* Let q: Ỹ → Y be the universal cover. Pull the lcK data back
   by s × q: S × Ỹ → X × Y. This gives semi-lcK data with character
   (χ_X∘s_*) · (χ_Y∘q_*) = 1 · 1 (Section 1, naturality). So there is a global closed,
   smooth, semipositive form Ω̂ on S × Ỹ. Locally it is e^{a}(s × q)^*ω_i with a constant.
   For δ ∈ π_1(Y) acting on Ỹ, the map (s × q)∘(id × δ) equals s × q. Hence
   (id × δ)^*Ω̂ is again locally a constant times the same local forms. Comparing with the
   universal-cover construction on S̃ × Ỹ gives **(id × δ)^*Ω̂ = χ_Y(δ) Ω̂**.
2. *Slice volume.* For ỹ ∈ Ỹ set v(ỹ) := ∫_S ι_ỹ^*(Ω̂^d), where ι_ỹ(x) = (x, ỹ). Locally,
   ι_ỹ^*Ω̂ = e^{a} s^*(ω_i|X×{y}), and ω_i|X×{y} is Kähler on X by (K1). By (K2) and (K3),
   ι_ỹ^*Ω̂ is semipositive on S and positive on the dense open set where s is an immersion
   onto regular points of W. Hence 0 < v(ỹ) < ∞.
3. *Equivariance.* We have ι_{δỹ} = (id × δ)∘ι_ỹ. So
   v(δỹ) = ∫_S ι_ỹ^*((id × δ)^*Ω̂)^d = χ_Y(δ)^d v(ỹ).
4. *v is constant.* Let μ: Y'' → Y be the disjoint union of resolutions of the irreducible
   components of Y. It is a proper surjection from a compact manifold. Its base change
   μ̃: Ỹ'' := Y'' ×_Y Ỹ → Ỹ is proper and surjective, and Ỹ'' is a covering of Y'', hence a
   manifold. Let K be a connected component of Ỹ''. The form (id × μ̃)^*Ω̂ is smooth and
   closed on the manifold S × K, by (K2). The maps S → S × K, x ↦ (x, k), are homotopic,
   so the integrals ∫_S of the pulled-back closed 2d-form are equal. This gives
   v∘μ̃ = constant on K. The sets μ̃(K) are closed because μ̃ is proper. They form a
   locally finite family, since a compact set has compact preimage and so meets finitely
   many K, and they cover Ỹ. Suppose they split into two families with no member of one
   meeting a member of the other. Then the two unions are disjoint closed sets covering Ỹ,
   which contradicts connectedness. So v is constant on Ỹ.
5. Steps 3 and 4 with v > 0 give χ_Y(δ)^d = 1, so χ_Y(δ) = 1 for every δ. ∎

**Corollary 2.2.** For an lcK structure on X × Y, χ_X = 1 if and only if χ_Y = 1. In
particular, for a strict structure both slice structures (on X × {y} and on {x} × Y) are
strict.

*Proof.* If χ_X = 1, apply Lemma 2.1 with S a resolution of an irreducible component of X. ∎

**Corollary 2.3.** In a strict lcK structure on X × Y, the following holds for each factor,
say X. For every positive-dimensional irreducible compact subvariety W ⊂ X with
resolution W', χ_X restricted to π_1(W') is nontrivial. In particular b_1(W') > 0, because
χ_X factors through H_1(W', Z)/torsion.

## 3. A degenerate Vaisman lemma

**Lemma 3.1.** Let M be a compact connected Kähler manifold with Kähler form ω_0 and
dim_C M = N ≥ 2. Let Ω' be a smooth real (1,1)-form that is semipositive everywhere and
positive definite on some nonempty open set U. Let θ be a closed real 1-form with
dΩ' = θ ∧ Ω'. Then θ is exact.

*Proof.* Write θ = θ_h + du with θ_h harmonic. Replacing Ω' by e^{-u}Ω' keeps
semipositivity and positivity on U and makes the Lee form θ_h. On a compact Kähler
manifold θ_h = η + η̄ with η a holomorphic 1-form, and holomorphic forms are closed. With
Jα = i^{q-p}α, this gives Jθ_h = -iη + iη̄, so d(Jθ_h) = 0 and θ_h ∧ Jθ_h = 2i η ∧ η̄ ≥ 0.
Therefore

  d(Ω' ∧ Jθ_h ∧ ω_0^{N-2}) = θ_h ∧ Ω' ∧ Jθ_h ∧ ω_0^{N-2} = 2 Ω' ∧ (iη ∧ η̄) ∧ ω_0^{N-2}.

The right side is a wedge product of semipositive (1,1)-forms, so it is ≥ 0 pointwise.
At a point of U where η ≠ 0, it is > 0: there Ω' ∧ ω_0^{N-2} is a strictly positive
(N-1, N-1)-form and iη ∧ η̄ is semipositive and nonzero. By Stokes the integral over M is
0, so η = 0 on U. Then η ≡ 0 by the identity theorem on connected M, so θ_h = 0 and θ is
exact. ∎

(The proof is Vaisman's argument. Only semipositivity and positivity on an open set are
used. This weak positivity is all that survives pull-back to a resolution of singular
factors.)

## 4. Main theorems

**Theorem A.** Let X and Y be compact connected complex spaces of positive dimension.
Suppose there are positive-dimensional irreducible compact subvarieties W_1 ⊂ X and
W_2 ⊂ Y whose resolutions W_1' and W_2' are compact Kähler manifolds. Then X × Y admits no
strict lcK structure.

*Proof.* Let F = ν_1 × ν_2: M := W_1' × W_2' → X × Y. Then M is compact, connected and
Kähler, with dim M ≥ 2. Pull back the lcK data by F. By Section 1 this gives a global
form Ω' = F^*Ω and θ with dΩ' = θ ∧ Ω', with character χ∘F_*. The form Ω' is semipositive
by (K2). It is positive on the dense open set of points over (w_1, w_2) with w_k a regular
point of W_k where ν_k is biholomorphic. There W_1 × W_2 is locally a submanifold of a
local embedding of X × Y, and a Kähler form restricts to a positive form on it.
Lemma 3.1 makes θ exact, so χ∘F_* = 1. Restricting to W_1' × {pt} gives χ_X∘ν_{1*} = 1 on
π_1(W_1'). By Lemma 2.1 with S = W_1', χ_Y = 1. By Corollary 2.2, χ_X = 1, so χ = 1 and the
structure is not strict (Lemma 1.1). ∎

**Theorem B.** Suppose X contains a positive-dimensional irreducible compact subvariety W
whose resolution W' has b_1(W') = 0, or more generally has χ_X trivial on π_1(W'). Then
X × Y admits no strict lcK structure for any compact Y of positive dimension.

*Proof.* Corollary 2.3, then Corollary 2.2. ∎

**Corollaries.**
1. **Products of two (possibly singular, reducible, non-normal) compact curves are never
   strict lcK.** Normalisations of curves are compact Riemann surfaces, which are Kähler.
2. If both X and Y contain a compact curve, X × Y is not strict lcK.
3. If X is a curve, X × Y is not strict lcK whenever Y contains a compact curve, or some
   component of X has rational normalisation.
4. Products of compact spaces whose irreducible components have Kähler resolutions are not
   strict lcK. This includes compact Kähler spaces (blow-ups preserve Kählerness),
   Moishezon spaces (projective resolutions) and Fujiki class C spaces.
5. If either factor contains a rational curve, or a subvariety whose resolution is simply
   connected, the product is not strict lcK.

## 5. Candidate counterexamples, and why they fail

*Gluing gives strict lcK spaces that are also Kähler, so Vaisman's theorem fails for spaces
that are not locally irreducible.* Take X = P^2 with two points p and q identified. It is
Kähler, since ω_FS descends: on two transverse planes meeting at a point, any pair of
Kähler potentials φ_1(z) + φ_2(w) - φ_1(0) is ambient strictly psh. Also H^1(X, R) = R.
Let X̃ be the Z-chain of copies of P^2, with q_k glued to p_{k+1}. The forms λ^k ω_FS on
the copies give a Kähler form with the shift acting by λ, so the structure is strict
(χ ≠ 1). The nodal rational curve behaves the same way, with every hermitian form Kähler
in dimension 1. These spaces are presumably of the kind PS23b Ex. 4.5 points to; that
example was not checked.

*Taking products kills these structures.* On X × Y, the gluing locus becomes
{x_0} × Y, which is positive-dimensional. A Kähler form on the glued germ must restrict to
the same form on the common subspace {x_0} × Y from either branch. In the chain cover, that
forces the slice volume ∫_{x̃×Y} Ω̃^m to be the same on adjacent copies, while the deck
shift multiplies it by λ^m. This is Lemma 2.1 in its simplest form.

For the nodal or cuspidal rational curve C, the normalisation is P^1, which has b_1 = 0.
Theorem B kills C × Y for every Y, including P^1 and Hopf surfaces. For P^2 with points
glued, W = X with W' = P^2 kills X × Y for every Y.

The two-sided grid (nodal curve × nodal curve) also fails: the same slice-volume identity
on P^1 × P^1 forces both homothety factors to be 1.

*Where Stanciu's smooth proof needs smoothness.* The proof uses de Rham Künneth on forms,
the bidegree splitting, finite-dimensional twisted Bott–Chern groups (elliptic theory on
the compact manifold X), Lemma 3.1 (Stokes on the manifold Y), OV24 Thm 18.37
([ω]_BC = 0 ⇒ lcK with potential) and OVV24 Thm 3.3 / Cor 3.4. Gluing breaks local
irreducibility, and with it the reduction to the normalisation. The slice lemma here works
on the space directly and does not need that reduction.

## 6. What is proved, with quantifiers

For all compact connected reduced complex spaces X and Y of positive dimension, and every
lcK structure on X × Y (any of the equivalent definitions in Section 1):

* (2.2) χ_X = 1 ⇔ χ_Y = 1.
* (2.3) If the structure is strict, then χ_X|π_1(W') ≠ 1 for every positive-dimensional
  irreducible W ⊂ X with resolution W', and likewise for Y.
* (A) If X ⊃ W_1 and Y ⊃ W_2 are positive-dimensional irreducible subvarieties with Kähler
  resolutions, then the structure is not strict.

## 7. Gap: what remains open

A strict lcK X × Y, if one exists, must satisfy all of the following:

(i) For both factors, χ is nontrivial on the resolution of every positive-dimensional
    irreducible subvariety. So there are no rational curves, and every resolution of a
    subvariety has b_1 > 0.
(ii) At least one factor, say Y, contains no positive-dimensional irreducible subvariety
    with a Kähler resolution. In particular Y contains no compact curve, so dim Y ≥ 2, and
    Y is not of class C. Examples of this type: Inoue-type surfaces, Oeljeklaus–Toma
    manifolds, and singular surfaces obtained by contracting all curves of a Kato or
    Inoue–Hirzebruch surface, for instance cusp contractions.

Two missing steps would close the question.

* **Smooth Y.** Run Stanciu's argument with the smooth factor in the Bott–Chern role and
  the resolution X' of the other factor in the "Lemma 3.1" role. Every step goes through:
  Lemma 3.1 holds for degenerate forms by the integral identity above, and the slices
  {x} × Y carry honest Hermitian forms. The exception is OVV24 Thm 3.3, which would be
  needed for "lcK with potential manifold × resolution of a singular space with a
  degenerate (semipositive, generically positive) form". OVV24's proof was not consulted.
* **Singular Y with no curves.** After resolution the forms degenerate along X' × (exceptional
  set). That set maps to points, so neither Lemma 2.1 nor Lemma 3.1 applies to it.
  Needed: degenerate versions of OV24 Thm 18.37 and OVV24 Thm 3.3, or a twisted
  Bott–Chern theory on singular compact spaces.

No counterexample is known. Every construction that exploits singularities (gluing,
non-normality, cusps on curves with rational normalisation) is ruled out above.

## Replay

Pure proof, no computation. To check, re-read Lemmas 2.1 and 3.1. Their only inputs are
(K1)–(K4), covering theory and Stokes / homotopy invariance on compact manifolds.

## Next test

Test whether OVV24 Thm 3.3 (lcK with potential × any compact manifold) holds when the
second factor carries only a semipositive, generically positive form. That settles the case
where Y is a smooth curve-free manifold and X is an arbitrary singular space.
