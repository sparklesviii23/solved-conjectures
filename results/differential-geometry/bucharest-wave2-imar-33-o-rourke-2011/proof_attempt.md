# WAVE2_IMAR-33: proof that every slice curve lives on a cone to both sides

Source: J. O'Rourke and C. Vîlcu, "Conical existence of closed curves on convex polyhedra", arXiv:1102.0823v2, Section 8.1 (open problem: slice curves).
Status: **PROVED**, with no extra hypotheses. The plane Π may pass through vertices of P and may contain edges of P. Visibility from the apex is included.

## 0. Definitions (as in the paper)

- P is the surface of a convex polyhedron with nonempty interior. Π is a plane meeting int(P). The slice curve is C = P ∩ Π.
- C lives on a cone to its side L if three conditions hold:
  - some vertex-free one-sided neighbourhood N_L of C exists;
  - C ∪ N_L is isometric to a subset of a cone Λ (cone angle ≤ 2π; a cylinder counts as a cone of angle 0);
  - the image of C encloses the apex.
- "Isometric" means an isometry of C ∪ N_L with its intrinsic flat metric onto its image. This is how the paper uses the notion (proof of Lemma 3: the cone depends only on the left neighbourhood).
- C is visible from the apex if every generator of Λ meets C exactly once.

**Theorem.** Let H be either closed half-space bounded by Π, and let P_H = P ∩ H. Then C lives on a cone Λ_H to the P_H side and is visible from its apex. The cone Λ_H is unique by the paper's Lemma 3. Its angle is |τ_H| = |2π − Ω_H|, where Ω_H is the total curvature of the vertices of P in int(H).
- If Ω_H < 2π, the apex lies on the P_H side.
- If Ω_H > 2π, P_H lies on the unbounded side.
- If Ω_H = 2π, Λ_H is a cylinder.

Applying the theorem to both half-spaces shows that every slice curve lives on a cone to both sides, as conjectured.

The same proof works with no change when C = ∂F for a face F of P, on the side away from F. This is the "other side of a convex curve" case that the brief isolates.

## 1. Reduction: the angle bounds q_j < θ_j < 2π − q_j

Let Q = Π ∩ conv P, a convex polygon with ∂Q = C. Let c_1, …, c_m be its vertices, q_j ∈ (0, π) its interior angles and ℓ_j its side lengths. Let θ_j be the total surface angle of P_H at c_j.

Let K = conv(P_H). Its surface is P_H ∪ Q, and Q is a face of K, because Π supports K and K ∩ Π = Q.

**(a) Points of C that are not vertices of Q.** Such a point x lies in the relative interior of an edge of the face Q of K. So the total angle of K at x is 2π. Its Q-part is π, hence θ(x) = π and C is straight there on the P_H side. This holds even when x is a vertex of P lying on Π: that vertex's curvature then sits on the other side.

**(b) Vertices of Q.** Each c_j is a vertex of the 3-polytope K. Its tangent cone is pointed and full-dimensional, and its spherical section σ_j is a convex spherical polygon with nonempty interior, contained in an open hemisphere. The sides of σ_j are the face angles of K at c_j: one side is q_j, and the others add up to θ_j.
- The curvature of K at c_j is positive: 2π − q_j − θ_j > 0, so θ_j < 2π − q_j.
- The strict polygon inequality in σ_j gives q_j < θ_j. Equality would require every vertex of σ_j to lie on the arc of side q_j, which is impossible since σ_j has interior.

So, with ε_j := π − q_j > 0 (the exterior angle of Q, Σ ε_j = 2π) and τ_j := π − θ_j (the turn of C at c_j on the P_H side):

    |τ_j| < ε_j  for all j,     τ_H := Σ τ_j = 2π − Ω_H ∈ (−2π, 2π)     (Gauss–Bonnet).   (1)

A small one-sided neighbourhood of C in P_H is flat; vertices of P off Π are at positive distance. The germ of P_H along C is therefore given by the data (ℓ_j, θ_j) alone (Collar Lemma, §5). Everything below uses only (1) and the closure of Q.

## 2. The key planar inequality

Number the sides 0, …, m−1. Corner j lies between side j−1 and side j (indices mod m).
- Put G_0 = 0 and G_k = ε_1 + … + ε_k. G_k is the heading of side k of Q, and G_m = 2π.
- Put H_0 = 0 and H_k = τ_1 + … + τ_k. H_k is the heading of side k of the developed chain, and H_m = τ.
- The closure of Q is Σ_{k<m} ℓ_k e^{iG_k} = 0.

**Lemma A.** If |τ_j| ≤ ε_j for all j, then

    S := Σ_{k=0}^{m-1} ℓ_k cos(H_k − τ/2) ≥ 0,

and S > 0 if |τ_j| < ε_j for all j.

