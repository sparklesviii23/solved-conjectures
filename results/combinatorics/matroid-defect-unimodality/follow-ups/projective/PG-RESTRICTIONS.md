# A vanishing tail for restrictions of projective geometries

This is a scoped consequence for [Sinclair, arXiv:2608.18519v2](https://arxiv.org/html/2608.18519v2), Conjecture C only, not a proof of the unrestricted conjecture. Throughout, the ground geometry is over a finite field; the Hilbert spaces and complements matrices are over the rationals. A linear subspace has **vector dimension**, not projective dimension.

Let E be a spanning set of projective points in V=F_q^r, and M the induced simple restriction. Call X surviving if X is spanned by the retained points it contains. The rank-j flats of M identify with the surviving j-dimensional subspaces, by Y↦span(Y), inverse X↦E∩X. If every s-dimensional subspace survives, every k-dimensional subspace of dimension k≥s survives: it is the sum of its s-dimensional subspaces.

**1. D-free matrix.** In the rescaled flat basis of Proposition 2.4, multiplying the top by a word of k distinct atom down maps produces the vector with coordinate at a rank-(r−k) flat Y equal to one if the chosen atoms modulo Y are independent, zero otherwise. To see the coefficient, trace the unique chain starting at Y that adjoins the specified atoms in reverse application order. For an independent word the coefficient is thus 1[X∩Y=0], where X is its rank-k span, and each surviving X has such a word. Repeated or dependent words vanish. Hence h⁰_k is the rank of the full-geometry complement matrix T_k with just its surviving columns and rows retained. Here T_k[Y,X]=1[X∩Y=0], dim X=k, dim Y=ℓ=r−k.

**2. Invertibility of T_k over Q.** It is square by Gaussian binomial symmetry. By transpose symmetry assume k≤ℓ. For A of dimension t≤k, on the j-spaces define f_A^j(X)=1[A⊆X]. Counting complements modulo A gives
T_k f_A^k = q^{ℓ(k−t)} ∑_{S≤A} μ(0,S) f_S^ℓ.
Indeed the left side counts complements to Y containing A, zero if A meets Y nontrivially and q^{ℓ(k−t)} otherwise (graphs of linear maps in V/A). The Möbius expansion is the indicator that A∩Y=0. The transpose has the same formula swapping k and ℓ. Thus on the filtration F_t=span(f_A^k: dim A≤t), T_kᵗ T_k acts on F_t/F_{t−1} as the nonzero scalar
q^{ℓ(k−t)+k(ℓ−t)} μ_t²,
where μ_t=(−1)^t q^{t(t−1)/2}. Since F_k contains each point mass on the set of k-spaces, this proves invertibility. It also shows why the complement matrix for arbitrary matroids cannot simply be treated as invertible.

**3. Tail and positivity.** If every s-space survives, then h⁰_k=W_{r−k} and δ_k=0 for k≥s: those complement matrices contain all columns and their retained rows are independent. If instead every (r−k)-space survives and some k-space does not, δ_k≥1. Here all rows remain and some columns are absent. The all-ones vector has a unique representation in the full column basis of T_k: q^{−k(r−k)} times the sum of *all* columns, by uniform complement counts. It cannot be in the span of a proper subset. Nevertheless the enriched module does contain that all-ones vector: D iterated k times on the top gives r(r−1)…(r−k+1) times the radial vector, whose rescaled-flat coordinates are all one (Prop. 2.3).

**Corollaries.**
1. If every 2-space survives, a nonempty deletion (r≥3) has δ=(0,1,0,…,0). There is at most one new column in degree one, and all hyperplanes survive. No deletion has identically zero defect in this setting unless it is empty.
2. If every 3-space survives (r≥3), Conjecture C holds: only δ₁ and δ₂ can be nonzero.
3. If r≥6 and every 4-space survives, Conjecture C holds. Here only δ₁,δ₂,δ₃ can be nonzero, and δ₁≤1. If δ₃>0, not every 2-space survives (otherwise the tail vanishes at 2). All (r−2)-spaces do survive because r−2≥4. Hence δ₂≥1, excluding the only possible valley.
4. Deletion of fewer than q^{s−1} points ensures that every s-space survives, for s≥2: an s-space failing to span has all its retained points in a hyperplane, requiring at least q^{s−1} deletions therein. These bounds are simple sufficient conditions, not sharp classifications of which restrictions satisfy C.

These are mathematical deductions from Sinclair’s definitions, not a priority claim. No formal Lean verification was attempted.
