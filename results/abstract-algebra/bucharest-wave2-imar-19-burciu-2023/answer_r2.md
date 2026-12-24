Not peer reviewed.

# WAVE2_IMAR-19 / WAVE2_IMAR-20, round 2: Burciu–Palcoux Questions 11.8 and 11.9

Source: S. Burciu, S. Palcoux, *Burnside type results for fusion categories*, arXiv:2302.07604v11
(local text `source paper 2302.07604.txt`, Questions 11.8 and 11.9 at lines 2642–2650).
Round 1: `answer.md` (Theorems 1–3, Corollary 4), independently checked in `a separate check (not included)`. This file does
not replace it. Not peer reviewed. Written 2026-12-24.

## Summary

* **Theorem 5 (new).** The type T* = [1, 6, 10, 12², 15³, 20⁴, 30⁹] at FPdim 10800 does not occur.
  The proof is by hand (§2), with an exact computer cross-check. The only input beyond round 1 is
  the Verlinde formula: N_{X6,X6}^{X6} would not be an integer.
* **Theorem 6 (clean form of round-1 Theorem 3).** A non-trivial perfect integral modular fusion
  category of rank < 22 has FPdim ≥ 14400.
* **Theorem 7 (new, computer-assisted).** A non-trivial perfect integral modular fusion category of
  rank < 22 has FPdim ≥ 28224 = 168². The proof has two parts. §3 is structural and by hand: a
  non-simple category with N < 28224 has rank ≥ 22. §4–§5 is an exact sweep: every simple type of
  rank ≤ 21 with N < 28224 is excluded (482 types).
* **Beyond 28224 (partial, §6).** For *simple* categories the sweep reaches 57600: a simple perfect
  integral modular category of rank ≤ 21 has FPdim ≥ 57600. At N = 57600 four types survive and the
  rest was not finished. The non-simple case above 28224 is not done (**GAP**).
* **Q11.9.** Hence a non-trivial semisimple factorizable perfect Hopf algebra with fewer than 22
  irreducible representations has dimension ≥ 28224 (Corollary 8).

Q11.8 and Q11.9 ask whether rank < 22 **or** FPdim < 3600 is possible. The FPdim part was answered
No in round 1. The rank part is still open, but it now needs FPdim ≥ 28224.

---

## 1. Facts used beyond round 1

Notation is as in `answer.md` §2. C is a non-trivial perfect integral modular category,
N = FPdim(C), d_X = FPdim(X) ∈ Z (F0), and h_X(Y) = s_{XY}/d_X are the characters of K(C) (F1).
C is *simple* if its only fusion subcategories are Vec and C. All proofs below are complete, given
round-1 facts F0–F12 and Lemmas K, C and A.

**G1 (Galois action on s).** For σ ∈ Γ (F6) and all X, Y: σ(s_{XY}) = s_{σX,Y} = s_{X,σY}.
*Proof.* σ(s_{XY}) = d_X σ(h_X(Y)) = d_X h_{σX}(Y) = s_{σX,Y}, using d_{σX} = d_X. Apply this to
s_{YX} = s_{XY} to get the second equality. ∎

**G2 (rational rows).** Suppose X is Galois-fixed, i.e. σX = X for all σ ∈ Γ. This holds in
particular when X is the only simple of its dimension (F6). Put c^X_W := h_W(X) = s_{WX}/d_W. Then:
 (a) c^X_W ∈ Z for every W, and c^X_1 = d_X;
 (b) c^X_{σW} = c^X_W for all σ, so c^X is constant on Galois orbits;
 (c) X* ≅ X;
 (d) (d_X / gcd(d_X, d_W)) divides c^X_W;
 (e) if C is simple, then |c^X_W| < d_X for W ≠ 1.