*Proof.* Let β = τ/2, so |β| ≤ π. Let ψ be the piecewise-linear function on [0, 2π] with ψ(G_k) = H_k − β for k = 0..m. Then:
- ψ(0) = −β and ψ(2π) = β;
- every slope (τ_{k+1}/ε_{k+1}) lies in [−1, 1], so ψ is 1-Lipschitz.

*A zero G\* in [|β|, 2π − |β|].* If β = 0, take G\* = 0. If β > 0, then ψ(G) ≤ G − β < 0 for G < β, and ψ(G) ≥ β − (2π − G) > 0 for G > 2π − β. By the intermediate value theorem, ψ has a zero in [β, 2π − β]. The case β < 0 is symmetric.

*Pointwise domination.* Take x ∈ [0, 2π) and put d = |x − G\*|. Then
- |ψ(x)| = |ψ(x) − ψ(G\*)| ≤ d;
- if x ≥ G\*, then |ψ(x)| ≤ |ψ(2π)| + (2π − x) = |β| + 2π − x ≤ G\* + 2π − x = 2π − d;
- if x ≤ G\*, then |ψ(x)| ≤ |ψ(0)| + x = |β| + x ≤ 2π − G\* + x = 2π − d.

So |ψ(x)| ≤ min(d, 2π − d) ≤ π. Since cos is even and decreasing on [0, π], this gives

    cos ψ(x) ≥ cos(min(d, 2π − d)) = cos(x − G*).                                              (2)

Summing (2) at x = G_k with weights ℓ_k:

    S ≥ Σ ℓ_k cos(G_k − G*) = Re(e^{−iG*} Σ ℓ_k e^{iG_k}) = 0.

*Strictness.* If all |τ_j| < ε_j, every slope of ψ lies in (−1, 1). Then |ψ(x) − ψ(y)| < |x − y| for x ≠ y.
- When β ≠ 0, the zero satisfies |β| < G\* < 2π − |β| strictly.
- Every bound above is then strict at every node G_k ≠ G\*. At G_0 = 0 the bound |β| < min(G\*, 2π − G\*) is also strict when β ≠ 0.
- At most one node can equal G\*, and m ≥ 3, so at least one term with ℓ_k > 0 is strict. Hence S > 0. ∎

The inequality is sharp. Take ψ = min(G − β, 2π + β − G), the extreme case τ_j = +ε_j and then −ε_j. Then cos ψ(G) = cos(G − β) and S = 0. So the visibility margin can be arbitrarily small for nearly degenerate slices.

## 3. Development and visibility from the holonomy centre

Develop the strip as the infinite chain Γ with vertices P_0 = 0 and P_{k+1} = P_k + ℓ_k e^{iH_k}, the strip on the left, extended so that it is invariant under the holonomy g(z) = P_m + e^{iτ} z. This g maps side k to side k+m.

**Case τ ≠ 0.** g is a rotation by τ about a = P_m/(1 − e^{iτ}). Since 1/(1 − e^{iτ}) = i e^{−iτ/2}/(2 sin(τ/2)),

    Im a = Re(e^{−iτ/2} P_m) / (2 sin(τ/2)) = S / (2 sin(τ/2)).                                  (3)

Im a is the signed distance of a from the line of side 0, positive on the left. By Lemma A and (1), S > 0. So a lies strictly to the left of side 0 if τ ∈ (0, 2π), and strictly to the right if τ ∈ (−2π, 0).

Relabelling cyclically, with side k as side 0, preserves every hypothesis, including the closure of Q. It conjugates g by an isometry. So the same holds for every side k. Since g is a rotation about a, it also holds for all sides of the infinite chain Γ.

**Case τ = 0.** g is the translation by v = P_m. Formula (3) becomes Re(e^{−iH_k} v) = S_k > 0: every side has a positive component along v.

## 4. The cone

Take τ ∈ (0, 2π). The triangles T_k = (a, P_k, P_{k+1}) are nondegenerate and positively oriented. Let α_k ∈ (0, π) be the angle of T_k at a, and β_k, γ_k its angles at P_k and P_{k+1}.

At P_k the ray towards a lies inside the left angle θ_k, because a is strictly left of both incident lines. This is a direct check in the cases θ_k ≤ π and θ_k > π. Hence θ_k = γ_{k−1} + β_k. The case k = m (that is, k = 0) follows from g-invariance, since g(T_0) = (a, P_m, P_{m+1}).

Summing the angles of T_0, …, T_{m−1}:

    Φ := Σ α_k = mπ − Σ_k θ_k = Σ (π − θ_k) = τ.

So the rays aP_0, …, aP_m are strictly increasing in angle and span exactly τ < 2π. The fan F = T_0 ∪ … ∪ T_{m−1} is a simple polygon, star-shaped from a.

