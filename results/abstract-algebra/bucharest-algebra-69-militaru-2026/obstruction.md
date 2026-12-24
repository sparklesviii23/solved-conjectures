# ALGEBRA-69: which finite groups are automorphism groups of racks? (obstruction side)

Source: G. Militaru, *Which groups are automorphism groups of racks?*, arXiv:2612.01235
(text: `papers/2612.01235.txt`), Question 1. Constructions are in `constructions.md`, which is a
separate file by someone else.

**Verdict: SOLVED (Question 1).** Theorem 1 answers Question 1 of the source for racks and for quandles by an exact criterion that is a finite computation in G. The items listed under "Not proved here" below are not part of Question 1. Results proved here:

* **Theorem 1:** an exact characterization of the finite groups that are automorphism groups of
  racks. It is stated purely in terms of the group: its admissible orbit types, its centre and its
  outer automorphisms. Theorem 2.2 of the source is the special case that uses only the centre.
* Consequences:
  * every rack whose automorphism group is a finite group is itself finite;
  * the kink map is central, and the point stabilisers are "self-centralising modulo Z(G)";
  * a Frattini-type obstruction: `Q_{2^m} x A` is never `Aut(rack)` for any finite abelian `A`. This
    includes `Q8 x C4`, where Theorem 2.2 does not apply;
  * the extraspecial groups `2^{1+2n}_-` (n ≥ 1) are never `Aut(rack)`;
  * all groups of order p^3 except Q8 are automorphism groups of quandles;
  * a coprime-product theorem;
  * a complete answer for nilpotent groups with small Sylow subgroups.
* The order-72 centreless obstruction is explained, and a second, different Out-mechanism is found
  at order 200. The order-200 mechanism survives direct products with coprime groups, which gives
  infinitely many centreless non-examples. Racks and quandles are not closed under direct factors:
  `C3^2:Q8` is not `Aut(rack)`, but `C3^2:Q8 x C5` is.
* **Complete computer classification for all groups of order ≤ 32.** Exactly 14 non-abelian groups
  fail; every other group is the automorphism group of an explicit finite quandle. The quandle's
  automorphism group was recounted by brute-force backtracking.

**Not proved here:** rack ⇒ quandle in general (Proposition 14 in §7 proves it under a condition on the kink element; it holds in every case computed), and a closed form
for arbitrary p-groups.

## Replay

```
cd .
PY=python3
MAXPTS=150 $PY -I -u obs_check_small.py 32   # all groups |G|<=32, ~10 min -> obs_small_32.log, obs_small_results.json
$PY -I obs_fail_analysis.py                  # Thm 2.2 / Cor 2.3 status of the 14 failures
$PY -I obs_cyclic_obstruction.py             # Corollary 7 on |G|<=32
$PY -I -u obs_order72.py                     # C3^2:Q8, x C5, x C7, F5^2:Q8, F7^2:Q8 -> obs_order72.log
$PY -I -u obs_product200.py                  # (F5^2:Q8) x C3 -> obs_product200.log
$PY -I -u obs_extra.py                       # p^3 racks, Q8xC8 etc., sigma on F5^2:Q8 -> obs_extra.log
$PY -I -u obs_validate.py 5                  # necessary conditions on all racks with <=5 points
$PY -I obs_innformula.py 5                   # Proposition 2 on all racks with <=5 points
$PY -I obs_describe32.py > obs_describe32.log  # presentations / invariants of 32_33, 32_40, 32_45, 32_46
$PY -I -u chk_rq.py 8 12 16 18 20 24 > chk_rq_le24.log            # Prop 15 evidence (also 27..44: chk_rq_big.log)
CAP_U=30 $PY -I -u chk_rq.py 48 50 52 54 56 60 63 81 > chk_rq_48_81.log
$PY -I -u chk_o64.py > chk_o64.log                                  # Syl2(SU(3,4)), Q8xQ8, Q8xD8, D8xD8
EXACT=1 AUTLIM=40000 $PY -I -u chk_o64prod.py > chk_o64prod.log     # 56 decomposable groups of order 64
```

Code: `obs_core.py` (groups as Cayley tables; subgroups; Aut(G); orbit types; criterion; rack
builder; brute-force rack automorphism counter) and `obs_groups.py` (explicit groups; it reads the
library `smallgroups_le32.json` built by `build_library.py`, read only). The library has
1,1,1,2,1,2,1,5,2,2,1,5,1,2,1,14,1,5,1,5,2,2,1,15,2,2,5,4,1,4,1,51 groups of orders 1..32. These
are the known numbers of isomorphism types (144 in total).

---

## 0. Conventions

* A rack is `(X,◁)` with right translations `r_y(x) = x◁y` bijective and `r_y ∈ Aut(X)`.
* A bijection `φ` is an automorphism iff `φ r_y φ^{-1} = r_{φ(y)}` for all `y` (source (1.2)).
* A quandle is a rack with `r_x(x) = x`.
* For a rack `X` put `G = Aut(X) ≤ Sym(X)`, `Z = Z(G)` and `ρ(x) = r_x ∈ G`. Then (1.2) says that
  `ρ` is equivariant: `ρ(gx) = gρ(x)g^{-1}`.

**Types.** Let G be a group.

* A *type* is a G-conjugacy class `τ = [H,c]` of pairs `(H,c)` with `H ≤ G` and `c ∈ C_G(H)`.
  Conjugation acts by `(gHg^{-1}, gcg^{-1})`.
* `Aut(G)` acts on types. Inner automorphisms act trivially.
* `τ` is *admissible* if `N_G(H) ∩ C_G(c) = H Z(G)`. The inclusion `⊇` always holds.
* `τ` is a *class type* if `H = C_G(c)`. Class types are admissible, and `[C_G(c),c] ↦ c^G` is a
  bijection onto the conjugacy classes.
* `τ` is a *quandle type* if `c ∈ H`.
* `Ω(G)` is the set of admissible types with `Z(G) ≤ H`. It contains all class types. Every type in
  `Ω(G)` is a quandle type, because admissibility gives `c ∈ N(H)∩C(c) = HZ = H`.

**The rack of a set of types.** For a set `S` of types (one representative `(H_τ,c_τ)` each) let

```
X_S = ⊔_{τ∈S} G/H_τ,    ρ(gH_τ) = g c_τ g^{-1}.
```

`ρ` is well defined because `c_τ` centralises `H_τ`.

**Lemma 0.** Let G act faithfully on a set X, and let `ρ: X → G` be equivariant. Then
`x◁y := ρ(y)·x` is a rack with `G ≤ Aut(X)` and `Inn(X) = ⟨ρ(X)⟩`.

