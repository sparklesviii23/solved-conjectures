# WAVE2_IMAR-19 / WAVE2_IMAR-20: Burciu–Palcoux Questions 11.8 and 11.9

Source: S. Burciu, S. Palcoux, *Burnside type results for fusion categories*, arXiv:2302.07604v11
(local text `source paper 2302.07604.txt`). Not peer reviewed. Written 2026-12-24.

## Summary of the answer

* **Q11.8, FPdim part: answered, No.** A non-trivial perfect integral modular fusion category
  has FPdim ≥ 3600 (Theorem 1). Z(Vec_{A5}) has FPdim 3600, so 3600 is the minimum.
* **FPdim = 3600 (Theorem 2).** A perfect integral modular category of FPdim 3600 is either
  Z(Vec_{A5}^ω) for some ω ∈ H³(A5, C^×), which has rank 22, or a category with no proper
  non-trivial fusion subcategory of type T1 = [1, 6^9, 10^8, 15^7, 30] (rank 26) or
  T2 = [1, 6^9, 10^8, 15^11] (rank 29). In every case the rank is ≥ 22.
* **Q11.8, rank part: still open, but restricted (Theorem 3).** A non-trivial perfect integral
  modular category of rank < 22 has FPdim ≥ 14400, with one possible exception: a category with no
  proper non-trivial fusion subcategory of FPdim 10800 and type
  T* = [[1,1],[6,1],[10,1],[12,2],[15,3],[20,4],[30,9]] (rank 21).
* **Q11.9, dimension part: answered, No (Corollary 4).** A non-trivial semisimple factorizable
  perfect Hopf algebra over C has dimension ≥ 3600. D(A5) attains 3600 and has 22 irreducible
  representations.
* **Q11.9, representation count: open, restricted (Corollary 4).** Fewer than 22 irreducible
  representations forces dim H ≥ 14400, or dim H = 10800 with Rep(H) of type T*.

Theorem 1 does not use the source's Corollary 10.10 or the p^a q^b theorem. It uses standard
facts about modular categories (§2), the absence of perfect groups of order < 60 (GAP), and a
Burnside-type argument on the characters of the Grothendieck ring (Lemmas K, A, C and D).

---

## 1. Definitions and source results (quoted from the local text)

Grouplike element, Definition 1.3 (text layer, formula partly garbled): "For any hypergroup (H, B),
an element a ∈ B with aa∗ = N^1_{a,a∗} 1 … is called a grouplike element of (H, B)." In a fusion
ring N^1_{a,a∗} = 1, so a grouplike basis element is an invertible simple object.

Perfect, Definition 2.45: "A hypergroup (H, B) is called perfect if it has no nontrivial grouplike
elements." A fusion category C is perfect if K(C) is perfect, which means that **1 is the only
invertible simple object**.

Hopf version, §11.1, p. 36: "a Hopf algebra A is called perfect if Rep(A) is perfect, i.e. G(A∗) is
a trivial group". The same sentence recalls that a finite-dimensional semisimple Hopf algebra A over C
is factorizable if and only if Rep(A) is modular, and that Z(Rep(A)) = Rep(D(A)).

Modular case, Remark 11.13 (paraphrase): a modular fusion category C is perfect iff its universal
grading group is trivial, i.e. C_ad = C. This uses (C_pt)′ = C_ad, [EGNO15, Cor. 8.22.8].

Integral (standard, not defined in the source): FPdim(X) ∈ Z for every object X. Modular (source §10):
a premodular category, meaning a braided spherical fusion category, whose S-matrix is invertible.

Results of §11 behind the numbers 22 and 3600 (paraphrased):
* Lemma 11.4: the universal grading group of Rep(G) is Z(G).
* Corollary 11.5: Z(Rep(G)) is perfect iff G is perfect with trivial centre.
* Corollary 11.7: for a non-abelian finite simple group G, Z(Rep(G)) is perfect.
* After Corollary 11.7, the source says Z(Rep(A5)) is perfect integral modular of FPdim 60² = 3600,
  "of rank 22 and type [[1, 1], [3, 2], [4, 1], [5, 1], [12, 10], [15, 4], [20, 3]]".
  GAP confirms this (`groups.log`).