*Proof.*
 (a) By G1, σ(s_{WX}) = s_{W,σX} = s_{WX}, so s_{WX} ∈ Q, and c^X_W is a rational algebraic integer.
 (b) σ(c^X_W) = h_{σW}(X) and σ(c^X_W) = c^X_W.
 (c) Complex conjugation restricted to F lies in Γ, and conj∘h_X = h_{X*}.
 (d) d_W c^X_W = s_{WX} = d_X h_X(W), and h_X(W) is a rational algebraic integer by (a), hence an
     integer.
 (e) This is Lemma K for h_W evaluated at X. ∎

**G3 (class sums).** Let B be a dimension class: the n_B simples of dimension d_B. Then B is a union
of Galois orbits. Put A_B = ⊕_{X∈B} X and c^B_W := h_W(A_B) = Σ_{X∈B} h_W(X). Then:
 (a) c^B_W ∈ Z, and c^B_1 = n_B d_B;
 (b) (d_B / gcd(d_B, d_W)) divides c^B_W;
 (c) A_B* ≅ A_B;
 (d) if C is simple, then |c^B_W| < n_B d_B for W ≠ 1.
*Proof.* As for G2, using σ(Σ_{X∈B} s_{WX}) = Σ_{X∈B} s_{W,σX} = Σ_{X∈B} s_{WX}. For (b):
d_W c^B_W = d_B Σ_{X∈B} h_X(W), and Σ_{X∈B} h_X(W) = (d_W/d_B) c^B_W is a rational algebraic
integer. For (c): duality preserves dimensions. ∎

**V (unit coefficient).** For x ∈ K(C), let τ(x) be the coefficient of 1 in x. Then
τ(x) = (1/N) Σ_W d_W² h_W(x).
*Proof.* S S̄ = N·I and s_{YW} = d_W h_W(Y) give Σ_W d_W² h_W(Y) conj(h_W(Z)) = N δ_{YZ}. Take
Z = 1 and use linearity. ∎

For a self-dual object A with integer row c_W = h_W(A), define S_k := Σ_W d_W² c_W^k. Then by V:
* S_1 = 0 when 1 is not a summand of A;
* S_2 = N · dim End(A);
* S_3 = N · τ(A^{⊗3}), a non-negative integer multiple of N; for A = X simple this is N_{XX}^X;
* S_4 = N · dim End(A ⊗ A).

For two self-dual objects A and A' with integer rows c and c' we get similarly:
* Σ_W d_W² c_W c'_W = N · dim Hom(A, A');
* (1/N) Σ_W d_W² c_W² c'_W = τ(A⊗A⊗A') ∈ Z_{≥0}.

No T-matrix, Gauss sum or Frobenius–Schur indicator is used anywhere in this round.

## 2. Theorem 5: T* is excluded (proof by hand)

**Theorem 5.** No perfect integral modular category has type
T* = [1, 6, 10, 12², 15³, 20⁴, 30⁹] (FPdim N = 10800 = 2⁴·3³·5²).

*Proof.* By round-1 Theorem 3, such a C would be simple.

**The row of X6.** X6 is the only simple of dimension 6. Let c_W := c^{X6}_W (G2). By G2 the c_W are
integers with c_1 = 6 and, for W ≠ 1:
* |c_W| ≤ 5;
* 3 | c_W when d_W ∈ {10, 20}, so c_W ∈ {0, ±3};
* 2 | c_W when d_W = 15, so c_W ∈ {0, ±2, ±4}.

By V with A = X6 (1 is not a summand of X6, and dim End(X6) = 1):
 (L) Σ_W d_W² c_W = 0,
 (Q) Σ_W d_W² c_W² = 10800,
 (K) S_3 = Σ_W d_W² c_W³ = 10800 · N_{X6,X6}^{X6}.
We show that (L), (Q) and (K) are incompatible. In fact S_3 ≢ 0 (mod 27).

**Step 1 (reduction mod 27).** The squares d² mod 27 are:
* d = 1: 1;
* d = 6, 12, 15, 30: 9 (36, 144, 225, 900);
* d = 10: 19;
* d = 20: 22.