*Proof.*
1. `r_y = ρ(y)` acts bijectively.
2. `r_{r_z(y)} = ρ(ρ(z)y) = ρ(z)ρ(y)ρ(z)^{-1} = r_z r_y r_z^{-1}`. This is (1.4) of the source.
3. For `g ∈ G`: `g r_y g^{-1} = ρ(gy) = r_{gy}`.
4. Faithfulness identifies the elements `ρ(y)` with the permutations `r_y`. ∎

`X_S` is faithful iff `⋂_{τ∈S} core_G(H_τ) = 1`. Its orbit through `x = 1·H_τ` has type τ. An
orbit `Gx` of any rack has type `[G_x, r_x]`, and this does not depend on the base point.

**Lemma 1.** Let X be a rack. Suppose `ψ ∈ Sym(X)` commutes with `Inn(X)` and `r_{ψ(y)} = r_y` for
all y. Then `ψ ∈ Aut(X)`.

*Proof.* `ψ r_y ψ^{-1} = r_y = r_{ψ(y)}`. ∎

**Lemma 2.** Let `X = X_S` (or any rack on which a group G acts faithfully with `ρ` equivariant).
Let `α ∈ Aut(G)`, and let `φ ∈ Sym(X)` satisfy `φ(gx) = α(g)φ(x)` and `ρ(φx) = α(ρ(x))`. Then
`φ g φ^{-1} = α(g)` on X, and `φ` is a rack automorphism.

*Proof.* `φ r_y φ^{-1} = α(ρ(y)) = ρ(φ y) = r_{φ y}`. ∎

**Lemma 3.** Let `O = Gx` and `O' = Gx'` be orbits of types `[H,c]` and `[H',c']`.

* (a) For `α ∈ Aut(G)`, an α-semilinear bijection `φ: O → O'` with `ρφ = αρ` exists iff
  `α[H,c] = [H',c']`. Taking `α = 1` gives the G-equivariant ρ-preserving bijections.
* (b) The G-equivariant ρ-preserving self-bijections of O are the maps `ψ_n: gx ↦ gnx` with
  `n ∈ N_G(H) ∩ C_G(c)`. They form a group isomorphic to `(N_G(H)∩C_G(c))/H`. A central `z` acts on
  O as `ψ_z`.

*Proof of (a).* Suppose `α(H) = g_0 H' g_0^{-1}` and `α(c) = g_0 c' g_0^{-1}`. Put
`φ(gx) := α(g) g_0 x'`.
1. `φ` is well defined: if `g^{-1}g' ∈ H`, then `α(g^{-1}g') ∈ g_0 H' g_0^{-1}`.
2. `φ` is bijective: the inverse is the analogous map for `α^{-1}`.
3. `ρ(φ(gx)) = α(g) g_0 c' g_0^{-1} α(g)^{-1} = α(g c g^{-1}) = α(ρ(gx))`.

Conversely, given such a φ with `φ(x) = g_0 x'`: we get `G_{φx} = α(H)`, and `ρ(φx) = α(c)` reads
`g_0 c' g_0^{-1} = α(c)`.

*Proof of (b).* An equivariant ψ is determined by `ψ(x) = nx`. Equivariance forces
`G_{nx} = nHn^{-1} = H`, and ρ-preservation forces `ncn^{-1} = c`. ∎

---

## 1. The characterization

**Theorem 1.** Let G be a finite group. The following are equivalent.

1. `G ≅ Aut(X)` for some rack X (finite or infinite).
2. There is a set U of admissible types `[H,c]` with `Z(G) ⊄ H`, and a set `A ⊆ Ω(G)`, such that:
   * **(Z)** the diagonal map `Z(G) → ∏_{[H,c]∈U} Z(G)/(Z(G)∩H)` is bijective;
   * **(O)** every `α ∈ Aut(G)` with `α(U) = U` and `α(A) = A` is inner.

Equivalently, (O) says that `Stab_{Out(G)}(U)` acts on the power set of `Ω(G)` with a regular orbit.

If (2) holds, then for `S = U ∪ A` or `S = U ∪ (Ω(G)∖A)` (whichever has the property below) the
rack `X_S` satisfies `Aut(X_S) = Inn(X_S) = G`. If moreover U consists of quandle types, `X_S` is a
quandle.

The quandle version says: G is `Aut` of a quandle iff (2) holds with U made of quandle types. This
version is proved by the same argument: in a quandle every orbit type is a quandle type.

### Proof of (1) ⇒ (2)

Let `G = Aut(X) ≤ Sym(X)`, with orbits `O_j` of types `τ_j = [H_j, c_j]`.

**Step 1 (distinct types).** Suppose `τ_i = τ_j` with `i ≠ j`.
1. Lemma 3(a) gives a G-equivariant ρ-preserving bijection `O_i → O_j`.
2. Let ψ be this bijection on `O_i`, its inverse on `O_j`, and the identity elsewhere.
3. ψ commutes with `G ⊇ Inn(X)` and preserves ρ, so `ψ ∈ G` by Lemma 1, hence `ψ ∈ Z(G)`.
4. But elements of G map each orbit to itself, while `ψ(O_i) = O_j`. This is a contradiction.

So the orbit types are pairwise distinct. There are finitely many types, so X has finitely many
finite orbits, and X is finite.

**Step 2 (admissibility and (Z)).** Let W be the group of G-equivariant ρ-preserving permutations.
1. By Lemma 3(b), `W = ∏_j W_j` with `W_j ≅ (N(H_j)∩C(c_j))/H_j`, acting independently on each
   orbit.
2. By Lemma 1, `W ⊆ G`. Since W commutes with G, `W ⊆ Z(G)`.
3. Conversely, `Z(G) ⊆ W`, because `r_{zx} = z r_x z^{-1} = r_x`. So `W = Z(G)`.
4. Hence every element of `W_j`, extended by the identity off `O_j`, is a central element z. Then
   `nx_j = zx_j`, so `n ∈ zH_j`, and `N(H_j)∩C(c_j) = H_j Z` (admissible).
5. Moreover `Z = W ≅ ∏_j H_jZ/H_j ≅ ∏_j Z/(Z∩H_j)` via restriction. This is the diagonal map, and
   it is bijective.
6. Orbits with `Z ≤ H_j` give trivial factors. So **(Z)** holds for `U := {τ_j : Z ⊄ H_j}`.
7. Put `A := {τ_j : Z ≤ H_j} ⊆ Ω(G)`.

**Step 3 ((O)).** Let `α ∈ Aut(G)` fix U and A. Then α permutes the orbit types.
1. Lemma 3(a), applied orbit by orbit, gives an α-semilinear `φ ∈ Sym(X)` with `ρφ = αρ`.
2. By Lemma 2, `φ ∈ Aut(X) = G`, and `α = (g ↦ φgφ^{-1})` is inner. ∎

### Proof of (2) ⇒ (1)