* Questions 11.8 and 11.9 (verbatim in the release READMEs) ask whether 22 and 3600 are the minimal
  rank and FPdim.
* Other source results used only as cross-checks: Remark 1.20 (Cauchy type), Corollary 10.10
  (FPdim is powerful), Proposition 10.11, Proposition 10.13 (Deligne and Feit–Thompson argument).

## 2. Standard facts used

C is a non-trivial perfect integral modular category with N = FPdim(C) and Irr(C) = {1 = X_0, …, X_{m−1}}.
Numbering marked (†) is from memory and was not checked against a local copy. Items marked [src] are
cited, with that numbering, in the source itself.

* **F0 (dimensions).** Integral implies pseudo-unitary, with a spherical structure whose
  dimensions are the FPdims [ENO05, Props. 8.23–8.24 (†)]. Pivotal structures form a torsor over
  Aut_⊗(id_C) ≅ Hom(U(C), C^×) [GN08, Prop. 3.9, src Lemma 11.1]. For perfect modular C, U(C) = 1
  (Remark 11.13). So C has exactly one pivotal structure, and d_X := dim X = FPdim X ∈ Z_{≥1}.
  Perfectness gives d_X = 1 ⇔ X = 1.
* **F1 (Verlinde characters).** S = (s_{XY}) is symmetric and invertible, and s_{1Y} = d_Y. For each X,
  h_X(Y) := s_{XY}/d_X defines a ring homomorphism K(C) → C [EGNO15, Prop. 8.13.11 (†)]. The h_X are
  pairwise distinct, because their rows are proportional to rows of the invertible S. So they are all
  m characters of K(C) ⊗ C. Also h_1(Y) = d_Y.
* **F2.** h(Y) is an eigenvalue of the fusion matrix N_Y. So it is an algebraic integer, and
  |h(Y)| ≤ FPdim(Y) by the Frobenius–Perron theorem.
* **F3.** h(Y*) = conj(h(Y)) for every character h of a fusion ring (src §1.1: "well known").
* **F4.** If h ≠ h_1 then Σ_Y d_Y h(Y) = 0. Proof: R = Σ d_Y Y satisfies Y·R = d_Y R, so
  h(Y)h(R) = d_Y h(R), and h(R) ≠ 0 would force h = h_1.
* **F5.** f(h) := Σ_Y h(Y)h(Y*). Then f(h_X) = N/d_X², which is an integer, so d_X² | N
  [EGNO15, Prop. 8.14.6 and its proof; src Remark 1.20]. By F3, Σ_Y |h_X(Y)|² = N/d_X².
* **F6 (Galois).** Let F be the Galois closure of the field generated by all h_X(Y), and Γ = Gal(F/Q).
  For σ ∈ Γ, σ∘h_X is a character, so σ∘h_X = h_{σX} for a permutation X ↦ σX. Since h_1 is
  rational, σ1 = 1. Since f(σ∘h) = σ(f(h)) = f(h) ∈ Q, F5 gives d_{σX} = d_X.
* **F7 (divisibility).** s_{XY}/d_X = h_X(Y) and s_{XY}/d_Y = h_Y(X) are algebraic integers. With
  g = gcd(d_X, d_Y) and Bezout a d_X + b d_Y = g, the number β_{XY} := g s_{XY}/(d_X d_Y) =
  a h_Y(X) + b h_X(Y) is an algebraic integer. Also h_X(Y) = (d_Y/g) β_{XY} and σ(β_{XY}) = β_{σX,Y}.
* **F8 (norm).** For an algebraic integer 0 ≠ β ∈ F: Π_σ |σβ| = |N_{F/Q}(β)| ≥ 1. Hence
  Σ_σ |σβ|² ≥ |Γ| by AM–GM, and |σβ| < 1 for all σ is impossible.
* **F9 (subcategories).** For a fusion subcategory E ⊆ C: FPdim(E)·FPdim(E′) = N [EGNO15, Thm. 8.21.5,
  src]. E is modular iff E ∩ E′ = Vec [EGNO15, Cor. 8.20.10, src]. If E is modular then C ≅ E ⊠ E′
  [EGNO15, Thm. 8.21.4, src]. Fusion subcategories of C are again perfect and integral, because
  their invertibles are invertibles of C.