Write c = 3e on the classes 10 and 20, with e ∈ {0, ±1}. Let A := Σ c_W over the 15 objects of
dimensions 6, 12, 15, 30, let e_10 be the e-value of X10, and let E := Σ e over the class 20.
* The unit term of S_3 is 216 ≡ 0, and the class-10 and class-20 terms are multiples of 27. Hence
  S_3 ≡ 9 Σ_{6,12,15,30} c³ ≡ 9A (mod 27), because c³ ≡ c (mod 3). So (K) forces 3 | A.
* (L) mod 27 reads 6 + 9A + 19·3e_10 + 22·3E ≡ 0. Divided by 3 this is 2 + 3A + e_10 + 4E ≡ 0 (mod 9).
  With 3 | A this gives e_10 + 4E ≡ 7 (mod 9).

**Step 2 (the solutions).** We have E ∈ [−4, 4] and e_10 ∈ {0, ±1}. The only solutions of
e_10 + 4E ≡ 7 (mod 9) are (E, e_10) ∈ {(4, 0), (2, −1), (−3, 1)}.

**Step 3 (norm budget).** By (Q), Σ_{W≠1} d_W² c_W² = 10764. An object of class 20 with e = ±1 costs
400·9 = 3600.
* E = 4 needs four such objects, which cost 14400 > 10764.
* E = −3 needs at least three, which cost 10800 > 10764.
* So E = 2, with exactly two class-20 objects at c = 3 and the other two at 0 (four non-zero ones
  would cost 14400). Also c_10 = −3, which costs 900.

The objects of dimensions 6, 12, 15 and 30 then carry exactly 10764 − 7200 − 900 = 2664 of (Q). So a
class-15 value ±4, which costs 3600, is impossible. (L) becomes

  36 c_6 + 144 Σ_{12} c + 225 Σ_{15} c + 900 Σ_{30} c = −(6 − 300 + 2400) = −2106.

**Step 4 (parity).** Mod 4 this reads Σ_{15} c ≡ 2. So the number k of class-15 objects with
c = ±2 is odd.

**Step 5.** Divide the budget by 9: 4c_6² + 16(c_a² + c_b²) + 100(k + Σ_{30} c²) = 296, where c_a and
c_b are the class-12 values. So u := k + Σ_{30} c² ∈ {1, 2}, and k = 1.
* u = 1: then c_6² + 4(c_a² + c_b²) = 49. The only solution is c_6 = ±3 with {|c_a|, |c_b|} = {1, 3},
  so |36c_6 + 144(c_a + c_b)| ≤ 108 + 576 = 684. But (L) needs 36c_6 + 144(c_a + c_b) = −2106 ∓ 450,
  which has absolute value ≥ 1656. Impossible.
* u = 2: then one class-30 value is ±1, and c_6² + 4(c_a² + c_b²) = 24. So |c_6| ≤ 4 and
  c_a² + c_b² ≤ 6, which gives |c_a + c_b| ≤ 3. Then |36c_6 + 144(c_a + c_b)| ≤ 144 + 432 = 576. But
  (L) needs this to equal −2106 ∓ 450 ∓ 900, which has absolute value ≥ 756. Impossible.

So 3 ∤ A. Hence S_3 ≢ 0 (mod 27), and N_{X6,X6}^{X6} = S_3/10800 is not an integer. This
contradicts the Verlinde formula. ∎

**Computer cross-check** (`r2_tstar.py` → `r2_tstar.log`, 18 s). This is an independent dynamic
program over the 20 non-unit objects.
* It finds exactly 321 633 labelled integer rows satisfying the bounds, the divisibilities, (L) and
  (Q). This matches the round-1 count.
* Their S_3 residues are: mod 27 only 9 or 18; mod 16 only 0 or 8; mod 25 only 0 or 20.
* None has S_3 ≡ 0 (mod 10800).

A further check: X6 ⊗ X6 = 1 + (dimension 35), and 35 − 6k is not a sum of dimensions from
{6, 10, 12, 15, 20, 30} for k ≥ 1. So in fact N_{X6,X6}^{X6} = 0. The proof above needs only that it
is an integer.

## 3. Theorem 6, and the non-simple case below 28224