**Generation.** Every `g ∈ G` is the c-value of its class type, which lies in A or in `Ω∖A`. So `G`
is the union of the normal closures `N_1`, `N_2` of the c-values of `U ∪ A` and of
`U ∪ (Ω∖A)`. A group is not a union of two proper subgroups, so some `N_k = G`. Let `S` be that set
and `X = X_S`. Replacing A by `Ω∖A` does not change (O).

**Faithfulness.** Let `K = ⋂_S core(H_τ)`.
1. `K ⊆ H_τ ⊆ C(c_τ)`, and K is normal, so K centralises every conjugate of every `c_τ`. Hence
   `K ⊆ C_G(N_k) = Z(G)`.
2. `K ∩ Z ⊆ ⋂_U (Z∩H) = 1` by injectivity in (Z). So `K = 1`.

By Lemma 0, X is a rack with `Inn(X) = N_k = G`.

**Every automorphism lies in G.** Let `φ ∈ Aut(X)`.
1. `φ r_y φ^{-1} = r_{φy}`, so φ normalises `Inn(X) = G`. Let `α = φ(·)φ^{-1} ∈ Aut(G)`.
2. Then `φ(gx) = α(g)φ(x)` and `ρ(φx) = α(ρ(x))`. So φ maps the orbit of type τ onto an orbit of
   type `α(τ)`.
3. Each type of S occurs exactly once, so `α(S) = S`.
4. α preserves `Z(G)`, hence the property `Z ≤ H`. So `α(U) = U` and `α(S∩Ω) = S∩Ω`.
5. By (O), `α = κ_g` is inner.
6. Then `ψ = g^{-1}φ` commutes with G and preserves ρ. A G-equivariant ρ-preserving bijection
   maps each orbit onto an orbit of the same type (Lemma 3(a) with `α = 1`). The orbit types of
   `X_S` are pairwise distinct, so ψ maps every orbit onto itself. By Lemma 3(b), applied orbit by
   orbit, `ψ ∈ W = ∏_S (N(H)∩C(c))/H`. (The same remark justifies `W = ∏_j W_j` in Step 2.1 of
   (1) ⇒ (2), where Step 1 supplies the distinctness.)
7. By admissibility, `W = ∏_S HZ/H ≅ ∏_S Z/(Z∩H)`. This is the target of the diagonal map in (Z),
   where the factors from Ω are trivial.
8. By surjectivity in (Z), `ψ ∈ Z(G)`, so `φ = gψ ∈ G`.

**Quandle case.** If `c_τ ∈ H_τ` for every `τ ∈ U`, then all types of S are quandle types (Ω types
always are), and `r_x(x) = x` holds on `X_S`. ∎

### Remarks

* The necessity part holds verbatim for infinite racks. Steps 1–3 never use finiteness of X.
* The quantifiers are: G finite; ∃ U ∃ A ∀α. Deciding the criterion is a finite computation in G.
  `obs_core.decide` implements it:
  * all sets U obeying (Z) (each has at most `Ω(|Z|)` members, the number of prime factors of
    `|Z|` with multiplicity);
  * an exact backtracking search for A with trivial stabiliser;
  * the faithfulness check of `Stab(U)` on Ω.
* The sufficiency direction is close to the "augmented rack" criterion used in `constructions.md`.
  The complement trick above removes the generation and core hypotheses, which makes the condition
  necessary as well as sufficient.

**Proposition 2 (Aut of an arbitrary rack via Inn).** Let X be a rack, `I = Inn(X)`, and let `m_τ`
be the number of I-orbits of I-type τ.

```
1 → ∏_τ W_τ ≀ Sym(m_τ) → Aut(X) → {β ∈ Aut(I) : m∘β = m} → 1,
W_τ = (N_I(K_τ) ∩ C_I(c_τ))/K_τ.
```

*Proof.*
1. φ ∈ Aut(X) normalises `I = ⟨r_y⟩`. Let β be conjugation by φ. Then φ is β-semilinear, with
   `ρ(φx) = β(ρ(x))` because I acts faithfully.
2. The kernel consists of the I-equivariant ρ-preserving permutations. Lemma 3, with I in place of
   G, describes them: they act within orbits by `W_τ` and permute the orbits of equal type.
3. β is realised iff it preserves the multiplicities. In that case, build φ orbitwise as in
   Lemma 3(a) and apply Lemma 2 for I. ∎

The order formula `|Aut X| = ∏|W_τ|^{m_τ} m_τ! · #{β}` was checked against brute force on all 102
racks with ≤ 5 points (`obs_innformula.py`: 0 mismatches).

---

## 2. Structural consequences (answers to target (a))

**Corollary 3.** Let `G = Aut(X)` with G finite and X a rack.

* (a) **Finiteness.** X is finite. It has at most `#{admissible types}` orbits, and
  `|X| ≤ Σ_{τ admissible} |G:H_τ|`.
* (b) For every x, with `H = G_x`: `r_x ∈ Z(H)·Z(G)` and `C_G(H) = Z(H)·Z(G)`. So the stabilisers
  are self-centralising modulo the centre, and `r_x` lies in the centre of the stabiliser modulo
  `Z(G)`.
* (c) If G is non-abelian, then `G_x ⊄ Z(G)` for every x. In particular no orbit is regular.
* (d) **Kink map.** `κ(x) = x◁x` is an automorphism, it is central in G, and `r_x ∈ κ G_x`. X is a
  quandle iff κ = 1.
* (e) **Splitting of the centre.** `Z(G) = ∏_O L_O` (internal direct product over the orbits), with
  `L_O = ⋂_{O'≠O}(Z∩G_{O'})` acting faithfully on O and trivially off O. If `Z(G)` is
  indecomposable (for instance a cyclic p-group), exactly one orbit is moved by `Z(G)`, and on it the
  stabiliser meets `Z(G)` trivially.

*Proof.*
* (a) Step 1.
* (b)
  1. Admissibility gives `c = r_x ∈ N(H)∩C(c) = HZ`. Write `c = hz`.
  2. Since c and z centralise H, `h ∈ Z(H)`.
  3. `C_G(H) ⊆ N(H) ∩ C(h) = N(H) ∩ C(c) = HZ`.
  4. An element `h'z'` of `HZ` centralises H iff `h' ∈ Z(H)`.
* (c) Suppose `H ⊆ Z`. Then `N(H) = G`, so `C(c) = HZ = Z`. Hence `c ∈ Z`, so `C(c) = G = Z`, a
  contradiction.
* (d)
  1. Each `r_y` is an automorphism, so `r_y κ = κ r_y`.
  2. `r_{κ(x)} = r_{r_x(x)} = r_x r_x r_x^{-1} = r_x`.
  3. Hence `κ(x◁y) = r_yκ(x) = κ(x)◁κ(y)`.
  4. `x ↦ r_x^{-1}(x)` is a two-sided inverse of κ (use `r_{r_x^{-1}(x)} = r_x`).
  5. For `φ ∈ Aut X`: `φκ(x) = φx◁φx = κφ(x)`.
  6. `κ^{-1} r_x` fixes x.
