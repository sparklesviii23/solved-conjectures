# ALGEBRA-56 — Question 3 of Militaru, "On the structure and classification of Bernstein algebras" (arXiv:2203.13627v3)

Status of this note: complete proofs plus exact computer checks; not peer reviewed.md: all claims upheld; one sentence reworded).

## 1. Source definitions (copied from source paper 2203.13627.txt)

Field (Section 1): "During this paper k will be an infinite field of characteristic ≠ 2".

Definition 2.1: "A 4-algebra is a commutative algebra N = (N, ·) such that (x²)² = 0, for all x ∈ N. A Bernstein
operator on a 4-algebra (N, ·) is an idempotent Ω = Ω² ∈ End_k(N) satisfying the following compatibilities for any
x ∈ N: x² · Ω(x) = 0, Ω(x)² + Ω(x²) = x². (5) The set of all Bernstein operators on (N, ·) will be denoted by BO(N, ·)."

Remark 2.2(3): an idempotent Ω is a Bernstein operator iff x²·Ω(x) = 0 and Ω(x)·Ω(y) + Ω(x·y) = x·y for all x, y.

Definition 2.10: "Two Bernstein operators Ω and Ω′ ∈ BO(N, ·) on (N, ·) are called equivalent and we denote this by
Ω ≈ Ω′ if there exists a pair (v0, f) ∈ N × Aut_Alg(N, ·) such that for any x ∈ N:
Ω′(x) = (f ∘ Ω ∘ f⁻¹)(x) − 2 x · v0, Ω′(v0) = v0 − v0². (17)"

Structure theorem (Prop. 2.3, Thm 2.6, Thm 2.11): N ⋉_(·,Ω) k (multiplication (7)) is a Bernstein algebra iff (N,·) is a
4-algebra and Ω ∈ BO(N,·); every Bernstein algebra is of this form with N = Ker ω; and BO(N,·)/≈ is in bijection with
the isomorphism classes of Bernstein algebras whose bar-ideal is isomorphic to (N,·).

Question 3: "Let · be a given 4-algebra structure on kⁿ. Is the set BO(kⁿ, ·)/≈ non-empty and does it have at most
n + 1 elements?"

Quantifiers: for every infinite field k with char k ≠ 2, every n, every 4-algebra (kⁿ,·): (i) BO ≠ ∅ and
(ii) |BO/≈| ≤ n+1.

## 2. Answer

Both parts fail.

* (i) fails: Theorem 1 gives a 4-algebra on k⁷ with BO = ∅, for every field of characteristic ≠ 2.
* (ii) fails: Theorem 4 gives a 4-algebra on k⁵ with infinitely many ≈-classes, for every infinite field of
  characteristic ≠ 2 (k = ℂ included). Theorem 3 gives one on k⁴ with at least |k*/k*²| + 1 classes, which is
  infinite for k = ℚ.
* Positive part (Proposition 2): BO ≠ ∅ whenever N²·N² = 0. This covers every 4-algebra that is nilpotent of class 2,
  and it is consistent with the small exhaustive checks, which found no empty case (whether
  N²·N² = 0 holds for every 4-algebra with n ≤ 3 is not proved here).

The finite-field data (F_3², F_5², F_3³: 1 to n+1 classes) do not conflict with this. Theorem 1 needs n = 7.
Theorem 4 needs n = 5, and over F_q it gives at least (q−2)/4 classes (Remark 5).

## 3. Theorem 1 (empty BO)

Let N7 have basis a, b, s1, s2, s3, c, w and the commutative products (unlisted products of basis vectors are 0):

    a·a = s1, a·b = s2, b·b = s3, a·s1 = c, b·s3 = c, s1·s3 = −2w, s2·s2 = w.

**N7 is a 4-algebra.** Write x = l + p + γc + δw with l = αa + βb and p ∈ N2 := span(s1,s2,s3). Then l·p ∈ kc,
p·p ∈ kw, and c, w annihilate N7. So x² = l² + 2 l·p + p², and (x²)² = (l²)², because N2·kc = N2·kw = 0. Next,
l² = α²s1 + 2αβ s2 + β²s3, so (l²)² = 2α²β²(s1·s3) + 4α²β²(s2·s2) = −4α²β²w + 4α²β²w = 0.

**Claim.** BO(N7) = ∅ for every field k with char k ≠ 2.

*Proof.* Suppose Ω ∈ BO(N7).

(a) Ω(N²) ⊆ N², because Ω(xy) = xy − Ω(x)Ω(y). Here N² = span(s1,s2,s3,c,w). So Ω induces an endomorphism M of
N/N² = span(ā, b̄). Write M(αa+βb) ≡ μ1 a + μ2 b with μ1 = m11α + m12β and μ2 = m21α + m22β.