**Theorem 6.** A non-trivial perfect integral modular category of rank < 22 has FPdim ≥ 14400.
*Proof.* Round-1 Theorem 3 leaves only the simple type T* below 14400, and Theorem 5 excludes it. ∎

**Lemma N.** Let C be a non-trivial perfect integral modular category that is not simple, with
N < 28224 = 168². Then rank(C) ≥ 22.

*Proof.* Let D be a proper non-trivial fusion subcategory.

**Case 1: C has no non-trivial symmetric subcategory.** By Lemma R, C ≅ D ⊠ D′ with both factors
non-trivial, perfect, integral and modular. By Theorem 1 each factor has FPdim ≥ 3600, so
N ≥ 3600². This is impossible here.

**Case 2: there is a symmetric E = Rep(G, z) ≠ Vec.** By Lemma S, G is perfect with |G|² ≤ N < 168².
GAP (`r2_groups.log`) shows that the perfect groups of order < 168 are 1, A5 and SL(2,5), each unique
of its order. If G = SL(2,5), the subcategory Rep(G/Z(G)) = Rep(A5) ⊂ E is Tannakian, because z acts
trivially on it. If G = A5, then z = 1. In both cases C contains a Tannakian Rep(A5).

By F11, the de-equivariantization C_{A5} is faithfully A5-graded. Every component D_g has FPdim
m := N/3600, and m is an integer because it is a rational algebraic integer. So m ≤ 7.

Every simple of C has FPdim |orbit|·FPdim(X)·dim π (F12). Hence every simple X of C_{A5} has integer
FPdim.

* m = 1 is round-1 Theorem 2(a), with rank 22. m = 2 and m = 3 are round-1 Theorem 3, with ranks
  ≥ 36 and ≥ 45.
* Let 4 ≤ m ≤ 7. D_e := C_{A5}^0 is non-degenerate, integral and hence modular. So d² | m for its
  simples (F5).
  - For m = 5, 6, 7 this forces d = 1.
  - For m = 4, the simples have d ∈ {1, 2}. Since 4 − 1 = 3 is not a sum of 4s, d = 1.
  - So D_e is pointed, with a group A of order m.
* A5 acts on A by group automorphisms, and |Aut(A)| ≤ 6. So the action is trivial.
* Each X ∈ A \ {1} is A5-fixed, with a class α_X ∈ H²(A5, C^×) ≅ Z/2 (GAP).
  - It contributes 5 simples if α_X = 1. (This would include an invertible, which perfectness
    forbids, but the count is all that is needed.)
  - It contributes 4 simples otherwise. These are the irreducibles of SL(2,5) that are non-trivial on
    the centre, of dimensions 2, 2, 4, 6 (GAP).
  - So the identity class of A5 contributes ≥ 5 + 4(m − 1) simples.
* Every other class of A5 contributes ≥ 1 simple, since the grading is faithful. So
  rank ≥ 4m + 5 ≥ 25 for m ≥ 5.
* For m = 4: take g of order 5, with C(g) = C5. Since FPdim(D_g) = 4 < 5, C5 has no free orbit on
  Irr(D_g), so D_g has a fixed simple. H²(C5) = 0, so that simple gives 5 simples of C. Each of the
  two classes of order 5 thus contributes ≥ 5, and rank ≥ 17 + 5 + 5 + 1 + 1 = 29. ∎

## 4. Tests for simple types (exact)

A *type* is the list of dimensions of the simples. For a simple C, Lemma A and F5 restrict the
dimensions to d > 1 with d² | N, d² < N, and d not a prime power. Tests B and E are round 1
(`check_types.py`, unchanged). The new tests follow. Each is a necessary condition proved in §1,
so excluding a type by any of them is a proof.