* (e) A bijective diagonal map `Z → ∏ Z/K_i` means `Z = ⊕ L_i` with `L_i = ⋂_{j≠i} K_j` and
  `K_i = ⊕_{j≠i} L_j` (Chinese remainder argument). ∎

All of (b)–(e), the distinctness of types, admissibility, (Z) and (O) were checked by brute force on
all 74 racks with 5 points and on all smaller racks (`obs_validate.py`; 0 violations). The
isomorphism counts 1, 2, 6, 19, 74 (racks) and 1, 1, 3, 7, 22 (quandles) agree with Table 1 of the
source.

*Permutation racks.* For `x◁y = σ(x)` all types have `c = σ ∈ Z(G)`, and `Aut = C_{Sym X}(σ)`. In
Theorem 1 such racks are the case where every c is central.

**Corollary 4 (Theorem 2.2 of the source).** By (Z) and Step 2, every `1 ≠ z ∈ Z(G)` avoids `H` for
some admissible type. This is exactly the negation of the hypothesis of Theorem 2.2.

The criterion is strictly stronger: see `Q8 x C4` in Corollary 8. For `|Z| = 2` the two conditions
coincide.

**Corollary 5 (centreless groups).** If `Z(G) = 1`, then `U = ∅`. G is `Aut(rack)` iff some subset
of `Ω(G)` (= all admissible types) has stabiliser `Inn(G)` in `Aut(G)`. In particular this holds when
`Out(G) = 1`, or when `Out(G)` has prime order and acts faithfully on `Ω(G)`. For the prime-order
case, take one point of a nontrivial orbit.

The source's Proposition 3.8 (conjugation quandle on a union of classes) is the subcase
`A ⊆ {class types}`.

**Corollary 6 (non-faithful Out).**
* If some outer automorphism of G fixes every admissible type, then G is not `Aut(rack)`.
* If P has such an automorphism and `gcd(|P|,|B|) = 1`, then `P × B` has one too, so `P × B` is not
  `Aut(rack)` either.

*Proof.*
1. The automorphism fixes every U and every A, so (O) fails.
2. For coprime products, subgroups are `H_1×H_2`, centralisers, normalisers and centres split, and
   `Aut(P×B) = Aut P × Aut B`.
3. Hence the admissible types of `P×B` are the pairs of admissible types, and `σ×1` fixes them all.
4. `σ×1` is outer. ∎

---

## 3. Obstructions from the centre (target (b))

**Corollary 7 (cyclic-intersection obstruction).** Let G be non-abelian, `Z = Z(G)`, and
`𝔐 = {⟨g⟩∩Z : g ∉ Z}`. Suppose there is no family `K_1,…,K_r ≤ Z` in which each `K_i` contains a
member of 𝔐 and the diagonal map `Z → ∏ Z/K_i` is bijective. Then G is not `Aut(rack)`.

*Proof.* By Cor. 3(c), each admissible H contains a non-central g, so `Z∩H ⊇ ⟨g⟩∩Z`. Then apply
(Z). ∎

Two easy tests for the hypothesis:

* (α) Some `z ≠ 1` lies in all members of 𝔐. This is the source's Cor. 2.3.
* (β) **Frattini test.** For some prime p, the intersection of the images of the members of 𝔐 in
  `Z/Z^p` is nonzero.

*Proof of (β).*
1. Bijectivity gives `Z = ⊕ L_i` with `K_i = ⊕_{j≠i} L_j`.
2. Then `Z/Z^p = ⊕ L_i/L_i^p`, and the image of `K_i` is `⊕_{j≠i} \bar L_j`.
3. The common nonzero image lies in `⋂_i ⊕_{j≠i} \bar L_j = 0`. This is a contradiction. ∎

**Corollary 8.** For every `m ≥ 3` and every finite abelian group A, `Q_{2^m} × A` is not the
automorphism group of any rack. This extends the source's Cor. 2.4, where A had to be an
elementary abelian 2-group times an odd-order group.

*Proof.*
1. `Z = ⟨z⟩ × A`, and `Z^2 = 1 × A^2`.
2. Take a non-central `g = (q,a)` with `q` of order `2^s`, `s ≥ 2`. Its powers `g^k` are central
   iff `2^{s-1} | k`, so `⟨g⟩ ∩ Z = ⟨(z, a^{2^{s-1}})⟩` with `a^{2^{s-1}} ∈ A^2`.
3. Every member of 𝔐 therefore maps onto `⟨\bar{(z,1)}⟩ ≠ 0` in `Z/Z^2`.
4. Apply (β). ∎

Example: `Q8 × C4`, library group 32_30. For every `z ∈ Z∖1` there is an admissible type avoiding
z (`obs_fail_analysis.py`: "Thm2.2: False"), so Theorem 2.2 does not decide it. Corollary 8 does.
`Q8 × C8`, `Q16 × C4` and `Q8 × C4 × C2` were also confirmed by `obs_extra.py`.

**Proposition 9 (cyclic p-power centre).** Let `Z(G)` be a nontrivial cyclic p-group, and suppose
G is `Aut(rack)`. Then there are `H ≤ G` and `h ∈ Z(H)` with `H ∩ Z(G) = 1` and
`N_G(H) ∩ C_G(h) = H × Z(G)`. In particular `C_G(H) = Z(H) × Z(G)`.

*Proof.* `Z` is indecomposable, so by Cor. 3(e) one U-type has `Z∩H = 1`. Then apply Cor. 3(b) and
the reduction `c = hz`. ∎

**Corollary 10.** The extraspecial groups `2^{1+2n}_-` (n ≥ 1; n = 1 is Q8) are never automorphism
groups of racks. For n ≥ 2 they have non-central involutions, so the source's Cor. 2.3 does not
apply to them. Since `|Z| = 2`, Corollary 4 shows that Corollary 10 is equivalent to the hypothesis
of the source's **Theorem 2.2** for these groups. So Corollary 10 is an application of Theorem 2.2;
what is new here is the verification of its hypothesis, which goes through Proposition 9.

*Proof.*
1. Let `Z = ⟨z⟩ = G' = Φ(G)` and `V = G/Z`. V carries the quadratic form `q(\bar x) = x^2` with
   polar form `β(\bar x,\bar y) = [x,y]`, and the minus type means its Witt index is `n-1`.
2. If `H ∩ Z = 1`, then `h^2, [h,h'] ∈ H∩Z = 1`. So `H ≅ \bar H` is a totally singular subspace,
   of dimension `d ≤ n-1`.
