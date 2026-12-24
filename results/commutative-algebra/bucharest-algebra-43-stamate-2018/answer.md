# ALGEBRA-43 — Stamate, Question 3.7 (type of almost / nearly Gorenstein K[H])

Status of this note: **not peer reviewed**. The question is **not settled** here. What is
proved, what is only computed, and what is open is marked below; every unproved step is
labelled **GAP**.

Source: D. I. Stamate, *Betti numbers for numerical semigroup rings* (2018),
arXiv:1801.00153, local copy `source paper 1801.00153.txt`.

## 1. Definitions (as in the source, lines quoted from the local text layer)

* Numerical semigroup H: a submonoid of (N,+) with finite complement; `emb dim(H)` = e(H) is
  the number of minimal generators, m(H) the multiplicity (least positive element),
  F(H) the Frobenius number. K is a field and K[H] = K[t^h : h ∈ H].
* Apéry set (source §3): Ap(H, a) = {x ∈ H : x − a ∉ H}.
* Pseudo-Frobenius numbers (source §3):
  "P F (H) = {x ∈ Z \ H : x + h ∈ H for all h ∈ H, h > 0}".
* Type: "t(H) = |P F (H)|" (Fröberg–Gottlieb–Häggkvist), and source Theorem 3.1:
  t(H) = t(K[H]) for every field K. The source also recalls that for R = A/I with A
  regular, t(R) = dim_K Tor^A_d(K, R) (d = codim): the type is the last Betti number.
  For K[H] = K[x_1..x_e]/I_H (codim e − 1) this is β_{e−1}(K[H]) = t(H).
* Almost symmetric (source §3): "The semigroup H is almost symmetric if for every
  x ∈ Z \ H such that F(H) − x ∉ H we have {x, F(H) − x} ⊆ P F (H)".
  K[H] is almost Gorenstein exactly when H is almost symmetric (Barucci–Fröberg, source
  ref. [7]; cited, not reproved here).
* Nearly Gorenstein: the source only says (§9.4) that the class "has been recently
  introduced in [39] and it contains the almost symmetric ones". The definition of [39]
  (Herzog–Hibi–Stamate): a Cohen–Macaulay local/graded ring R with canonical module ω_R
  is nearly Gorenstein if the trace tr(ω_R) = Σ_{φ ∈ Hom(ω_R,R)} φ(ω_R) contains the
  maximal ideal m.
* Question 3.7 (verbatim): "Is there any bound for the type and the rest of the Betti
  numbers for K[H] in terms of emb dim(H) when K[H] is almost/nearly Gorenstein?"
  Quantifiers: for each class C ∈ {almost symmetric, nearly Gorenstein} — does there exist
  a function f with t(H) ≤ f(e(H)) (and β_i(K[H]) ≤ f_i(e(H))) for all H ∈ C?

### 1.1 Semigroup form of "nearly Gorenstein" (proved here from two standard facts)

Let K(H) = {x ∈ Z : F − x ∉ H} (standard canonical ideal, H ⊆ K(H) ⊆ N) and
H − K = {z ∈ Z : z + K ⊆ H}.

Standard facts used (cited, not reproved): (S1) ω_{K[H]} ≅ the fractional ideal spanned by
t^x, x ∈ K(H) (Herzog–Kunz); (S2) for a fractional ideal I of a one-dimensional domain R,
tr(I) = I·(R :_Q I); for monomial ideals R : I is spanned by t^z, z ∈ H − K. Hence
tr(ω) is spanned by t^x, x ∈ K + (H − K), and K[H] is nearly Gorenstein iff
M := H \ {0} ⊆ K + (H − K).

**Lemma 1 (generator criterion).** H is nearly Gorenstein iff for every minimal generator n
of H there is f ∈ PF(H) with n + f − f' ∈ H for all f' ∈ PF(H).