* **Test F (rational row of a singleton class).** Let X be the only simple of dimension a. There
  must be an integer row c = c^X satisfying all of the following:
  - G2(a, d, e);
  - S_1 = 0 and S_2 = N;
  - n := S_3/N is an integer ≥ 0, and E := S_4/N is an integer;
  - (n, E) is realised by a decomposition X ⊗ X = 1 + Σ_{Z≠1} n_Z Z with Σ n_Z d_Z = a² − 1,
    n_X = n and 1 + Σ n_Z² = E.
  Code: `r2_rows.py` (explicit rows, meet in the middle over dimension classes) and
  `r2_lib.decomposable`.
* **Test J (pairs of rational rows).** For singleton classes a ≠ b, some pair of F-rows (c^a, c^b),
  with some bijection inside each class, must satisfy:
  - d_b c^a_{X_b} = d_a c^b_{X_a} (s is symmetric);
  - Σ d_W² c^a_W c^b_W = 0 (orthogonality);
  - (1/N) Σ d_W² (c^a)² c^b and (1/N) Σ d_W² (c^b)² c^a are non-negative integers (V).
  Code: `r2_joint.py`. Classes with more than 7 objects are not paired; the pair is then reported
  as inconclusive and never excluded.
* **Test G (class sums).** For each class B with n_B > 1, some integer row c^B must satisfy:
  - G3;
  - S_1 = 0 and S_2 = n_B N;
  - S_3/N is a non-negative integer, and S_4/N is an integer.
  Code: `r2_lib.class_candidates`.
* **Test H (residues).** This is G (or F) without the sign condition, checked only modulo each prime
  power q ∥ N, separately for S_3 and S_4. Code: `r2_lib.residue_ok`, using bitmask DP. It is weaker
  than G, but cheaper when G reaches its state cap.

Every search has a state cap. A test that reaches its cap returns INCONCLUSIVE and keeps the type.

**Validation.**
* `r2_validate.py` → `r2_validate.log`: the object-level meet in the middle is compared with a plain
  one-pass DP on 244 (type, class) instances with N ≤ 10800. 0 differences.
* `r2_validate2.py` → `r2_validate2.log`: the explicit-row search is compared with the object-level
  search on 778 instances with N ≤ 14400 and rank ≤ 22. 0 differences.
* `r2_check_decomp.py` → `r2_check_decomp.log`: `decomposable` is compared with brute force on 1872
  cases. 0 differences.
* `r2_double_check.g` → `r2_double_check.log`: the identities G2, G3 and V (S_1, S_2, S_3/N, S_4/N,
  divisibility, Verlinde) are checked on the exact S-matrix of D(A5), N = 3600.
* `r2_tstar.py` reproduces the round-1 count 321 633 for T*.

## 5. Sweep 2 ≤ N < 28224, rank ≤ 21 (`r2_sweep2.py 2 28224 21` → `r2_sweep2_r21.log`, 125 s)

* 482 simple types have rank ≤ 21.
* Tests B and E leave 46: 1 at N = 10800 (T*), 14 at 14400, 13 at 18000, 11 at 21600 and 7 at 25200.
* Of these 46:
  - 43 are excluded by Test F;
  - 1 by Test J: [1, 6⁵, 10, 12, 15³, 20⁴, 30, 60³] at 14400;
  - 1 by Test G: [1, 6, 10², 12², 15³, 20⁶, 30⁴, 60²] at 14400, class 60;
  - 1 survives F, J, G and H: U25 = [1, 6⁵, 12, 15³, 20², 30², 60⁶] at N = 25200.

**U25 is excluded** (`r2_u25.py` → `r2_u25.log`, 10 s).
* X12 is the only simple of dimension 12. Test F gives it exactly one row:
  6:[−8,2,2,2,2], 12:[2], 15:[−4,0,8], 20:[−3,0], 30:[0,0], 60:[0⁶].
* By G2(b) this row is constant on Galois orbits. So the object Y6 of dimension 6 with value −8 is
  Galois-fixed, and so are the three objects of dimension 15 and the two of dimension 20. Each of
  them has an integer row by G2.
* For Y6, search all labelled integer rows with:
  - the G2 bounds;
  - S_1 = 0 and S_2 = N;
  - the symmetry pin c^{Y6}_{X12} = 6·(−8)/12 = −4;
  - orthogonality with the X12 row.