3. `C_G(H)` is the preimage of `\bar H^⊥`, of order `2^{2n-d+1}`.
4. Proposition 9 needs `|C_G(H)| ≤ |H×Z| = 2^{d+1}`, that is `d ≥ n`. This is impossible. ∎

For the plus type `2^{1+2n}_+`, take a lift H of a maximal totally singular subspace. Then
`N(H) = C(H) = H×Z`, so (Z) holds. `2^{1+4}_+` (32_23) is `Aut` of a quandle (computation). The
condition (O) for `n ≥ 3` was not decided.

---

## 4. Groups of order p^3 and nilpotent groups (target (b))

**Theorem 11.** A group of order p^3 is the automorphism group of a finite rack iff it is not Q8.
In that case it is the automorphism group of a finite quandle. For non-abelian G and odd p, that
quandle has `p^2 + p` points.

*Proof.* Abelian groups: source Cor. 3.2. D4: source Cor. 3.3. Q8: source Cor. 2.6.

*Heisenberg group, p odd.*
1. Take `h, w` with `G = ⟨h,w⟩`, so `Z = ⟨[h,w]⟩`.
2. `N(⟨h⟩) = C(h) = ⟨h⟩ × Z`, because `ghg^{-1} = h z^{β} ∈ ⟨h⟩` forces `β = 0`. So the type
   `[⟨h⟩, h]` is admissible, and (Z) holds for `U = {[⟨h⟩,h]}`.
3. Let `A = {class of w}`, and let α fix U and A. After composing with an inner automorphism,
   `α(h) = h`, and `α(w)` is conjugate to w, so `α(w) = wz^s`.
4. Conjugation by `h^t` fixes h and sends `w ↦ wz^{±t}`. So `α` is inner.
5. The rack is `G/⟨h⟩ ⊔ w^G`, with `p^2 + p` points.

*`M_{p^3} = ⟨a,b | a^{p^2}, b^p, bab^{-1}=a^{1+p}⟩`, p odd.*
1. The class of b is `bZ`, `N(⟨b⟩) = C(b) = ⟨b⟩×Z`, and `[⟨b⟩,b]` is admissible with
   `⟨b⟩∩Z = 1`.
2. Let `A = {class of a}`, and let α fix U and A. After an inner automorphism, `α(a) = a` and
   `α(b) = bz^s`. This equals conjugation by `a^{-s}`.
3. The rack is `G/⟨b⟩ ⊔ a^G`, with `p^2 + p` points.

Brute-force recount (`obs_extra.py`): `|Aut| = 27` for both groups at p = 3 (12 points), and
`|Aut| = 125` for both at p = 5 (30 points). ∎

**Proposition 12 (coprime products).** Let `gcd(|G_1|,|G_2|) = 1`.

* (a) If `G_1` and `G_2` are `Aut` of finite racks (resp. quandles), so is `G_1 × G_2`.
* (b) If `G_1 × G_2` is `Aut(rack)`, then each `G_i` has a set `U_i` satisfying (Z).
* (c) The converse of (a) fails. `P = C3^2:Q8` is not `Aut(rack)` (§5), while `P × C_m` is, for
  every `m > 1` coprime to 6.

*Proof.* Use the splitting facts from Cor. 6.

(a)
1. Let `1_i = [G_i, 1]`, and take data `(U_i, A_i)` for each `G_i`. Then `1_i ∉ U_i`, and we may
   delete `1_i` from `A_i`: it is fixed by every automorphism.
2. Put `U = U_1×1_2 ∪ 1_1×U_2` and `A = (A_1∖1_1)×1_2 ∪ 1_1×(A_2∖1_2)`.
3. (Z) splits as the product of the two conditions.
4. Every type in U ∪ A has exactly one nontrivial coordinate. So `(α_1,α_2)` fixes U and A iff each
   `α_i` fixes `U_i` and `A_i`.

(b)
1. (Z) for `G = G_1 × G_2` is the product of the conditions for `Z(G_1)` and `Z(G_2)`.
2. The `G_1`-components with a nontrivial factor are pairwise distinct; a repeated nontrivial factor
   would break surjectivity.
3. They are admissible and form `U_1`.

(c), positive half. Let `C = ⟨t⟩` with `|C| = m`. Take `U = {[⟨i⟩×1, (i,1)]}`, so `Z∩H = 1`, and
`A = {class of (j,t)}`.
1. Let `α = (β,γ)` fix both. Then `γ(t) = t`, and β fixes the classes of `i` and `j`.
2. By the analysis in §5, β induces a matrix `M ∈ GL(2,3)` normalising `⟨i⟩` and `⟨j⟩`. So
   `M ∈ Q8`, and β is inner.

Verified by computer for m = 5 (108 points, `|Aut| = 360`) and m = 7 (144 points, `|Aut| = 504`)
(`obs_order72.log`). ∎

**Theorem 13 (nilpotent groups with small Sylow subgroups).** Let G be a finite nilpotent group whose
Sylow 2-subgroup S has order ≤ 32, and whose odd Sylow subgroups are abelian or of order p^3. Then
the following are equivalent:

1. G is `Aut` of a rack;
2. G is `Aut` of a finite quandle;
3. S is not one of the 12 2-groups in the table of §6.

*Proof.*
* (3) ⇒ (2): each Sylow subgroup is `Aut` of a quandle (§6 computation, Theorem 11, source
  Cor. 3.2). Then apply Prop. 12(a) repeatedly.
* (1) ⇒ (3): by Prop. 12(b), S satisfies (Z). The 12 listed groups have no set U satisfying (Z)
  (computation).

---

## 5. The Out-obstructions: orders 72 and 200 (target (c))

**`P = C3^2:Q8`** (Frobenius group, order 72, `Z = 1`, `Out ≅ S3`). Write `V = F_3^2`, with
`Q = Q8 ⊂ SL(2,3)` acting fixed-point-freely.

Facts used:
* (F1) `C_P(v) = V` for `v ≠ 0`.
* (F2) `C_P(q) = C_Q(q)` for `q ≠ 1`.
* (F3) `N_P(K) = Q` for `1 ≠ K ≤ Q`.
* (F4) The stabiliser in Q of a line is `⟨-1⟩`. An element of order 4 fixing a line would act on it
  by `±1`, but its square is `-1`.

Classification of the admissible types:
* H ⊇ V: types `[P,1]` and `[V,v]`.
* `H ∩ V = 0`, so `H` is conjugate into Q: types `[Q,1]`, `[Q,-1]`, `[⟨i⟩,i]`, `[⟨j⟩,j]`,
  `[⟨k⟩,k]`.
* `H ∩ V` a line: then `H ≤ V⋊⟨-1⟩`, `H ≅ S3`, `N(H) = H` and `c = 1`. This gives the type
  `[S3, 1]`. The cases `H = line` fail.

That is exactly 8 types, the same 8 that the computer finds.