* **F10 (Deligne, src Prop. 10.13).** A symmetric fusion category is Rep(G, z), with FPdim = |G|. Its
  invertible objects are the 1-dimensional representations of G.
* **F11 [DGNO, Thm. 4.64 and Prop. 4.56 (†)].** A non-degenerate C that contains a Lagrangian
  Rep(G) is braided equivalent to Z(Vec_G^ω). For a Tannakian Rep(G) ⊆ C, the de-equivariantization
  C_G is a braided G-crossed category with C ≅ (C_G)^G and FPdim(C_G^0) = N/|G|². The grading is
  faithful: all non-empty components have equal FPdim, and the count is FPdim(C_G) = N/|G|.
* **F12 (simples of equivariantizations, (†) Burciu–Natale 2013).** Simple objects of D^G
  correspond to pairs (G-orbit of X ∈ Irr(D), irreducible α_X-projective representation π of the
  stabilizer G_X), with FPdim = |orbit|·FPdim(X)·dim π. For Z(Vec_G^ω) these are the pairs
  (class of g, irreducible θ_g-projective representation of C_G(g)), where θ_g is the slant product.

## 3. Lemmas

**Lemma S (symmetric subcategories).** Let E ⊆ C be symmetric. Then E ≅ Rep(G, z) with G perfect,
|G|² ≤ N. If E ≠ Vec then |G| ∈ {60, 120, 168, …}, and |G| = 60 only for G = A5.
*Proof.* By F10 and perfectness, G has no non-trivial 1-dimensional representation, so G = [G, G].
Since E ⊆ E′, F9 gives |G|² ≤ |G|·FPdim(E′) = N. The orders of perfect groups up to 168 are
60, 120 and 168, with one group each, and A5 is the group of order 60 (GAP, `groups.log`). ∎

**Lemma R (reduction).** If C has no non-trivial symmetric fusion subcategory, then every fusion
subcategory D is modular and C ≅ D ⊠ D′, where D and D′ are perfect integral modular.
*Proof.* D ∩ D′ is symmetric, hence Vec. Then apply F9. ∎

Call C *simple* if its only fusion subcategories are Vec and C.

**Lemma K (kernel).** Let C be simple and X, Y ≠ 1. Then |h_X(Y)| < d_Y.
*Proof.* Suppose |h_X(Y)| = d_Y. Let K = {W ∈ Irr(C) : h_X(W) = d_W}. If W_1, W_2 ∈ K, then
d_{W_1}d_{W_2} = h_X(W_1 W_2) = Σ N^W h_X(W) with Re h_X(W) ≤ d_W (F2). This forces h_X(W) = d_W for
every constituent W. By F3, K is closed under duals, so K spans a fusion subcategory. By F3,
h_X(Y⊗Y*) = |h_X(Y)|² = d_Y², and the same argument puts every constituent of Y⊗Y* in K. Since
d_Y > 1 (F0), Y⊗Y* has a constituent W ≠ 1. So K ≠ Vec, and K = C by simplicity. Then h_X = h_1,
so X = 1 by F1, a contradiction. ∎

**Lemma C (budget and gcd).** Let X ≠ 1 with d_X = a, and S_X = {Y ≠ 1 : s_{XY} ≠ 0}. With
g_Y = gcd(a, d_Y):
 (i) Σ_{Y∈S_X} (d_Y/g_Y)² ≤ N/a² − 1;
 (ii) gcd{ d_Y²/g_Y : Y ∈ S_X } = 1.
*Proof.* (i) By F5 and F6, Σ_σ Σ_{Y≠1} |h_{σX}(Y)|² = |Γ|(N/a² − 1). By F7 and F8, each Y ∈ S_X
contributes Σ_σ (d_Y/g_Y)² |σβ_{XY}|² ≥ (d_Y/g_Y)² |Γ|.
(ii) By F4, 0 = Σ_Y d_Y h_X(Y) = 1 + Σ_{Y∈S_X} (d_Y²/g_Y) β_{XY}. So 1/M is an algebraic integer,
where M is the gcd, and M = 1. ∎