* No such row makes N_{Y6,Y6}^{Y6} = S_3/N an integer (diagnostic: 18 rows pass orthogonality, 0 pass
  integrality). The same search with the full conditions also finds no row for Y15a, Y15b, Y15c,
  Y20a or Y20b.
* Independently, 25200 = 2⁴·3²·5²·7 is not powerful, so src Corollary 10.10 also excludes U25. That
  corollary is not used in the proof.

**Theorem 7.** A non-trivial perfect integral modular category C of rank < 22 has
FPdim(C) ≥ 28224.
*Proof.* Theorems 1 and 2 cover N ≤ 3600. For 3600 < N < 28224, a non-simple C has rank ≥ 22 by
Lemma N. A simple C has one of the 482 types of §5, and each of them is excluded. ∎

**Corollary 8 (Q11.9).** A non-trivial semisimple factorizable perfect Hopf algebra H over C with
fewer than 22 irreducible representations has dim H ≥ 28224. The reason is that Rep(H) is perfect
integral modular, of FPdim dim H and rank |Irr(H)| (round-1 Corollary 4).

## 6. Beyond 28224 (simple case only)

`r2_sweep2.py 28224 60000 21`, log `r2_sweep2_28224_60000_r21_partial.log`. The watchdog stopped the
run after 1500 s, part-way through N = 57600.

* **28224 ≤ N < 57600 (complete).**
  - 2359 simple types have rank ≤ 21, and 95 pass Tests B and E.
  - Of these, 86 are excluded by F, 2 by J, 4 by G and 2 by H.
  - The last one, [1, 10⁵, 14², 15³, 21², 35, 70⁶, 105] at N = 44100, hit a cap in the run. With the
    current `r2_rows.py`, which prunes each value list by d_W² c² ≤ N − a², it is excluded by Test J
    on classes 35 and 105 (`r2_44100.log`).
  - Hence **every simple perfect integral modular category of rank ≤ 21 has FPdim ≥ 57600** (exact
    certificates).
* **N = 57600 = 240² (incomplete).** The run excluded 12 types by F. Four types pass F and J, and G
    and H are inconclusive (`r2_57600.log`):
  - [1, 6⁵, 12, 15³, 20², 30², 60³, 120³] (rank 20),
  - [1, 6², 15³, 20², 24², 30, 60³, 120³] (rank 17),
  - [1, 6², 10⁴, 15³, 20, 24², 30, 60³, 120³] (rank 20),
  - [1, 6², 12⁴, 15³, 20², 24, 30, 60³, 120³] (rank 20).

  The other types at 57600, and all of 57601 ≤ N < 60000, were not processed (**GAP**).
* **Non-simple categories above 28224 are not treated** (**GAP**). Lemma N needs N < 168². Above it,
  one would have to handle a Tannakian Rep(PSL(2,7)) and Rep(A5) with m ≥ 8. So the clean theorem
  stays at 28224.

## 7. Updated statements

* **Q11.8.** No non-trivial perfect integral modular category has FPdim < 3600 (Theorem 1), and
  3600 is attained by Z(Vec_{A5}) with rank 22. A non-trivial perfect integral modular category of
  rank < 22 must have FPdim ≥ 28224 (Theorem 7).
* **Q11.9.** No non-trivial semisimple factorizable perfect Hopf algebra has dimension < 3600, and
  D(A5) attains 3600 with 22 irreducibles. One with fewer than 22 irreducibles must have dimension
  ≥ 28224 (Corollary 8).
* **Status.** The FPdim disjunct is settled (No). The rank disjunct is open above 28224.
  Recommended ledger status: **Partial**.

## 8. Proof gaps and caveats

1. **GAP: rank part above 28224.** Lemma N needs N < 168². Two cases are not treated above:
   - perfect groups of order 168 (PSL(2,7)) or more as Tannakian subcategories;
   - Rep(A5) with m ≥ 8.

   For simple categories, all N < 57600 are covered. At N = 57600 four types survive, the rest of
   57600 was not finished, and 57601 ≤ N < 60000 was not run (§6).