How `Aut(P)` acts on them:
1. Up to inner automorphisms, `β ∈ Aut(P)` fixes Q (Schur–Zassenhaus) and acts on V by a matrix
   `M ∈ GL(2,3)` with `β(q) = MqM^{-1}`.
2. `GL(2,3) → Out(Q8) ≅ S3` is onto with kernel Q8. `S3` acts faithfully on `{⟨i⟩,⟨j⟩,⟨k⟩}`.
3. So `Aut(P)` acts on the 8 admissible types with five fixed points and one orbit of size 3, the
   types `[⟨i⟩,i]`, `[⟨j⟩,j]`, `[⟨k⟩,k]`, on which it acts as the full S3.

S3 on 3 points has no subset with trivial stabiliser. By Corollary 5, **P is not the automorphism
group of any rack.** This is the order-72 group, and `obs_order72.log` agrees.

The mechanism is: `Stab_{Out}(U)` acts faithfully on `Ω`, but with "distinguishing number" 3.

It is fragile under products, as the following shows.

**Proposition 12′.** Let `B ≠ 1` be a finite centreless group with `gcd(|B|, 6) = 1`, and suppose
B is `Aut` of a rack. Then `P × B` is `Aut` of a rack. If B is `Aut` of a quandle, so is `P × B`.

*Proof.*
1. Since `Z(B) = 1`, Theorem 1 gives `U_B = ∅` and a set `A_B ⊆ Ω(B)` whose stabiliser in
   `Aut(B)` is `Inn(B)`. The orders are coprime, so `Aut(P×B) = Aut P × Aut B`.
2. The types of `P×B` are the pairs of types. A pair is admissible iff both coordinates are.
   `Z(P×B) = 1`, so `U = ∅` and `Ω(P×B)` is the set of admissible pairs.
3. Let `ω₀ = [C_B(b), b]` be the class type of some `b ≠ 1`, so `ω₀ ≠ [B,1]`. Put
   `A = {([⟨i⟩,i],[B,1]), ([⟨j⟩,j], ω₀)} ∪ ({[P,1]} × A_B)`.
4. Let `(β,γ)` fix A. It maps the members of A with first coordinate `[P,1]` among themselves,
   because β fixes `[P,1]` and no other member of A has first coordinate `[P,1]`. Hence
   `γ(A_B) = A_B`, so γ is inner and fixes every type of B.
5. The two remaining members have different second coordinates `[B,1] ≠ ω₀`, and γ fixes both. So
   `(β,γ)` fixes each of them, and β fixes `[⟨i⟩,i]` and `[⟨j⟩,j]`.
6. By the analysis above, β induces a matrix `M ∈ GL(2,3)` normalising `⟨i⟩` and `⟨j⟩`. So
   `M ∈ Q8`, and β is inner.
7. Theorem 1 (with the complement trick for generation) gives a rack. All members of A are quandle
   types, which gives the quandle statement. ∎

The hypothesis that B is itself realised cannot simply be dropped. If B had an outer automorphism
fixing all of its admissible types, then `P × B` would fail by Corollary 6. Prop. 12(c) is the
analogous statement for `B = C_m`; there U is non-empty.

**`F5^2:Q8`** (Frobenius, order 200, `Z = 1`, `|Out| = 12`). A different mechanism applies.
1. Let `σ(v) = 2v` on V and `σ = 1` on Q. It is an outer automorphism: if `σ = κ_{vq}`, then
   `2I = q ∈ Q8`, which is false.
2. σ is class-preserving. Every `v ≠ 0` is an eigenvector of one of i, j, k with eigenvalue
   `±2 = ±√−1` in `F_5`. The six eigenlines are all six points of `P^1(F_5)`. So `2v ∈ Qv`.
3. σ fixes all 12 admissible types: `[P,1]`, the three `[V,v]`, `[Q,±1]`, the three `[⟨i⟩,i]`-types
   and the three `[U⋊⟨i⟩,1]`-types (U an eigenline). Computed in `obs_extra.py`, and confirmed by
   hand for each listed type.
4. σ moves some non-admissible types.

By Corollary 6, `F5^2:Q8` is not `Aut(rack)`. Neither is `(F5^2:Q8) × B` for any B with
`gcd(|B|,10) = 1`. Computed for `B = C3`, order 600 (`obs_product200.log`): 400 automorphisms act
trivially on the admissible types, against `|Inn| = 200`.

Taking B centreless, for example `B = (C7⋊C3)^k`, gives **infinitely many centreless finite groups
that are not automorphism groups of racks**. Question 2 of the source therefore has infinitely many
counterexamples.

By contrast, `F7^2:Q8` (order 392) satisfies the criterion of Theorem 1, so it is `Aut` of a
quandle. The criterion was computed, but the witness was not recounted by brute force.

---

## 6. All groups of order ≤ 32 (computation)

For each of the 144 groups, `obs_check_small.py` decides Theorem 1, for racks and for quandle types.

* All 55 abelian groups are realised (source Cor. 3.2).
* 75 of the 89 non-abelian groups are realised.
  * For each, the witness rack `X_S` was built: a quandle with at most 48 points.
  * `|Aut(X_S)| = |G|` was recounted by brute-force backtracking, for both the rack and the quandle
    witness.
* The rack and quandle verdicts coincide for all 144 groups, in agreement with the result the source
  attributes to Saki.
* The 14 non-abelian failures are listed below. All fail (Z): no admissible centre-splitting set U
  exists. An Out-obstruction never occurs at order ≤ 32.
* The labels `n_k` are indices in `smallgroups_le32.json`, not SmallGroups IDs.

| lib id | group | Z(G) | Thm 2.2 of source applies | Cor 2.3 applies | named in source |
|---|---|---|---|---|---|
| 8_4 | Q8 | C2 | yes | yes | yes |
| 16_8 | Q8×C2 | C2² | yes | yes | yes |
| 16_13 | Q16 | C2 | yes | yes | yes |
| 24_9 | Q8×C3 | C6 | yes | yes | yes |
| 24_11 | Dic6 = C3⋊Q8 | C2 | yes | no | yes (Cor 2.5) |
| 32_12 | Q8×C2² | C2³ | yes | yes | yes |
| 32_30 | Q8×C4 | C2×C4 | **no** | no | **no** (Cor 8 here) |
| 32_33 | C4⋊Q8, kernel of action ≅ C4 | C2² | yes | no | no (Thm 2.2 covers it) |
| 32_40 | ⟨a,b ∣ a⁸, b⁴=a⁴, bab⁻¹=a³⟩ | C4 | yes | no | no (Thm 2.2 covers it) |
| 32_41 | Q16×C2 | C2² | yes | yes | yes |
| 32_44 | 2^{1+4}_- = Q8∘D8 | C2 | yes | no | no (Thm 2.2 covers it; Cor 10 here) |
| 32_45 | the group with \|Z\|=2, exponent 8, 7 involutions; ≅ Q16⋊C2 | C2 | yes | no | no (Thm 2.2 covers it) |
| 32_46 | the group with \|Z\|=2, exponent 8, 3 involutions (non-split) | C2 | yes | no | no (Thm 2.2 covers it) |
| 32_50 | Q32 | C2 | yes | yes | yes |

