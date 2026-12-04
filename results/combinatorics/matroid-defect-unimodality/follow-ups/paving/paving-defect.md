# Sinclair Conjecture C: a paving reduction and an infinite family

Work over Q; all these ranks agree over R. Use the original indexing by the **number of derivatives**. Setup: Thomas Sinclair, *The radial derivative on the graded Möbius algebra*, [v2, §2](https://arxiv.org/html/2608.18519v2). This note proves restricted positive results, not the general conjecture. No novelty or publication claim.

## All simple paving matroids, including rank at most five

Let F be the basis polynomial of a rank-r simple paving matroid on n elements. Let E=e_(r−1) be the elementary symmetric polynomial, and write ∂^jG for the linear span of all j-fold coordinate derivatives. Under the polynomial embedding in Sinclair Prop. 2.2, every flat basis vector g_x maps to its basis polynomial. Thus v_r maps to F, and v_(r−1) maps to E, as (r−1)-sets are all independent. The first radial derivative gives Dβ v_r = r v_(r−1). All subsequent uses of Dβ, with current rank j≤r−1, act as j/(n−j+1) times the sum of ordinary coordinate derivatives: each flat at target rank j−1≤r−2 has exactly j−1 elements. Conversely, both derivative families are attained. Hence

    Cβ_k = ∂^k F + ∂^(k−1) E,    C0_k = ∂^k F   (1≤k≤r).

In particular the graded defect Cβ/C0, shifted down by one, is a cyclic module generated in degree zero over the standard graded commutative derivative algebra. Its Hilbert function has no gaps: if δ_k=0 (k≥1), all later defects vanish. Also δ_1≤1.

**Right endpoint for every simple rank r≥2 matroid.** The vectors ∂_iF are independent. If Σ a_i ∂_iF=0, extract the coefficient of a basis of a hyperplane H to obtain Σ_(i outside H) a_i=0. Induct downward. Given a flat L of rank ≤r−2, there are d≥2 covering flats L', and their differences L'−L partition its outside elements. Sum the already-zero outside sums of those L': the result is (d−1)Σ_(i outside L) a_i=0. Thus the outside sums of singletons and the empty flat vanish; subtraction gives every a_i=0. Transposing the classical basis-incidence catalecticant gives h0_(r−1)=h0_1=n. Only n monomials of degree one exist, so δ_(r−1)=0. Also δ_r=δ_0=0.

**Corollary: every simple paving matroid of rank ≤5 satisfies C.** For ranks r≤5 the only possible nonzero entries are δ_1,δ_2,δ_3 (a shorter prefix in smaller ranks). If there is a positive term then δ_1=1. If δ_2=0, no subsequent positive term can occur. Otherwise δ_2≥1=δ_1. Whether δ_3≤δ_2 or δ_3≥δ_2 the sequence is unimodal, and its remaining entries vanish. Low ranks 0 and 1 are immediate. This argument uses both endpoint control and cyclicity, not mere nonnegativity.

## Closed form in all ranks: disjoint forbidden bases

Take r≥3, s≥1 disjoint r-subsets H_1,…,H_s of an n-set, and assume b=n−sr≥⌊(r−1)/2⌋+1. Let all r-subsets other than H_i be the bases. They satisfy basis exchange: for B,C bases and x∈B−C, if |C−B|=1 the unique exchange gives C; otherwise at most one possible result of exchange can be forbidden, since distinct results share r−1 elements. Every (r−1)-set extends (at most one extension is forbidden and there are at least two), hence this matroid is simple paving, indeed sparse paving. Its defect is

    δ_0=0; δ_1=1; δ_k=s binom(r,k−1) for 2≤k<r/2; δ_k=0 for k≥r/2.

Fix k≥1 and t=r−k. Classical A has rows T (t-subsets), columns S (k-subsets), entries [S∩T=∅ and S∪T is a basis]. Write A=A0−C, with A0(T,S)=[S∩T=∅]. C restricts to coordinates S in holes, permuting them to complementary rows within the same hole; for k,t>0 this is a partial isometry because holes are disjoint. The extra columns, indexed by (k−1)-sets U, are B(T,U)=[T∩U=∅]. B=A0 P, with P(S,U)=[U⊆S]/(n−r+1), by counting extensions outside T. The desired number is rank[A B]−rank A.

When 1≤k<t, col(A0) intersects the coordinate space supported on rows wholly contained in holes only at zero. Indeed columns of A0 are functions of membership bits of T of Boolean degree ≤k. For any T inside a hole choose k+1 elements of T and pair them independently with k+1 distinct outside-all-holes elements. The degree-(k+1) mixed difference over these swaps is zero; if the function is supported in holes its only possibly nonzero term is the original T, whence zero. A0 is injective: it is the k-subset inclusion matrix on complementary rows of size n−t and k≤min(n−t,t). For completeness the general inclusion statement follows by induction: if all level-l evaluations of a homogeneous squarefree k-form vanish, difference along exchanging a and b yields a vanishing (k−1)-form on (l−1)-sets of the remaining n−2 variables; so its coefficients give equality between the original coefficients differing in one variable. All original coefficients are constant, and counting at one l-set makes the constant zero. The k=0 case is immediate.

Therefore Av=Bw implies A0(v−Pw)=Cv, hence v=Pw and CPw=0. The converse is immediate and ker A=0. Consequently δ_k=rank(CP): this is the dimension of coefficient vectors w modulo those for which Bw lies in col(A). For k=1, CP has a single nonzero column. For k≥2, CP splits into s pairwise-disjoint inclusion matrices of (k−1)-subsets in k-subsets of an r-set, each of full column rank by the inclusion statement; columns disjoint from these blocks are zero. This proves the asserted values before the middle. By transposition A_k=A_(r−k)^T and injection on the left half, A already spans the entire target on the right, so δ_k=0 there (also at k=r).

It remains to consider r=2k. On the k-subset coordinate space, A0 is the disjointness/Kneser matrix. Let L_j span the functions [J⊆T] for |J|≤j. Applying A0 to [J⊆T], |J|=j, gives binom(n−k−j,k−j) [J∩T=∅]. By inclusion-exclusion this is its old indicator times λ_j=(−1)^j binom(n−k−j,k−j), modulo L_(j−1). Symmetry shows A0 acts by exactly λ_j on L_j orthogonal to L_(j−1). Since n>2k, |λ_j|>1 for j<k, and |λ_k|=1. For v∈ker A, ||A0v||=||Cv||≤||v|| forces v⊥L_(k−1). All the B columns belong to L_(k−1), so symmetry of A implies col(B)⊆(ker A)^⊥=col(A), hence δ_k=0. This proves the family formula. The nonzero values are increasing until the final drop; in particular this is a non-uniform infinite positive family for Conjecture C.

## Computational check

`replay.py` builds all bases, checks basis exchange and independence through rank r−1, constructs A and B directly from bases and disjointness, and computes ranks over Q (SymPy exact DomainMatrix). `replay.txt` records the resulting vectors. The proof above, not finite replay, covers all sizes.