**Lemma A (no prime-power dimensions).** If C is simple, then no simple object has dimension p^r > 1.
*Proof.* Suppose d_X = p^r. If p | d_Y then p | d_Y²/g_Y. So by Lemma C(ii) some Y ∈ S_X has
p ∤ d_Y, hence g_Y = 1 and β := β_{XY} = h_X(Y)/d_Y ≠ 0. By F6 and Lemma K,
|σβ| = |h_{σX}(Y)|/d_Y < 1 for all σ, where σX ≠ 1. This contradicts F8. ∎

**Lemma D (edge count).** The relation Y ∈ S_X is symmetric, since S is symmetric. Let A and B be
two dimension classes, with n_A and n_B objects. Then Σ_{X∈A} |S_X ∩ B| = Σ_{Y∈B} |S_Y ∩ A|.

Test B is Lemma C applied to every dimension class. A *neighbour vector* of X counts the members of
S_X in each class. Test E is Lemma D, checked with the min and max of the neighbour-vector entries
allowed by Test B. Both tests are implemented exactly in `check_types.py`; the docstring has details.

## 4. Theorem 1 (FPdim < 3600)

**Theorem 1.** No non-trivial perfect integral modular fusion category has FPdim < 3600.

*Proof.* Let C be a counterexample with N minimal.
1. By Lemma S, |G|² ≤ N < 3600 gives |G| < 60, so G = 1: C has no non-trivial symmetric subcategory.
2. By Lemma R and minimality, C is simple. A proper decomposition D ⊠ D′ would have
   1 < FPdim(D), FPdim(D′) < N, giving a smaller counterexample.
3. By F0, F5 and Lemma A, the type of C is 1 plus simples of dimensions d with d > 1, d² | N, d² < N,
   and d not a prime power. These satisfy Σ d² = N − 1. `enum_dims.py` shows that this is solvable
   only for N ∈ {1800, 2700, 3528}, with six types (`enum_dims_3600.log`).
4. Each of the six types fails Test B or Test E (`check_types_below3600.log`). Hand certificates:
   * N = 1800, type [1, 6^9, 10^8, 15^3]. Take X of dimension 6; the budget is 1800/36 − 1 = 49.
     The costs and factors are: class 6, cost 1, factor 6; class 10, cost 25, factor 50; class 15,
     cost 25, factor 75. A gcd of 1 needs factors 6, 50 and 75, at cost 51 > 49.
   * N = 3528, type [1, 6^34, 14^5, 21^3]. For X of dimension 6 the budget is 97. Class 6 has cost 1,
     factor 6; class 14 has cost 49, factor 98; class 21 has cost 49, factor 147. All three are
     needed, at cost 99 > 97.
   * N = 2700, type [1, 6^9, 10^8, 15^3, 30]. For X of dimension 30 the budget is 2 and every cost
     is 1. The factors are 6, 10, 15 and 30, no two of which are coprime.
   * N = 2700, types [1, 6^9, 10^8, 15^7], [1, 6^9, 10^17, 15^3] and [1, 6^34, 10^8, 15^3].
     - For X of dimension 6 (budget 74; factors 6, 50, 75; costs 1, 25, 25), S_X contains exactly
       one object of dimension 10 and one of dimension 15.
     - For X of dimension 10 (budget 26; factors 18, 10, 45; costs 9, 1, 9), S_X contains exactly one
       object of dimension 6 and one of dimension 15.
     - Lemma D for the classes 6 and 10 then gives n_6 = n_10, but the counts are 9 ≠ 8, 9 ≠ 17 and
       34 ≠ 8.

   So no counterexample exists. ∎

Consistency check: the three surviving N are powerful, as src Corollary 10.10 requires. They also
have at least three prime factors, as the p^a q^b theorem requires.

## 5. Theorem 2 (FPdim = 3600)