(b) Take x = l = αa + βb. Then Ω(l) = μ1 a + μ2 b + y with y ∈ N². Also l²·y ∈ N2·N² ⊆ kw. The only products of
N2 with span(a,b) are s1·a = c and s3·b = c. So the c-coefficient of x²·Ω(x) = 0 reads
α²μ1 + β²μ2 = m11α³ + m12α²β + m21αβ² + m22β³ = 0 for all α, β ∈ k. A nonzero binary cubic form has at most 3 zeros
in P¹(k), and |P¹(k)| ≥ 4. Hence M = 0, that is, Ω(a), Ω(b) ∈ N².

(c) Take x = y = b in Remark 2.2(3): Ω(b)² + Ω(s3) = s3. Since Ω(b) ∈ N², Ω(b)² ∈ N²·N² = kw. So Ω(s3) = s3 + t w
for some t ∈ k.

(d) Take x = a: s1·Ω(a) = 0. Take x = a + s3. Then x² = s1 + 2a·s3 + s3·s3 = s1 and Ω(x) = Ω(a) + s3 + t w. So
x²·Ω(x) = s1·Ω(a) + s1·s3 + t s1·w = −2w ≠ 0, which contradicts (5). ∎

Consequence (Prop. 2.3 and Thm 2.6): no Bernstein algebra over k has bar-ideal isomorphic to N7, so the coproduct of
Theorem 2.11 has an empty summand for N7.

Exact check: r2_empty.py. It imposes all conditions on a generic 7×7 matrix Ω. The linear conditions x²·Ω(x) = 0
leave 16 free entries. On those entries, the reduced Gröbner basis of the remaining equations (idempotence and the
bilinear form of (5)) is [1] over ℚ, over GF(3) with the condition imposed at every point of GF(3)⁷, and over
characteristics 3, 5, 7 and 11 with the condition imposed coefficientwise, as is valid over infinite fields.
Log: r2_empty.log.

## 4. Proposition 2 (positive part)

If N²·N² = 0, pick any complement C of N² and let Ω be the projection onto N² along C. Then Ω ∈ BO(N).

*Proof.* Ω(x²) = x², and Ω(x)² ∈ N²·N² = 0, so Ω(x)² + Ω(x²) = x². Also x²·Ω(x) ∈ N²·N² = 0. ∎

## 5. Invariants for 2-step 4-algebras

**Lemma.** Let N be a commutative algebra with N·N² = 0, so N is a 4-algebra. Put V = N/N² and W = N², and let
β : V × V → W be the induced product. For Ω ∈ BO(N), Ω(N²) ⊆ N² by §3(a). Let P_Ω be the idempotent induced on V and
let Q_Ω = Ω|_W. If Ω ≈ Ω′ via (v0, f), let g be the map induced by f on V and let h = f|_W. Then
β(gx, gy) = hβ(x, y), P_Ω′ = g P_Ω g⁻¹ and Q_Ω′ = h Q_Ω h⁻¹.

*Proof.* f(N²) = N² because f is an automorphism, and f(xy) = f(x)f(y) gives the β-relation. Also
L_{v0} : x ↦ x·v0 maps N into N² and kills N², because N·N² = 0. Apply (17). ∎

## 6. Theorem 3 (k⁴: at least |k*/k*²| + 1 classes; infinite for k = ℚ)

Let N4 have basis e1, e2, e3, w with e1·e2 = w and e3·e3 = w, so x·y = q(x,y)w with q = 2x1x2 + x3². For c ∈ k put

    Ω_c(e1) = e1, Ω_c(e2) = −(c/2) e1, Ω_c(e3) = 0, Ω_c(w) = w.

Ω_c is idempotent. Its image span(e1, w) satisfies q(e1,e1) = 0 and w·N4 = 0, so Ω_c(x)Ω_c(y) = 0 and Ω_c(xy) = xy.
Also x² ∈ kw annihilates N4. Hence Ω_c ∈ BO(N4).

Invariant: for Ω ∈ BO(N4) with Q_Ω = id and dim ker P_Ω = 2, let d(Ω) be the determinant of q restricted to
ker P_Ω, taken in k/k*². By the Lemma, ker P_Ω′ = g(ker P_Ω) and q(gx,gy) = h q(x,y) with h ∈ k*. So the Gram
determinant changes by h²·(det of a basis change)², and d is an invariant of ≈. For Ω_c, ker P = span(e2 + (c/2)e1, e3)
and the Gram matrix is diag(c, 1), so d(Ω_c) = c. Therefore Ω_c ≈ Ω_{c′} implies c′ ∈ c·k*², and c = 0 is a separate
class. With k = ℚ and c running over the primes, BO(N4)/≈ is infinite, while n + 1 = 5.

Exact check: r2_classes.py part (A). It confirms the 4-algebra identity, Ω_c ∈ BO for symbolic c, and d(Ω_c) = c. It
also applies random exact equivalences (17), built from similitudes of q and random shifts v0 = u − u² with u ∈ Im Ω,
and finds the BO property and d mod squares preserved.