2. Tests F, J, G and H are complete proofs given F0–F12. Their verdicts are exact computer
   certificates, not hand proofs; the replay commands are in §9. Inconclusive verdicts never
   exclude anything.
3. Standard facts cited from memory (†) in round 1 are still used: F0, F1, F5, F11, F12, and the
   Burciu–Natale description of simples of equivariantizations. This round adds no new external
   citation. Src Corollary 10.10 appears only as an independent cross-check for U25.
4. T1 and T2 at N = 3600 remain open (**GAP**). They are irrelevant to both questions.

## 9. Replay

```
cd .
P=python3
$P -I r2_tstar.py                        # r2_tstar.log: 321633 rows, S3 mod 27 in {9,18}, none integral
$P -I r2_sweep2.py 2 28224 21            # r2_sweep2_r21.log: 482 types, one survivor U25 (125 s)
$P -I r2_u25.py                          # r2_u25.log: no admissible row for Y6, Y15a-c, Y20a-b
$P -I r2_validate.py 22 2700 3600 7200 10800       # r2_validate.log (150 s)
$P -I r2_validate2.py 22 2700 3600 7200 10800 14400 # r2_validate2.log (~8 min)
$P -I r2_check_decomp.py                 # r2_check_decomp.log
gap -q r2_groups.g        # r2_groups.log
gap -q r2_double_check.g  # r2_double_check.log
./r2_watch.sh $P -I r2_sweep2.py 28224 60000 21   # partial log (stopped at 1500 s in N = 57600)
$P -I r2_joint.py 44100 "{10:5,14:2,15:3,21:2,35:1,70:6,105:1}"   # r2_44100.log: excluded by J
```
`r2_watch.sh CMD` runs CMD and kills it above 3.5 GB of memory or after 1500 s.

## 10. Handoff

* **Goal.** Settle the rank part of Q11.8/Q11.9: does a non-trivial perfect integral modular
  category, or a factorizable perfect semisimple Hopf algebra, of rank < 22 exist?
* **Assumptions.** Round-1 facts F0–F12 (some cited from memory, marked †), the Verlinde formula, and
  GAP for small groups. No literature or web lookups.
* **Result.**
  - T* is excluded (Theorem 5, by hand).
  - Rank < 22 ⇒ FPdim ≥ 14400 (Theorem 6).
  - Rank < 22 ⇒ FPdim ≥ 28224 (Theorem 7, with exact computer certificates).
  - The Hopf version is Corollary 8.
  - Status: Partial.
* **Failed attempts.**
  - The first object-by-object row DP with exact S_3 and S_4 used too much memory (7 GB) and was
    killed. It was replaced by a meet in the middle over dimension classes.
  - Test G and Test H reach their caps on large classes (6⁵, 60⁶); U25 needed the Galois-fixed
    argument instead.
  - T-matrix and Gauss-sum constraints were not needed and were not implemented.
* **Evidence.** answer_r2.md, r2_*.py, r2_*.g, r2_*.log, r2_watch.sh in this folder.
* **Replay command.** See §9.
* **Next test.**
  1. Lemma N for 28224 ≤ N < 336²: PSL(2,7) with m ≤ 3, and Rep(A5) with 8 ≤ m ≤ 35 (D_e no
     longer pointed).
  2. Apply the U25 Galois-fixed-row argument to the four survivors at 57600, then finish N = 57600
     with larger caps or under a longer time limit.
  3. Raise the state caps or add T-matrix tests for the remaining survivors.


## Notes after a second check

* Galois action: with the unnormalised S-matrix (s_{1X} = d_X > 0) the Galois action on rows carries
  no sign, and d_{σX} = d_X for an integral category (dimensions are rational integers); hence a
  Galois-fixed row is rational with algebraic-integer entries, i.e. integral.
* The partial log for FPdim 28224-60000 predates the last edit of r2_rows.py; the second check's
  independent rerun excluded all 95 simple types below 57600 with the current code.