**Theorem 2.** Let C be perfect integral modular with FPdim 3600. Then exactly one of the
following holds.
(a) C ≅ Z(Vec_{A5}^ω) for some ω. Then rank 22, of type [[1,1],[3,2],[4,1],[5,1],[12,10],[15,4],[20,3]].
(b) C is simple of type T1 = [1, 6^9, 10^8, 15^7, 30] (rank 26) or T2 = [1, 6^9, 10^8, 15^11] (rank 29).
In particular rank(C) ≥ 22.

*Proof.* Suppose C has a non-trivial symmetric E. By Lemma S, |G| = 60 and G = A5. Z(A5) = 1 forces
z = 1, so E is Tannakian. FPdim(E′) = 60 and E ⊆ E′ give E = E′, so E is Lagrangian, and F11 gives
C ≅ Z(Vec_{A5}^ω). By F12 its rank is the sum, over the classes of A5, of the number of
θ_g-projective irreducible representations of C(g). The centralizers are A5, V4, C3, C5 and C5
(GAP). The cocycle θ_1 is trivial, and H²(C3) = H²(C5) = 0. For an involution g, θ_g depends only on
the restriction of ω to V4. `slant.py` checks all eight standard 3-cocycles on V4. They represent the
eight classes of H³(V4, U(1)), since their restriction invariants differ. For each of them every θ_g
is symmetric, hence a coboundary. So all five classes give the untwisted count 5 + 4 + 3 + 5 + 5 = 22,
with the same dimensions.

Suppose instead that C has no non-trivial symmetric subcategory. A factorization D ⊠ D′ with both
factors non-trivial would contradict Theorem 1, so C is simple. Of the 222 types allowed by Lemma A,
only T1 and T2 survive Tests B and E (`check_types_3600.log`). ∎

## 6. Theorem 3 (rank < 22)

**Theorem 3.** Let C be non-trivial, perfect, integral and modular, with rank < 22. Then
FPdim(C) ≥ 14400, unless C is simple of FPdim 10800 and type T* = [[1,1],[6,1],[10,1],[12,2],[15,3],[20,4],[30,9]].

*Proof.* Let 3600 < N < 14400 (N ≤ 3600 is done by Theorems 1 and 2).
1. **No symmetric subcategory.** A factorization into non-trivial factors would need N ≥ 3600², so C
   is simple. `sweep.py` runs Lemma A and Tests B and E over every N < 14400
   (`sweep_14400.log`, about 1 minute). The smallest surviving rank is ≥ 24 for every N ≠ 10800.
   At N = 10800 the only survivor of rank < 22 is T* (`rank_below22_survivors.log`).
2. **Some symmetric E ≠ Vec.** By Lemma S, |G| < 120 gives G = A5, E Tannakian. Then
   N/3600 = FPdim(C_{A5}^0) ∈ Z, so N = 3600m with m ∈ {2, 3}. Write D = C_{A5}, which is faithfully
   graded by A5 with components of FPdim m (F11).
   - **D is pointed.** Each simple of C has FPdim |orbit|·FPdim(X)·dim π (F12). Since C is integral,
     FPdim(X) is rational, hence an integer. Σ_{X∈D_g} FPdim(X)² = m ≤ 3, so FPdim(X) = 1 and every
     component has m invertible objects.
   - **Counting simples by class (F12).**
     - Identity component: A5 fixes 1 and permutes the other m − 1 ≤ 2 objects. This action is
       trivial, because A5 is simple. The unit gives 5 simples, and each other object gives
       ≥ 4 (projective irreducibles of A5: 5 or 4, since SL(2,5) has 9 irreducibles, GAP).
     - Each of the two classes of order 5: C(g) = C5 acts trivially on m ≤ 3 points, and
       H²(C5) = 0, so the class gives 5m simples.
     - Class of order 3: 3m if C3 acts trivially, and ≥ 1 otherwise.
     - Involution class: ≥ 1.
   - **Totals.** m = 2 gives rank ≥ 5 + 4 + 20 + 6 + 1 = 36. m = 3 gives rank ≥ 5 + 8 + 30 + 1 + 1 = 45. ∎

## 7. Hopf algebras (Q11.9)