## 7. Theorem 4 (k⁵: infinitely many classes for every infinite k, char ≠ 2)

Let N5 have basis e1, e2, e3, z1, z2 with

    e1·e2 = e2·e2 = z1, e1·e3 = e3·e3 = z2   (all other products 0).

So x·y = p1(x,y)z1 + p2(x,y)z2 with p1 = 2x1x2 + x2² and p2 = 2x1x3 + x3², and N5·N5² = 0, so N5 is a 4-algebra.
For a, b ∈ k let Ω_{a,b} act as P on span(e1,e2,e3) and as the identity on span(z1,z2), where

    P(e1) = e1, P(e2) = −a e1, P(e3) = −b e1.

Since p1(e1,e1) = p2(e1,e1) = 0, Ω(x)Ω(y) = 0 and Ω(xy) = xy, so Ω_{a,b} ∈ BO(N5).

Invariant: for φ = λz1* + μz2* ∈ W*, let D_N(φ) = det(φ∘β on V) = −λμ(λ+μ), whose zeros are r1 = (1:0), r2 = (0:1)
and r3 = (1:−1). For Ω with Q_Ω = id, let D_Ω(φ) = det(φ∘β on ker P_Ω). Basis choices change D_Ω only by a nonzero
square factor. By the Lemma, D_N(φ∘h) = det(g)²D_N(φ) and D_Ω′(φ) = κ·D_Ω(φ∘h) for some κ ≠ 0. So φ ↦ φ∘h permutes
the lines k r_i: r_i ↦ c_i r_{π(i)}. The only linear relation among r1, r2, r3 is r1 − r2 − r3 = 0, and this forces
c_i = ±c for one c. Hence the point [D_Ω(r1) : D_Ω(r2) : D_Ω(r3)], taken modulo permutations of the coordinates, is
an invariant of ≈.

For Ω_{a,b}: D_Ω = λμ(1+2a)(1+2b) − (bλ + aμ)², and the triple is −(b², a², (a+b+1)²). For b = 0 and
a ∉ {0, −1} it is [0 : a² : (a+1)²], with exactly one zero coordinate. Put s = a/(a+1) ∈ k∖{0,1}. Then
Ω_{a,0} ≈ Ω_{a′,0} forces s′² ∈ {s², s⁻²}, so s′ ∈ {±s, ±1/s}. Each ≈-class therefore contains at most 4 of the
Ω_{a,0}. When k is infinite, BO(N5)/≈ is infinite, while n + 1 = 6.

Exact check: r2_classes.py part (B). It confirms D_N = −λμ(λ+μ), the formula for D_Ω, and the BO property for
symbolic a, b. Random exact equivalences (17), built from automorphisms of N5 and shifts v0, preserve the triple class.
For a ∈ {1, 2, 3, 4, 1/2, 1/3, −2, 7} there are 7 distinct classes: a = 1 and a = −2 give s = 1/2 and s = 2, which is
the predicted coincidence. Log: r2_classes.log.

**Remark 5.** The invariant argument works over any field of characteristic ≠ 2. Over F_q it gives at least (q−2)/4
classes on N5, which is more than n + 1 = 6 once q ≥ 29. The earlier exhaustive runs covered only n ≤ 3.

## 8. Replay

    cd state/jobs/bucharest-unsolved/solve/ALGEBRA-56
    PY=python3
    $PY -I r2_empty.py   > r2_empty.log     # about 1 s
    $PY -I r2_classes.py > r2_classes.log   # about 1 s

## 9. Handoff

* Goal: answer Question 3 of arXiv:2203.13627 (k infinite, char ≠ 2).
* Assumptions: the definitions of §1. Theorem 1 holds for every field with char ≠ 2. Theorem 3 needs k*/k*² infinite.
  Theorem 4 needs k infinite with char ≠ 2.
* Result: negative on both parts. BO(N7) = ∅ (n = 7). |BO(N5)/≈| = ∞ (n = 5, every infinite k). |BO(N4)/≈| = ∞ for
  k = ℚ (n = 4). Positive: BO ≠ ∅ when N²N² = 0.
* Failed attempt: the first Gröbner run on all 49 entries of Ω at once did not finish in about 7 minutes and was
  stopped. Solving the linear conditions first gives a run of about 1 s. A 6-dimensional candidate without the c-products
  does have a Bernstein operator (projection onto span(a, b, w)), so the products a·s1 = b·s3 = c are needed.
* Evidence: r2_empty.py/.log, r2_classes.py/.log, this file.
* Next test: the smallest n with an empty BO (between 4 and 7; n ≤ 3 is nonempty over F_3). Whether |BO/≈| ≤ n+1 holds
  over ℂ for n = 4. Whether Proposition 2 extends to all 4-algebras satisfying a further identity that N7 violates.