"Thm 2.2 applies" means: some `z ∈ Z∖1` lies in every admissible H. Corollary 7 alone (an
elementwise test) already excludes 8_4, 16_8, 16_13, 24_9, 32_12, 32_30, 32_41 and 32_50
(`obs_cyclic_obstruction.py`). The other six need admissibility.

"Named in source" means that the source lists the group, or a family containing it, explicitly.
For every row except 32_30, the hypothesis of the source's Theorem 2.2 holds (column 4). So 13 of
the 14 failures are covered by Theorem 2.2. For 32_33, 32_40, 32_44, 32_45 and 32_46, what is new
here is only the check of its hypothesis. **Only 32_30 = Q8×C4 lies beyond Theorem 2.2.** It is
excluded by the full condition (Z), through Corollary 8.

Identification inside the library: `obs_extra.log` (part 4) prints element-order statistics,
`|Z|`, `|G'|` and the number of classes. 32_30, 32_40, 32_44, 32_45, 32_46 and 32_50 are unique
there. Among the non-abelian groups of order 32 with `|Z| = 2` and exponent 8 there are exactly
four: 11, 15, 7 and 3 involutions. So 32_45 and 32_46 are determined by their involution counts.
32_45 has a normal Q16 with a complement C2 acting faithfully. 32_33 is the split extension
`C4 ⋊ Q8` in which `Q8` acts on `C4` by inversion through `Q8/C4`.
Both statements, the metacyclic presentation of 32_40 and the involution counts come from
`obs_describe32.py` (output in `obs_describe32.log`).

---

## 7. Gaps and next tests

* **Rack ⇒ quandle.** It holds in all computed cases. Proposition 14 below proves it under a
  condition on the kink element ζ. The general case is open here; the precise missing step is stated
  after the proof.

**Proposition 14 (from rack data to quandle data).** Let `(U, A)` satisfy (Z) and (O).

For a type `τ = [H,c]` put `R(τ) = cH ∩ Z`. This set depends only on τ, and it is a coset of
`Z∩H` when τ is admissible. Moreover `α(R(τ)) = R(α τ)` for `α ∈ Aut(G)`. By (Z),
`⋂_{τ∈U} R(τ)` is a single element ζ. On `X_{U∪A}` the kink map is `κ = ζ`.

For `z ∈ Z` put `z·[H,c] = [H, zc]`; then `α(z·τ) = α(z)·α(τ)`. Let `U' = ζ^{-1}·U`. Then:

1. U' consists of admissible quandle types with the same subgroups H, so U' satisfies (Z).
2. `Stab_{Aut G}(U) = Stab_{Aut G}(U') ∩ C_{Aut G}(ζ)`.
3. G is `Aut` of a finite quandle if either
   * (a) every automorphism stabilising U' fixes ζ (for instance `ζ = 1`, `Z(G) = 1`, `|Z| = 2`,
     or ζ fixed by all of `Aut G`); or
   * (b) every type of the form `[G,z]` (z ∈ Z) that lies in A has z fixed by `Stab(U')`.

*Proof.*
* (1) `ζ ∈ cH` gives `ζ^{-1}c ∈ H`. Also `C(ζ^{-1}c) = C(c)` and `ζ^{-1}c ∈ C(H)`. So
  admissibility and the property `Z ⊄ H` are unchanged.
* (2), inclusion ⊆. If `α(U) = U`, then `α(ζ) ∈ ⋂_U R(ατ) = ⋂_U R(τ) = {ζ}`. So α fixes ζ, and
  then `α(U') = ζ^{-1}α(U) = U'`.
* (2), inclusion ⊇. If `α(U') = U'` and `α(ζ) = ζ`, then `α(U) = ζ·α(U') = U`.
* (a) By (2), `Stab(U') = Stab(U)`. So `(U', A)` satisfies (O), and Theorem 1 (quandle version)
  applies.
* (b) Put `A'' = A ∪ {[G,ζ]}`. This lies in Ω, because `N(G)∩C(ζ) = G`. The family
  `F = {[G,z] : z ∈ Z}` is Aut-invariant. Let α stabilise U' and A''.
  1. α permutes `A''∩F`, and it fixes `A∩F` pointwise by hypothesis.
  2. So α fixes `[G,ζ]`, that is, `α(ζ) = ζ`. (If `[G,ζ] ∈ A`, this is part of the hypothesis.)
  3. By (2), α stabilises U. It also stabilises `A = A''∖{[G,ζ]}`, or `A = A''` if
     `[G,ζ] ∈ A`. So α is inner by (O).
  4. Theorem 1 (quandle version) applies to `(U', A'')`. ∎

*Rack form.* `X_{ζ^{-1}S}` is the associated quandle `x◁'y = κ^{-1}(x◁y)` of `X = X_S`. For any
rack, `Aut(X) = C_{Aut(X')}(κ)`. Case (b) adjoins one fixed point p with `r_p = κ`, which forces
every automorphism to commute with κ.

**Proposition 15 (the quandle question reduced to the centre).** Fix a quandle (Z)-family U' and
put `Γ' = Stab_{Aut G}(U')/Inn G`.

Notation:
* For `t ∈ Z`, the rack data `t·U'` have kink t and stabiliser `Γ'_t` (Proposition 14(2), with t
  in place of ζ).
* Let `F = {[G,z] : z ∈ Z}` and `Ω° = Ω ∖ F`. Both sets are Aut-invariant (F consists of the types
  with `H = G`). `α[G,z] = [G,α(z)]`, so the action on F is the action on Z.
* For `A₀ ⊆ Ω°` put `Λ(A₀) = Stab_{Γ'}(A₀)`. It acts on Z.

Claims:
1. G is `Aut` of a quandle with U-part U' iff some `A₀ ⊆ Ω°` has the property that `Λ(A₀)` has a
   regular orbit on the power set of Z.
2. G is `Aut` of a rack with U-part `t·U'` iff some `A₀ ⊆ Ω°` has the property that `Λ(A₀)_t` has
   a regular orbit on the power set of Z.
3. For `A₀` as in (2), `Λ(A₀)` acts faithfully on Z. It preserves the decomposition
   `Z = ⊕_{τ∈U'} L_τ` of Cor. 3(e) and permutes its summands.
4. If `Λ(A₀)` in (2) is abelian, then (1) holds with the same `A₀`. In particular, if G is `Aut`
   of a rack and either **Z(G) is cyclic** or `Γ'` is abelian, then G is `Aut` of a finite quandle.