Proof. (a) K = ⋃_{f ∈ PF} (F − f + H): if x ∈ K then y = F − x is a gap; among the finitely
many gaps of the form y + h (h ∈ H) take one that is maximal for ≤_H; it lies in PF, so
F − x = f − h and x = F − f + h. Conversely if x = F − f + h and F − x = f − h ∈ H then
f = (f − h) + h ∈ H, impossible. (b) Hence z ∈ H − K iff z + F − f' ∈ H for all
f' ∈ PF. (c) K + (H − K) is an H-ideal contained in H, so M ⊆ K + (H − K) iff each minimal
generator n lies in it; n = (F − f + h) + z with z ∈ H − K iff n − F + f ∈ H − K for some f
(H − K is closed under adding H), i.e. by (b) iff n + f − f' ∈ H for all f'. ∎

**Lemma 2 (almost symmetric ⇒ nearly Gorenstein).** Proof: take f = F in Lemma 1. For
f' = F, n ∈ H. For f' ≠ F, F − f' ∉ H (else F = f' + (F − f') ∈ H), so x = F − f' is a gap
with F − x = f' a gap, and the source definition gives x ∈ PF; then n + x ∈ H. ∎

Both tests are implemented exactly in `ns.c`, `nslib.h`, `tree.c`, `nsg.py`
(AS by the definition in `ns.c`/`tree.c`/`nsg.py`; by Nari's pairing f_i + f_{t−i} = F in
`nslib.h` — cross-checked against the definition on 1,878,302 random semigroups with
0 mismatches, `./xcheck 2000000`; `ns.c` vs `nsg.py` agree on 2,826 random cases).

## 2. Answer

**Not answered.** Neither an infinite family of fixed embedding dimension with unbounded
type nor a bound t ≤ f(e) was obtained, for either class (**GAP**, the main one).

What is established:

**Theorem A (proved).** For every k ≥ 2 let m = 4k + 2 and
H_k = ⟨m, m+1, m+3, m+5, …, m+2k−1, m+2k⟩ (offsets D = {0, 2k} ∪ {1, 3, …, 2k−1}).
Then e(H_k) = k + 2, F(H_k) = 12k + 5, g(H_k) = 7k + 2,
PF(H_k) = {m + 2j, F − m − 2j : 1 ≤ j ≤ k − 1} ∪ {F}, so t(H_k) = 2k − 1 = 2e − 5,
and H_k is almost symmetric, hence nearly Gorenstein.

Consequently any bound for either class must satisfy f(e) ≥ 2e − 5 for all e ≥ 4; in
particular there is no constant c with t ≤ e + c for nearly Gorenstein (or almost
symmetric) semigroups, and the last Betti number β_{e−1}(K[H]) = t is ≥ 2e − 5.
(For e = 4, 5 the family attains t = 3, 5, the largest values found in every search below.)

**Computed, not proved (each listed member is an exact computation; the general
statement is a GAP).**

* e = 6, type 14: W(α,γ) = ⟨7B, 7B + d⟩ with B = (αγ−α+1, αγ−γ+1, α²−α+1) (a
  pseudo-symmetric 3-generated semigroup) and d = −5b₁ + (α−5)b₂ + (γ−6)b₃. All 393
  admissible pairs 9 ≤ α ≤ 30, 7 ≤ γ ≤ 30 give e = 6, t = 14, almost symmetric
  (`verify_family.log`). Example: W(11,7) = ⟨469, 497, 671, 699, 777, 979⟩, F = 9598,
  PF = {3557, 3697, 4193, 4395, 4501, 4597, 4799, 5001, 5097, 5203, 5405, 5901, 6041, 9598};
  its toric ideal has 42 minimal generators.
* e = 3L, type 4e − 10: H(L) = ⟨g·b + j·202 : b ∈ {67, 71, 111}, 0 ≤ j < L⟩ with
  g = 6L − 5 is almost symmetric with e = 3L and t = 12L − 10 for L = 1, …, 8
  (`verify_L.log`; e.g. L = 3: e = 9, t = 26; L = 8: e = 24, t = 86).
  If true for all L this gives f(e) ≥ 4e − 10 on e ≡ 0 (mod 3) (**GAP**: no proof).

**Evidence about boundedness (no proof).** In every class searched the type stops growing
at fixed e:

* exhaustive enumeration of all 8.1·10⁸ numerical semigroups of genus ≤ 38 (node counts
  equal the known sequence n_g, e.g. n_30 = 5,646,773, n_38 = 290,939,807): maximal type of
  nearly Gorenstein (= maximal type of almost symmetric, at every genus) is
  e=4: 3, e=5: 5, e=6: 7, e=7: 10, e=8: 11, e=9: 11, e=10: 12 (all semigroups: 7, 8, 13,
  14, 16, 16, 17);
* random generating sets (e = 6, m ≤ 70, 5·10⁶ sets; e = 7, m ≤ 60): NG maximum 7 resp. 9
  while the maximum over all semigroups was 29 — the NG/AS condition is what caps the type;
* shifted families s + D, |D| = 6, 7, 8, width ≤ 40, s ≤ 200 (≈3.4·10⁷ semigroups): NG max
  9, 9, 13;
* the 3-pair class ⟨A, A + d⟩, |A| = 3 (e = 6): NG max 14 over 6·10⁷ random members with
  m ≤ 600; inside it, ⟨gB, gB + d⟩ with B pseudo-symmetric gives t = 2g but **only for
  g ≤ 7** (no nearly Gorenstein member at all for 8 ≤ g ≤ 11 with d ≤ 25·b₃ for five
  choices of B, for g = 8, 9 with d ≤ 30000 for B = (131,133,157), and none from the
  d-formula of W for 8 ≤ g ≤ 15); with
  L layers ⟨gB + {0, d, …, (L−1)d}⟩ the cap is g ≤ 6L − 5 (L = 2: 7, L = 3: 13);
* adding one to four elements to Cavaliere–Niesi / Backelin semigroups (unbounded type,
  e = 4): NG types at e ≤ 8 stay ≤ 13 and do not grow with the parameter.

These caps suggest (conjecture, **GAP**) that the type IS bounded in terms of e for both
classes, with the bound growing at least linearly (≥ 2e − 5 proved, ≥ 4e − 10 observed).
No unbounded family was found.

**The rest of the Betti numbers.** For H_k (Singular, char 0, `betti_family1.log`):
k=2 (e=4): (1, 7, 9, 3); k=3 (e=5): (1, 13, 29, 22, 5); k=4 (e=6): (1, 20, 62, 76, 40, 7);
k=5 (e=7): (1, 28, 110, 184, 155, 63, 9). These grow with e, as they must; nothing about
fixed e follows. Whether β₁, …, β_{e−2} are bounded for fixed e in either class is open
(**GAP**). Note: the background in README (bounds for e = 4, 5 from the literature) was not
verified here; the data above are consistent with it (no NG semigroup with e = 4 and t > 3
or with e = 5 and t > 5 was ever found).

## 3. Proof of Theorem A

Fix k ≥ 2, m = 4k + 2, D = {0, 1, 3, …, 2k−1, 2k} (|D| = k + 2), H = ⟨m + D⟩.

1. *Sums of offsets.* Let T_N = set of sums of N elements of D. T_1 = D. In T_2: even+even
   gives 0, 2k, 4k; odd+odd gives every even number in [2, 4k−2]; 0+odd and 2k+odd give
   every odd number in [1, 2k−1] ∪ [2k+1, 4k−1]. So T_2 = [0, 4k]. If T_N = [0, 2kN] then
   T_{N+1} ⊇ T_N ∪ (T_N + 2k) = [0, 2k(N+1)], and T_{N+1} ⊆ [0, 2k(N+1)]. So
   T_N = [0, 2kN] for N ≥ 2.
2. *Description of H.* A nonzero element of H is a sum of N ≥ 1 generators, i.e. lies in
   Nm + T_N; conversely. So H = {0} ∪ (m + D) ∪ ⋃_{N≥2} [Nm, Nm + 2kN]. For N ≥ 3,
   (N+1)m ≤ Nm + 2kN + 1 (as 4k + 2 ≤ 6k + 1), so ⋃_{N≥3} = [3m, ∞). With 3m = 2m + 4k + 2:
   H = {0} ∪ (m + D) ∪ [2m, 2m + 4k] ∪ [2m + 4k + 2, ∞).
   Hence F = 2m + 4k + 1 = 12k + 5, and the gaps are
   G1 = [1, m−1], G2 = {m + 2j : 1 ≤ j ≤ k−1}, G3 = m + [2k+1, 4k+1], and F.
   Genus = (4k+1) + (k−1) + (2k+1) + 1 = 7k + 2. Every integer ≥ 2m other than F is in H.
3. *Embedding dimension.* The k + 2 generators are < 2m, so none is a sum of two nonzero
   elements of H: e = k + 2. (gcd = 1 since m, m+1 ∈ H.)
4. *PF.* x ∈ PF iff x is a gap and x + n ∈ H for every minimal generator n = m + o, o ∈ D.
   * x ∈ G1: if x ∉ D then x + m ∈ (m, 2m) \ (m + D) is a gap; if x ∈ D \ {0} then
     x + m + 2k ∈ [m + 2k + 1, m + 4k] ⊆ G3 is a gap. So G1 ∩ PF = ∅.
   * x = m + 2j ∈ G2: x + m + o = 2m + (2j + o) with 2 ≤ 2j + o ≤ 4k − 2, in H. So G2 ⊆ PF.
   * x = m + y ∈ G3 (2k+1 ≤ y ≤ 4k+1): x + m + o = 2m + y + o ≥ 2m lies in H iff
     y + o ≠ 4k + 1. So x ∈ PF iff z := 4k + 1 − y ∉ D. Here 0 ≤ z ≤ 2k, and z ∉ D iff z is
     even with 2 ≤ z ≤ 2k − 2. Thus G3 ∩ PF = {m + 4k + 1 − 2j : 1 ≤ j ≤ k−1}
     = {F − (m + 2j) : 1 ≤ j ≤ k−1}.
   * F ∈ PF.
   G2 and G3 are disjoint, so t = 2(k−1) + 1 = 2k − 1 = 2e − 5.
5. *Almost symmetric (source definition).* Let x be a gap with F − x a gap. If x ∈ G1 then
   F − x ∈ [F − m + 1, F − 1] = [2m, 2m + 4k] ⊆ H — excluded. If x ∈ G2, x ∈ PF. If
   x = m + y ∈ G3, then F − x = m + (4k + 1 − y) with 0 ≤ 4k + 1 − y ≤ 2k is a gap iff
   4k + 1 − y ∈ {2, 4, …, 2k−2}, which is exactly the case x ∈ PF found above; then also
   F − x ∈ G2 ⊆ PF. If x = F, F − x = 0 ∈ H — excluded. So H_k is almost symmetric, and by
   Lemma 2 nearly Gorenstein. ∎

Machine check of all claims for k = 2..60: `verify_family.py` → 59/59 (`verify_family.log`).

## 4. Search tables

Exhaustive, genus ≤ 38 (`tree38.log`, 11 min; `./tree 38 5 6 8`): maximal type by e over
all genera ≤ 38.

| e | all H | nearly Gorenstein | almost symmetric |
|---|---|---|---|
| 3 | 2 | 2 | 2 |
| 4 | 7 | 3 | 3 |
| 5 | 8 | 5 | 5 |
| 6 | 13 | 7 | 7 |
| 7 | 14 | 10 | 10 |
| 8 | 16 | 11 | 11 |
| 9 | 16 | 11 | 11 |
| 10 | 17 | 12 | 12 |
| 11 | 18 | 13 | 13 |
| 12 | 19 | 13 | 13 |

For e ≥ 4 the NG and AS columns agree genus by genus. Record witnesses (first found):
e=5, t=5: ⟨14,15,17,19,20⟩ (= H_3); e=6, t=7: ⟨18,19,21,23,25,26⟩ (= H_4);
e=7, t=10: ⟨21,23,26,27,30,32,61⟩ (genus 38); e=8, t=11: ⟨22,24,25,29,30,32,45,63⟩.
No NG semigroup with e = 6 and t ≥ 8 has genus ≤ 38.

Beyond genus 38 (heuristic searches; maxima of NG type found):

| e | search | NG max | witness |
|---|---|---|---|
| 5 | random m ≤ 70 (4·10⁶), shifted families, tree | 5 | ⟨24,28,39,43,64⟩ |
| 6 | random m ≤ 70 | 7 | ⟨20,21,33,34,36,38⟩ |
| 6 | shifted families (`offs6.log`) | 9 (not AS) | ⟨125,130,133,138,155,163⟩ |
| 6 | ⟨A, A+d⟩, m ≤ 600 (`grid600.log`) | 14 | W(11,7) |
| 7 | random m ≤ 60, shifted families | 9 | ⟨26,27,28,44,45,46,49⟩ |
| 8 | shifted families (`offs8.log`), CN(6) + 4 elements | 13 | ⟨30,31,35,36,42,43,45,47⟩ |
| 3L | H(L), L ≤ 8 | 12L − 10 | `verify_L.log` |

## 5. Failed attempts

* Numerical duplication S ⋈^b E (e ≤ 6; `dup_explore.py`, `dup2.py`): max NG
  type 5 at e = 6 (`dup3.py`, the 2-generated-S version, was stopped unfinished after
  48 CPU minutes; its output was lost). A hand derivation in this run (not written out in full, **GAP**; it
  assumes E ⊆ S and b large) gives t(D) = |PF(S) ∩ (E−E)| + |(E−M) \ E| and, for S
  symmetric, D almost symmetric only for E a translate of M or principal, so t ≤ 3 there.
* Adding 1–4 elements to Backelin / Cavaliere–Niesi semigroups: no growth.
* Quadratic families a_i(n) = n² + b_i n + c_i in the 3-pair class: type ≤ 5.
* ⟨gB, gB + d⟩ with d ∈ ⟨B⟩: equals ⋃_r (g·rM + rd), type constant in g (5 for B = (3,4,5)).
* ⟨gB, gB+d⟩ with g ≥ 8: no nearly Gorenstein member at all (the cap noted above).
* Simulated annealing / hill climbing in generator space: worse than random sampling.

## 6. Handoff

* **Goal:** decide Question 3.7 for almost symmetric and for nearly Gorenstein H.
* **Assumptions:** standard facts (S1), (S2) and Barucci–Fröberg "almost Gorenstein ⇔
  almost symmetric" are cited, not reproved. README background not verified.
* **Result:** open. Proved: Theorem A (t = 2e − 5, AS ⇒ NG, all e ≥ 4) and Lemmas 1–2.
  Computed: e = 6 members with t = 14 (393 of them), e = 3L members with t = 4e − 10
  (L ≤ 8). Evidence (caps in every structured class) points to a bound, unproved.
* **Failed attempts:** §5.
* **Evidence:** this folder: `tree38.log`, `tree32.log`, `tree30.log`, `hits_e*.log`,
  `offs6.log`, `offs7.log`, `offs8.log`, `grid300.log`, `grid400.log`, `grid600.log`,
  `d1.log`, `verify_family.log`, `verify_L.log`, `betti_family1.log`.
* **Replay:**
  ```
  cd state/jobs/bucharest-unsolved/solve/ALGEBRA-43
  cc -O2 -o ns ns.c && cc -O3 -o tree tree.c && cc -O3 -o xcheck xcheck.c
  PY=python3
  $PY -I verify_family.py      # Theorem A k=2..60 and the e=6, t=14 family
  $PY -I verify_L.py           # e=3L, t=4e-10, L=1..8
  ./xcheck 2000000; $PY -I xcheck_py.py   # implementation cross-checks
  ./tree 38 5 6 8 > tree38.log # exhaustive genus <= 38 (about 11 minutes)
  ./betti.sh 18 19 21 23 25 26 # Betti numbers via Singular
  cc -O3 -o fixB3 fixB3.c && ./fixB3 67 71 111 1 30 40 3   # the g <= 6L-5 cap, L=3
  ```
* **Next test:** (1) prove the W(α,γ) and H(L) formulas (describe the Apéry set of
  ⟨gB + {0, d, …}⟩ layer by layer); (2) explain the cap g ≤ 6L − 5 — a proof of it might
  generalise to a bound for the class ⟨A + {0, d, …}⟩; (3) push the exhaustive enumeration
  past genus 38 for e = 6 only (needs pruning that is provably safe); (4) look for e = 6
  nearly Gorenstein (non-AS) semigroups with t > 11.