Glue the rays aP_0 and aP_m by g. This turns the infinite sector {a + s(x − a) : s ≥ 0, x ∈ F} into a cone Λ of angle τ, and turns F into a cone disk Λ_F ⊂ Λ.

The image C' of P_0 … P_m is a simple closed polygon on Λ. It has:
- side lengths ℓ_k;
- angle θ_k on the apex side, at every corner;
- the apex enclosed;
- exactly one intersection with each generator. It is a radial graph, so C is visible.

For τ ∈ (−2π, 0), mirror the construction. The chain turns clockwise around a, the cone angle is |τ|, and the left (strip) side of C' is the unbounded side of Λ, with angles θ_k. For τ = 0, Γ is a graph over the v-axis, and the quotient R²/⟨v⟩ is a cylinder whose generators (lines ⊥ v) each meet C' once.

## 5. Collar Lemma: transfer to P

**Collar Lemma.** Let S and S' be flat surfaces whose boundary components C and C' are closed geodesic polygons, with no cone points near them. Suppose they have the same side lengths ℓ_k and the same angles θ_k ∈ (0, 2π) on the surface side. Then some neighbourhoods U ⊃ C and U' ⊃ C' are isometric, by an isometry that maps corners to corners.

*Proof.* Choose ρ < min ℓ_k / 2 so that each ball B(c_k, ρ) is isometric to the planar sector {u e^{iφ} : u < ρ, 0 ≤ φ ≤ θ_k}.

Let M_k be side k with its end pieces of length ρ/2 removed. For small w, the inward normal map M_k × [0, w) → S is an isometric embedding. Call its image R_k.

Then U = ∪B_k ∪ ∪R_k is a neighbourhood of C, and every piece is isometric to a model piece that depends only on (ℓ_k, θ_k, ρ, w). The same holds in S'.

The piecewise model isometries agree on the overlaps B_k ∩ R_k and B_{k+1} ∩ R_k. These overlaps are connected, and on each one both maps fix the same boundary segment and the same side. An isometry of a connected flat region is determined by its 1-jet at one point. So the pieces glue to an isometry U → U'. ∎

Apply the lemma with S = P_H and S' = Λ (the apex side of C' when τ > 0, the unbounded side when τ < 0, the cylinder when τ = 0). Both satisfy §1 and §4: vertices of P on C are boundary corners with sector angle θ_j < 2π, and P_H is flat near C. So C ∪ N_H with N_H = U ∖ C lies isometrically on Λ_H, the image of C encloses the apex, and C is visible from the apex. This proves the Theorem.

The cone angle is |τ_H| = |2π − Ω_H|. The apex curvature is min(Ω_H, Ω_C + Ω_other), which matches the paper's Theorem 2 formula.

## 6. Remarks

- **What is actually proved.** The proof uses only one property of the side angles: there is a convex polygon Q with the same side lengths and angles q_j with q_j < θ_j < 2π − q_j. Any polygonal closed curve whose one side satisfies this lives on a cone to that side, with visibility. Slice curves satisfy it on both sides, with Q the slice polygon itself.
- **Corollary.** By §7.1 of the paper, visibility gives a simple development C^x for every cut point x. This strengthens O'Rourke's theorem (Comput. Geom. 24, 2003) that slice curves develop without overlap.
- **Lemma 3 of the paper** gives uniqueness of Λ_H.
- **Degenerate cases.**
  - Π a supporting plane: if Π contains a face F, then C = ∂F and only the non-face side is meaningful. The theorem covers it.
  - Flat P (a doubly covered polygon): the slice segment is a 2-gon with q = 0 and ε = π, so Lemma A applies with m = 2. Strictness still holds because θ ∈ (0, 2π) when Π crosses the interior.
- **Where the paper's method stalls.** Lemma 5 moves curvature across corner by corner and needs the reflex side angle θ_j ≥ π, which fails for slices. The proof here never moves curvature. It shows directly that the holonomy centre sees every side (Lemma A).

## 7. Evidence and replay

Code is in `code/`, pure Python 3 (no numpy):

    cd state/jobs/bucharest-unsolved/solve/WAVE2_IMAR-33/code
    python3 sim.py A 20000 1      # real slices, trihedral corners; check q<=θ<=2π−q and visibility: 0 fails
    python3 sim.py B 20000 2      # free angles θ_j∈[q_j,2π−q_j]: 0 fails
    python3 stress.py 100000 7    # 3..30 corners, thin Q, extreme angles; only "fails" are exact-boundary θ with margin ~1e-8 (equality case of Lemma A)
    python3 check_lemma.py 50000 3  # checks G* ∈[|β|,2π−|β|], pointwise (2), and swept angle Φ=τ: 0 violations, |Φ−τ|≤9e-16

Next test (optional): a Lean or interval-arithmetic formalisation of Lemma A, which is an elementary 1-Lipschitz/cosine argument.