**Corollary 4.** Let H be a non-trivial (dim H > 1) semisimple factorizable perfect Hopf algebra over C.
Then Rep(H) is perfect integral modular (src §11.1), with FPdim = dim H and rank = the number of
irreducible representations. Hence:
(i) dim H ≥ 3600, attained by D(A5), which has 22 irreducible representations;
(ii) if dim H = 3600, Rep(H) is of type (a) or (b) of Theorem 2, so H has ≥ 22 irreducible
representations;
(iii) if H has < 22 irreducible representations, then dim H ≥ 14400, or dim H = 10800 with Rep(H)
simple of type T*.

## 8. Remaining cases (explicit proof gaps)

1. **Rank part of Q11.8 and Q11.9.** Not settled. A positive example must have FPdim ≥ 14400, or be
   simple of FPdim 10800 and type T*. The release README records, from a search snippet not
   checked locally, that integral modular data of rank ≤ 13 contain no non-trivial perfect case.
2. **Type T* at N = 10800.** X6 and X10 are the unique objects of their dimensions, so they are
   Galois-fixed and their rows h_{X6} and h_{X10} are integer-valued. Even so, the coarse row
   constraints still allow 321 633 labelled rows for X6 and 96 561 for X10. Excluding T* needs fusion
   rules, cross-orthogonality of the two rows, or Gauss-sum / T-matrix constraints. **GAP** (proof gap).
3. **Types T1 and T2 at N = 3600.** These are not excluded (**GAP**). They are not needed for either
   question, since their FPdim is not < 3600 and their rank is ≥ 22.
4. Citations marked (†) were taken from memory and not checked against local copies.

## 9. Replay

```
cd .
P=python3
$P -I enum_dims.py 3600            # -> enum_dims_3600.log  (survivors 1800, 2700, 3528)
$P -I check_types.py 1800 2700 3528 # -> check_types_below3600.log (all excluded)
$P -I check_types.py 3600          # -> check_types_3600.log (T1, T2 survive)
$P -I sweep.py 14400               # -> sweep_14400.log (~1 min; min surviving rank 21 at 10800 only)
$P -I slant.py                     # -> slant.log
gap -q groups.g   # -> groups.log (perfect group orders; type of Z(Vec_A5))
```

## 10. Handoff

* **Goal.** Answer Burciu–Palcoux Q11.8 and Q11.9: is there a non-trivial perfect integral modular
  category, or a semisimple factorizable perfect Hopf algebra, with rank < 22 or FPdim < 3600?
* **Assumptions.** Standard facts F0–F12 (§2). Those marked (†) are cited from memory. The sources
  were local files only.
* **Result.**
  - FPdim part: No, for both questions (Theorem 1, Corollary 4). 3600 is the minimum.
  - FPdim 3600 classified up to the two simple types T1 and T2; rank ≥ 22 there (Theorem 2).
  - Rank part: open. Rank < 22 forces FPdim ≥ 14400, except for the simple type T* at 10800
    (Theorem 3).
* **Failed attempts.**
  - T1: the vanishing-sum argument for the dimension-30 row fails, since the relation 1 − 6 − 10 + 15 = 0
    is consistent.
  - T*: counting integer rows of X6 and X10 is not decisive.
  - The first sweep enumerated neighbour vectors explicitly and was too slow. It was replaced by the
    exact support-based ranges; outputs are identical on N ≤ 3600.
* **Evidence.** Files in this folder: answer.md, enum_dims.py, check_types.py, sweep.py, slant.py,
  groups.g, and the *.log files.
* **Replay command.** See §9.
* **Next test.**
  - Exclude T* at N = 10800, using the integer rows of X6 and X10 together with cross-orthogonality
    Σ_Y h_{X6}(Y) h_{X10}(Y) = 0, the S-symmetry 6 h_{X6}(Y) = d_Y h_Y(X6), and the Gauss-sum
    congruences (1 + θ6 = θ12a + θ12b and 1 + Σ_{15} θ ∈ {0, 4} follow from v_5(τ) = 1 and v_2(τ) = 2).
  - Then extend the sweep past 14400. That needs a treatment of Rep(SL(2,5), z) and of Rep(A5) with
    m ≥ 4.