*Proof.*
* (1), (2). Write `A ⊆ Ω` as `A₀ ⊔ A_F` with `A₀ = A∩Ω°` and `A_F = {[G,z] : z ∈ Y}`. Since Ω°
  and F are invariant, `Stab_{Γ'_t}(A) = Stab_{Λ(A₀)_t}(Y)`. Now apply Theorem 1 (with the
  quandle version for `t = 1`).
* (3), faithfulness. If `λ ∈ Λ(A₀)` acts trivially on Z, then `λ ∈ Λ(A₀)_t` and λ fixes Y. So
  `λ = 1`.
* (3), decomposition. Λ permutes the types of U' and maps `Z∩H_τ` onto `Z∩H_{πτ}`. Hence it maps
  `L_τ = ⋂_{σ≠τ}(Z∩H_σ)` onto `L_{πτ}`.
* (4), the transversal argument. Let an abelian group Λ act faithfully on a finite set, and let T
  contain exactly one point of each orbit.
  1. If `λ(T) = T`, then λ fixes every point of T.
  2. In an abelian transitive constituent, a point stabiliser is the kernel of the constituent. So
     λ acts trivially on every orbit, and `λ = 1`.
  3. Apply this to the faithful action on Z, and take `Y = T`.
* (4), the two special cases. If Z is cyclic, then `Aut(Z)` is abelian, and Λ embeds into it by
  (3). If Γ' is abelian, so is Λ. ∎

*What is missing in general.* A finite group that is `Aut` of a rack but of no quandle would need
all of the following:
* Z(G) non-cyclic;
* for its rack data `ζ·U'` and every admissible choice of `A₀`, a non-abelian group
  `Λ = Λ(A₀) ≤ Aut(Z)` preserving `⊕ L_τ`, such that `Λ_ζ` has a regular orbit on `P(Z)` but Λ has
  none.

The smallest pattern is `Λ ≅ GL(2,2)` acting on `Z ≅ C2²`. By (3), Λ must then act transitively on
`Z∖1`, which is only possible when U' is a single type `[H,h]` with `H ∩ Z = 1`. Neither a proof
that this cannot happen nor such a group is known here.

Saki's theorem, as reported in the source, says that no such group exists. Proposition 15 shows that
a proof inside the present framework has to exclude exactly this configuration.

*Evidence* (`chk_rq.py`, logs `chk_rq_le24.log`, `chk_rq_big.log`, `chk_o64.log`). For every
non-abelian group with `Z ≠ 1` in the libraries computed, and for up to 300 quandle (Z)-families U'
per group, the following was checked:
* every `t ∈ Z`;
* `Γ'` and `Γ'_t`, via all automorphisms of G;
* exact backtracking for a regular orbit on `P(Ω)`.

No pair `(U', t)` was found for which the rack data `t·U'` work but U' does not. So the
per-family form of rack ⇒ quandle held in every case computed, including the many groups where
some automorphism moves the kink.

Coverage:
* all 185 non-abelian groups with `Z ≠ 1` of orders ≤ 63 and 81 in the two library files, except
  81_2 (skipped: automorphism search too large);
* the cap is 300 families per group for orders ≤ 44 and 30 for orders 48–81;
* 102 of these groups have a kink-moving automorphism;
* 163 are both rack- and quandle-realisable, and the rest are neither;
* the order-64 groups of §8 (`chk_o64.py`).

* **p-groups in general.** Theorem 1 reduces the question to (Z) plus (O). Open questions:
  * Can (O) fail for a p-group (for instance through class-preserving outer automorphisms fixing all
    admissible types)?
  * Does `2^{1+2n}_+` satisfy (O) for n ≥ 3?
  
  Next test: the order-64 groups left open in §8 (`|Aut|` too large for the present search), and the
  200 non-abelian indecomposable groups of order 64 (267 groups minus 56 + 10 decomposable minus
  C64), once a library is available.
* **Is 200 the second-smallest centreless non-example?** Not checked: there is no library of the
  centreless groups of order 33–199 here.

---

## 8. Order 64 (partial)

**Not decided in full.** There is no library of the 267 groups of order 64 here.
* The cyclic-extension builder in `groups.py` would need the automorphisms of every group of order
  32, including `C2^5` (about 10^7 automorphisms). That is out of reach for this code.
* Two classes were decided instead (`chk_o64prod.py` → `chk_o64prod.log`, `chk_o64.py` →
  `chk_o64.log`).

**(a) All 56 non-abelian decomposable groups of order 64.** These are the direct products of at
least two indecomposable 2-groups from the library. By Krull–Schmidt, distinct factor multisets
give non-isomorphic groups. 47 indecomposable 2-groups of order ≤ 32 occur as factors.

* **13 are not `Aut` of any rack** (no (Z)-family):
  * `C2³×Q8`, `C2²×Q16`, `C2×C4×Q8`, `C4×Q16`, `C8×Q8`, `C2×Q32` (Corollary 8);
  * `C2×G` for G = 32_33, 32_40, 32_44, 32_45, 32_46;
  * `D8×Q8`, `Q8×Q8`.

  For ten of them the hypothesis of the source's Theorem 2.2 holds. The other three are
  `C2×C4×Q8`, `C4×Q16` and `C8×Q8`, all covered by Corollary 8. So no new mechanism appears.
  `D8×Q8` and `Q8×Q8` are not of the form `Q_{2^m}×A`; Theorem 2.2 decides them.
* **38 are `Aut` of a finite quandle.** In each case the exact Theorem-1 search over `Aut(G)`
  (at most 40 000 automorphisms) gave data `(U, A)`. The witness quandle (at most 93 points) was
  rebuilt, and `|Aut| = 64` was counted by brute force. `D8×D8` is among them (74 points).
* **5 satisfy (Z), but (O) was not decided**, because `|Aut(G)| > 40 000`:
  * `C2³×D8`;
  * `C2²×G` for the two library groups 16_3, 16_6 (`|Z| = 4`, 7 involutions, exponent 4:
    `C2²⋊C4` and `C4∘D8`);
  * `C2²×(C4⋊C4)`;
  * `C2×G` for 32_18 (`|Z| = 4`, 19 involutions, exponent 4).

**(b) One indecomposable group.** The Sylow 2-subgroup of `SU(3,4)` has order 64. It has
`Z ≅ C2²`, no non-central involutions (`(a,b)² = (0,a⁵) ≠ 1` for `a ≠ 0`), and `|Out| = 960`
(computed).
* It has **no (Z)-family**: no admissible type has `Z ∩ H ≠ Z`. So it is not `Aut` of any rack.
  Theorem 2.2 of the source also applies.
* It was chosen as the natural candidate for the configuration left open in Proposition 15. Its
  centre structure already excludes it.

