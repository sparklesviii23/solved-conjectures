# ALGEBRA-69, constructive side: which finite groups are automorphism groups of finite racks / quandles?

Source: G. Militaru, *Which groups are automorphism groups of racks?*, arXiv:2612.01235 (text in
`papers/2612.01235.txt`), Question 1. Conventions follow the source: `x <| y = r_y(x)`, a rack has all
`r_y` bijective and `(x<|y)<|z = (x<|z)<|(y<|z)`; a quandle also has `x<|x = x`; `Aut(X)` acts on the left.
Group names: subscripts are orders (`D8`, `Q8`, `SD16`, `M16`), except `Dic_n` (order 4n, as in the source).
"Realized" means: isomorphic to `Aut(X)` for a finite quandle `X`. No literature search was done.

Replay (each line one command, one CPU process; about 6, 15 and 3 minutes):

```
cd . && PY=python3 && rm -f search_results.jsonl && $PY -I build_library.py && $PY -I validate.py && $PY -I search.py 32 150 200 && $PY -I verify.py && $PY -I make_table.py
cd . && PY=python3 && rm -f extend_results.jsonl && $PY -I extend.py 33 34 35 36 38 39 40 42 44 46 50 52 54 55 56 57 58 62 63 60 48 81
cd . && PY=python3 && $PY -I family_checks.py && $PY -I check81.py
```

## 0. Results

* **Every group of order ≤ 63 is decided** (order 64 was not attempted). For each such group G either
  G is the automorphism group of an explicit finite **quandle**, or G is not the automorphism group of
  any rack. Order ≤ 32 (144 groups): 130 realized, 14 excluded. Orders 33–63 (175 groups): 164 realized,
  11 excluded. The excluded groups are exactly
  * order ≤ 32: `Q8`; `Q16`, `C2xQ8`; `C3xQ8`, `Dic6`; and nine groups of order 32: `Q32`, `C2xQ16`,
    `C2^2xQ8`, `C4xQ8`, `C4:Q8`, `C8.C4 = <a,b | a^8, b^4=a^4, bab^-1=a^3>`, `2^{1+4}_- = Q8oD8`, and the
    two groups 32#46, 32#47 of the table (centre C2, class 3; invariants in Section 6);
  * orders 33–63: `C5xQ8`, `Dic10` (40); `C2xC3xQ8`, `C2xDic6`, `C3xQ16`, `Dic12`, `S3xQ8`, `C3:Q16`,
    48#39 (`(C4xS3):C2`, centre C2) (48); `C7xQ8`, `Dic14` (56).

  All exclusions except `C4xQ8` come from Theorem 2.2 of the source (checked by computer). **`C4xQ8` is
  not covered by Theorem 2.2**; it is excluded by the new necessary condition Proposition 5 (Corollary 6
  below, which excludes `A x Q_{2^m}` for every finite abelian A). All realizations are quandles, and
  every nonabelian one carries a group-theoretic certificate (Theorem C: Stab = Inn computed in `Aut(G)`)
  in addition to an exact count of `|Aut(X)|`. Two groups needed an argument instead of the search:
  `A5` (source, Proposition 3.9) and `Dih(C3^3)` of order 54 (Theorem 12 below).
* **An odd-order group that is not the automorphism group of any rack:** the group of order 81 of
  maximal class `<a,b | a^3 = z, b^3 = z^-1, [b,a] = s, [s,a] = z, [s,b] = 1, z central, s^3 = z^3 = 1>`
  (81#14; exponent 9, exactly 8 elements of order 3) satisfies the hypothesis of Theorem 2.2 (checked by
  two independent computations, `check81.py`). The other 9 nonabelian groups of order 81 are realized.
  So "odd order" is not sufficient; among nonabelian groups of odd order < 81 all are realized.
* General constructions proved here: **Theorem C** (exact criterion for augmented racks whose inner
  group is G; generalizes Proposition 3.8 of the source to arbitrary centre and arbitrary orbit types),
  **Theorem 9** (a two-orbit quandle), **Theorem 11** (coprime direct products), **Theorem 12**
  (generalized dihedral groups `Dih(A)`, A abelian of odd order). Consequences: every split metacyclic
  `C_m : C_k` with faithful action [m+k points], `SD_{2^n}`, `M_{2^n}`, `M_{p^n}`, `p^{1+2}_+`,
  `Dic_n` (n odd) [n+4], every Frobenius group with abelian kernel cyclic as a module over a cyclic
  complement (e.g. `AGL(1,q)`, `F_q : C_m` irreducible), every complete group, coprime products of
  these with each other and with abelian groups. This reproves Theorem A(2) (positive part), Theorem B(2)
  and Proposition 3.8 of the source.
* A rack whose automorphism group is finite is itself finite (Proposition 5(a)); so for a given finite
  G the question is a finite search over subsets of the (finitely many) admissible orbit types.
* Remark (obstruction side, short proof in Section 2): the extraspecial groups `2^{1+2k}_-` are never
  automorphism groups of racks, while `2^{1+4}_+` is (10-point quandle).

## 1. Augmented racks

Let G be a finite group. An *augmented G-set* is a G-set X with a map `d: X -> G` such that
`d(g.x) = g d(x) g^-1` for all g, x.

**Lemma 1.** For an augmented G-set, `x <| y := d(y).x` is a rack; every g in G acts on X by a rack
automorphism; it is a quandle iff `d(x).x = x` for all x. Conversely, if X is any rack and `G = Aut(X)`,
then `d(x) := r_x` makes X an augmented G-set and `x <| y = d(y).x`.

*Proof.* `r_y` is the action of `d(y)`, a bijection. `(x<|y)<|z = d(z)d(y)x` and
`(x<|z)<|(y<|z) = d(d(z)y) d(z) x = d(z)d(y)d(z)^-1 d(z) x`. For g in G,
`g(x<|y) = g d(y) x = d(gy) (gx) = gx <| gy`. The converse is (1.2) of the source. ∎

**Lemma 2 (orbit types).** Transitive augmented G-sets, up to isomorphism, correspond to G-classes of
*types* `(K,c)` with `K <= G`, `c in C_G(K)`, under `(K,c) ~ (gKg^-1, gcg^-1)`: the type `(K,c)` gives
`G/K` with `d(gK) = gcg^-1` (well defined exactly because c centralizes K). The automorphism group of
this augmented G-set is `(N_G(K) ∩ C_G(c))/K`, acting by `gK -> gnK`. Its rack is a quandle iff `c in K`.

*Proof.* Standard for G-sets; an equivariant bijection `G/K -> G/K'` is `gK -> ghK'` with
`h^-1 K h = K'`, and it respects d iff `gcg^-1 = ghc'h^-1g^-1`, i.e. `c' = h^-1ch`. ∎

For a list `S = [(K_1,c_1),...,(K_m,c_m)]` write `X_S` for the disjoint union of these orbits.

**Lemma 3.** Every G-equivariant bijection `f: X -> X` with `d∘f = d` is a rack automorphism commuting
with G.

*Proof.* `f(x<|y) = f(d(y)x) = d(y) f(x) = d(f(y)) f(x) = f(x) <| f(y)`. ∎

## 2. Necessary conditions (used to prune the search and to close the table)

Call a type `(K,c)` **admissible** if `N_G(K) ∩ C_G(c) ⊆ K Z(G)`.

**Proposition 5.** Let X be a rack with `Aut(X) = G` finite. Choose `x_O` in each G-orbit O, put
`K_O = G_{x_O}`, `c_O = r_{x_O}`. Then:

(a) the types `(K_O, c_O)` are pairwise inequivalent; hence X has at most as many orbits as there are
    type classes, and **X is finite**;
(b) every `(K_O,c_O)` is admissible (this is Lemma 2.1 of the source);
(c) with `Z_O := {ζ in Z(G) : ζ fixes X \ O pointwise}`, restriction to O is an isomorphism
    `Z_O -> Z(G)/(Z(G) ∩ K_O)` and `Z(G) = ∏_O Z_O` (internal direct product). Equivalently, the map
    `Z(G) -> ∏_O Z(G)/(Z(G) ∩ K_O)` is **bijective**;
(d) `∩_O core_G(K_O) = 1`.

*Proof.* (a) If orbits O ≠ O' have equivalent types, the equivariant d-preserving bijection between them
(Lemma 2), extended by its inverse on O' and the identity elsewhere, is an automorphism commuting with G
(Lemma 3), hence lies in `Z(G)`; but central elements map every orbit to itself. Since G is finite each
orbit is finite and there are finitely many type classes. (b) For `n in N_G(K_O) ∩ C_G(c_O)` the map
`g x_O -> g n x_O` on O, identity elsewhere, is equivariant and d-preserving, so it lies in `Z(G)` by
Lemma 3; hence `n in K_O Z(G)`. (c) For `z in Z(G)` (which lies in `N_G(K_O) ∩ C_G(c_O)`), the map equal
to z on O and to the identity elsewhere is an element of `Z_O` (Lemma 3), so restriction
`Z_O -> Z(G)|_O` is onto; it is injective because G acts faithfully. A central element acts trivially on
O iff it fixes `x_O`, so `Z(G)|_O ≅ Z(G)/(Z(G) ∩ K_O)`. The `Z_O` commute and intersect the product of
the others trivially (faithfulness), and every `ζ in Z(G)` equals the product of the elements of the
`Z_O` agreeing with ζ on O. (d) faithfulness. ∎

Condition (c) is not in the source. Theorem 2.2 of the source follows from (b) and (d): if some
central `z ≠ 1` lies in every admissible K, it fixes every orbit pointwise. Proposition 5 is strictly
stronger, already at order 32:

**Corollary 6 (square obstruction).** Let G be finite nonabelian, p a prime, and `z in Z(G) \ Z(G)^p`
such that every `g in G \ Z(G)` has a power lying in `z Z(G)^p`. Then G is not the automorphism group of
any rack.

*Proof.* Let X be a rack with `Aut(X) = G`. For each orbit O, `K_O` is not central: if `K_O ⊆ Z(G)` then
`N_G(K_O) = G` and (b) gives `C_G(c_O) ⊆ Z(G)`, so `c_O in Z(G)` and `G = C_G(c_O)` is abelian. Pick
`g in K_O \ Z(G)` and t with `g^t = z w^p`, `w in Z(G)`. Then `z w^p in K_O ∩ Z(G)` acts trivially on
O, i.e. z agrees with `w^-p` on O. By (c) choose `η_O in Z_O` agreeing with `w^-1` on O; then `η_O^p`
agrees with z on O and is trivial off O. Hence `z = (∏_O η_O)^p in Z(G)^p`, a contradiction. ∎

**Example.** `G = A x Q_{2^m}` for **every** finite abelian A and m ≥ 3 (z = the involution of the
quaternion factor, p = 2): `Z(G)^2 = A^2 x 1` does not contain z, and a noncentral `(a,q)` has
`(a,q)^{2^{s-1}} = (a^{2^{s-1}}, z) in z Z(G)^2` where `|q| = 2^s ≥ 4`. This extends Corollary 2.4 of the
source (A an elementary abelian 2-group times an odd abelian group). The smallest new case is
`C4 x Q8` (order 32), to which Theorem 2.2 does not apply: with w a generator of C4, the subgroups
`K = <(w,i)>` and `K = <(1,i)>` give admissible types (with any `c in C_G(K)`), and every nontrivial
central element lies outside one of them (checked by hand and by `search.py`).

Proposition 5 and Corollary 6 are necessary conditions; they belong to the obstruction side and are
recorded here only because they decide the last open group of order ≤ 32. (`obstruction.md`, written
separately, reaches the same three conclusions: finiteness, `Q_{2^m} x A`, and `2^{1+2n}_-`.)

**Remark (extraspecial 2-groups).** Let `G = 2^{1+2k}_ε`, `Z = <z> = G'`, `V = G/Z` with the quadratic
form q (`x^2 = z^{q(x)}`) and its polar form β (`[x,y] = z^{β(x,y)}`). If `(K,c)` is admissible with
`z ∉ K`, then `K ∩ Z = 1`, so K maps isomorphically onto a subspace W, which is totally singular
(squares and commutators of K lie in `K ∩ Z`). Since `gkg^-1 = k z^{β(g,k)}`, `N_G(K) = C_G(K)` is the
preimage of `W^⊥`, and `c in C_G(K)` means `c̄ in W^⊥`. Admissibility says `W^⊥ ∩ c̄^⊥ ⊆ W`; the left
side has dimension ≥ `2k - dim W - 1`, so `dim W ≥ k`. For ε = − the Witt index is k−1, so every
admissible K contains z and **`2^{1+2k}_-` is never the automorphism group of a rack** (Theorem 2.2 of
the source). For ε = + the admissible types avoiding z are exactly `(K,c)` with W maximal totally
singular and `c in KZ`. `2^{1+4}_+` (32#24) is realized by a 10-point quandle (an 8-point orbit of this
kind plus a 2-point conjugacy class; exact count) and by a 14-point quandle with a Theorem C certificate.
Whether `2^{1+2k}_+` is realized for k ≥ 3 was not checked.

## 3. The criterion for augmented racks with inner group G

**Theorem C.** Let `S = [(K_i,c_i)]` be pairwise inequivalent types of G and `X = X_S`. Assume

1. every `(K_i,c_i)` is admissible, i.e. `N_G(K_i) ∩ C_G(c_i) = K_i Z(G)`;
2. `Z(G) -> ∏_i Z(G)/(Z(G) ∩ K_i)` is bijective;
3. the conjugacy classes of the `c_i` generate G;
4. `∩_i core_G(K_i) = 1`.

Then `|Aut(X)| = |Z(G)| · |Stab(S)|`, where `Stab(S)` is the group of automorphisms of G that permute
the type classes of S. Since `Inn(G) ⊆ Stab(S)`, **`Aut(X) = G` (= Inn(X)) iff every automorphism of G
permuting the type classes of S is inner.** Conditions 1, 2, 4 and the inequivalence are necessary for
`Aut(X) = G` by Proposition 5; only 3 is a restriction of the method.

*Proof.* By 4, G acts faithfully; by 3, `Inn(X) = <d(X)> = G` as permutation groups. Every
`f in Aut(X)` normalizes `Inn(X) = G` (source, after (1.2)), so `θ_f(g) := f g f^-1` is an automorphism
of G with `f(gx) = θ_f(g) f(x)`, and `r_{f(y)} = f r_y f^-1` gives `d(f(y)) = θ_f(d(y))`. Thus
`f -> θ_f` is a homomorphism `Aut(X) -> Aut(G)`.
*Image.* If θ is in the image, f maps an orbit of type `(K_i,c_i)` onto an orbit whose type is
equivalent to `(θK_i, θc_i)`, so θ permutes the classes of S. Conversely, if θ maps the class of
`(K_i,c_i)` to that of `(K_j,c_j)`, say `θ(K_i) = hK_jh^-1`, `θ(c_i) = hc_jh^-1`, then
`gK_i -> θ(g)hK_j` is a well-defined bijection between the orbits satisfying `f(gx) = θ(g)f(x)` and
`d(f x) = θ(d x)`; such an f is a rack automorphism (`f(x<|y) = θ(d y) f(x) = d(f y) f(x)`).
So the image is `Stab(S)`.
*Kernel.* It is the group of equivariant d-preserving bijections. Since the types are inequivalent, such
a bijection maps every orbit to itself, so by Lemma 2 the kernel is
`∏_i (N_G(K_i) ∩ C_G(c_i))/K_i = ∏_i K_iZ(G)/K_i ≅ ∏_i Z(G)/(Z(G) ∩ K_i)`, of order `|Z(G)|` by 2.
It contains the faithful image of `Z(G)`, hence equals it. So `|Aut(X)| = |Z(G)||Stab(S)|`, while
`|G| = |Z(G)||Inn(G)|` and `G ⊆ Aut(X)`. ∎

**Corollary 7 (source, Proposition 3.8, and complete groups).** If `Z(G) = 1` and C is a union of
conjugacy classes generating G, take S = the class types `(C_G(c), c)`, c running over class
representatives in C; then 1, 2 hold trivially, 4 holds because
`∩ core C_G(c) = C_G(<C>) = Z(G) = 1`, and `Aut(C,<|) ≅ {θ in Aut(G) : θ(C) = C}`. In particular every
**complete group** (`Z(G) = 1 = Out(G)`) is `Aut` of the conjugation quandle `G \ {1}`.

Types other than class types give more freedom than Proposition 3.8. Example (found by `thmc.py`,
order 18): `G = (C3 x C3) : C2` (generalized dihedral). Here `Out(G) ≅ PGL(2,3) ≅ S4` acts on the four
lines L of `F_3^2` as S4, so no union of classes is fixed only by inner automorphisms. Admissible types:
`(C3^2, v)` (v a nonzero vector, orbit `{v,-v}`), `(L : <s>, 1)` (L a line, s an involution; this
subgroup is self-normalizing; orbit of size 3), and `(<s>, s)` (the 9 involutions). Taking `(C3^2, v_1)`,
`(C3^2, v_2)`, `(L_1:<s>,1)`, `(L_3:<s>,1)` and `(<s>,s)`, with `v_i in L_i` for four distinct lines,
gives four lines with four different "colours", so only inner automorphisms survive: a 19-point quandle
with automorphism group `(C3 x C3):C2` (verified by `verify.py`).

## 4. A two-orbit quandle

**Theorem 9.** Let G be finite, `G = <a, b>`, and assume

1. `<b> ∩ Z(G) = 1` and `C_G(b) = <b> Z(G)`;
2. `core_G(<b>) ∩ core_G(C_G(a)) = 1`;
3. `|G : C_G(a)| ≤ o(b)`;
4. `|C_G(a)| ≠ o(b)`.

Let X be the disjoint union of `G/<b>` and the conjugacy class `a^G`, with `d(g<b>) = gbg^-1` and
`d(x) = x` on `a^G`, i.e.

```
g<b> <| h<b> = (hbh^-1 g)<b>,      g<b> <| x = (x g)<b>,
x <| g<b>   = (gbg^-1) x (gbg^-1)^-1,      x <| y = y x y^-1     (x, y in a^G).
```

Then X is a quandle with `|G|/o(b) + |G : C_G(a)|` elements and `Aut(X) = Inn(X) ≅ G`.

*Proof.* Apply Theorem C to `S = [(<b>, b), (C_G(a), a)]`; both types are quandle types. The orbit sizes
`|G|/o(b)` and `|G:C_G(a)|` are different by hypothesis 4, so the types are inequivalent and every element of `Stab(S)`
fixes both classes. Condition 1 of Theorem C: `N(<b>) ∩ C(b) = C(b) = <b>Z(G)` and
`N(C(a)) ∩ C(a) = C(a) ⊇ Z(G)`. Condition 2: `Z ∩ <b> = 1` and `Z ⊆ C(a)`, so the map is
`Z -> Z x 1`. Condition 3: `G = <a,b>`. Condition 4: hypothesis 2. If θ is in `Stab(S)` then
`θ(b) in b^G` and `θ(a) in a^G`; θ is determined by `(θ a, θ b)`, so
`|Stab(S)| ≤ |a^G||b^G| = |G:C(a)| · |G|/(o(b)|Z|) ≤ |G|/|Z| = |Inn(G)|`, using 1 for
`|C(b)| = o(b)|Z|` and 3. As `Inn(G) ⊆ Stab(S)`, equality holds. ∎

**Corollary 10.** The following are automorphism groups of finite quandles (point counts in brackets).

(a) Every split metacyclic group `G = <a,b | a^m = b^k = 1, bab^-1 = a^r>` with r of multiplicative
    order exactly k modulo m, k ≥ 2 **[m + k]**. *Check:* `b^j` is central iff `r^j ≡ 1`, so
    `<b> ∩ Z = 1`; `a^ib^j` is central iff `k | j` and `(r-1)i ≡ 0`, so `Z = C_{<a>}(b)` and
    `C(b) = Z<b>`; `a b^j a^-1 = a^{1-r^j} b^j`, so `core(<b>) = 1`; `C(a) = <a>`, so
    `|G:C(a)| = k = o(b)`; and `k | φ(m) < m`. This contains `D_{2m}` [m+2] (source, Proposition 3.4),
    `SD_{2^n}` and `M_{2^n}` (n ≥ 4) [2^{n-1}+2], `M_{p^n} = C_{p^{n-1}} : C_p` (p odd, n ≥ 3)
    [p^{n-1}+p], and the Frobenius groups `C_p : C_k`, `k | p-1` [p+k].
(b) `Dic_n` for n odd **[n+4]** (source, Proposition 3.5): take `b := a^2` (order n) and `a := b`
    (the source's generators): `C(a^2) = <a> = <a^2> x <z>`, `C(b) = <b>` of order 4 and index n,
    `core(<a^2>) = <a^2>` meets `core(<b>) = <z>` trivially, `4 ≠ n`, and `G = <a^2, b>` because
    `b^2 = a^n` and n is odd.
(c) The Heisenberg group `p^{1+2}_+` of exponent p, p odd **[p^2+p]**: for generators a, b of order p,
    `C(b) = <b, z>`, `<b>` is not normal, `|G:C(a)| = p`, `|C(a)| = p^2`.
(d) Every Frobenius group `N : <h>` with N abelian and N generated, as a `<h>`-module, by one element a
    **[|N| + o(h)]**: `Z = 1`, `C(h) = <h>`, `core(<h>) = 1`, `C(a) = N` (fixed-point-freeness), so
    `|G:C(a)| = o(h)`. In particular `F_q : C_m` for every `C_m ≤ F_q^*` not contained in a proper
    subfield (the orbit of 1 spans `F_p[ω] = F_q`), e.g. `AGL(1,q)` [2q-1] and `A4 = F_4 : C_3` [7].

**Theorem 11 (coprime products).** Call G *C-realizable* if some S satisfies the hypotheses of Theorem C
with `Stab(S) = Inn(G)`. If G1, G2 are C-realizable and `gcd(|G1|,|G2|) = 1`, then `G1 x G2` is
C-realizable (by a quandle if both are).

*Proof.* Use `S = {(K x G2, (c,1)) : (K,c) in S1} ∪ {(G1 x L, (1,d)) : (L,d) in S2}` (as a set: the only
possible coincidence is the fixed point `(G1 x G2, (1,1))`). Then `N(K x G2) ∩ C((c,1)) =
(N(K) ∩ C(c)) x G2 = (K x G2)(Z1 x Z2)`; `Z1 x Z2 -> ∏ Z1/(Z1∩K) x ∏ Z2/(Z2∩L)` is the product of two
bijections; the classes generate `G1 x 1` and `1 x G2`; the cores intersect in
`(∩ core K) x (∩ core L) = 1`. Because the orders are coprime, `G1` (the elements of order dividing
`|G1|`) and `G2` are characteristic, so `Aut(G1 x G2) = Aut(G1) x Aut(G2)`; an automorphism `(θ1,θ2)`
permuting S permutes the types of the first kind among themselves, so `θ1 in Stab(S1) = Inn(G1)` and
likewise for θ2. ∎

**Theorem 12 (generalized dihedral groups).** Let A be a nontrivial abelian group of odd order and
`G = Dih(A) = A : <s>`, `s a s^-1 = a^-1`. Then G is the automorphism group of a finite quandle.

*Proof.* For A cyclic this is the dihedral case (Corollary 10(a)). Let n ≥ 2 and write A additively,
`A = <e_1> ⊕ ... ⊕ <e_n>` with `o(e_i) = d_i`, `3 ≤ d_1 | d_2 | ... | d_n` (invariant factors). Put
`V_j = <e_1,...,e_j>` and `σ = e_1 + ... + e_n`. Take S consisting of
`(<s>, s)`; `(A, e_i)` for i = 1..n; `(V_j<s>, 1)` for j = 1..n-1; `(<σ><s>, 1)`.
All are quandle types. *Admissibility:* `a in A` normalizes `B<s>` (B ≤ A) iff `2a in B` iff `a in B`
(odd order), so `N_G(B<s>) = B<s>`; `C_G(v) = A` for `v in A \ 0`; `C_G(s) = <s>`. `Z(G) = 1`, so
conditions 2 and 4 of Theorem C hold (`core <s> = 1`), and the classes of s and the `e_i` generate G.
Type classes: `(A, v) ~ (A, -v)` only, and `(B<s>,1) ~ (B'<s>,1)` iff `B = B'`.
*Stabilizer.* A is characteristic (its elements are those of odd order) and every involution is
conjugate to s (`as = bsb^-1` with `2b = a`), so modulo `Inn(G)` an automorphism θ satisfies `θ(s) = s`,
`θ|_A = α in Aut(A)`, and θ is inner iff `α = ±1`. Orbit sizes: `|A|` for `(<s>,s)`, 2 for `(A,e_i)`,
`|A|/|B|` (odd) for `(B<s>,1)`; so θ fixes `(<s>,s)`, permutes the classes `{±e_i}`, and permutes the
subgroups `V_1,...,V_{n-1}, <σ>`. The `V_j` (j ≥ 2) are non-cyclic of pairwise different orders, so α
fixes each of them and permutes `{V_1, <σ>}`. `<σ>` contains no `±e_i` (that would force
`gcd(d_i,d_j) = 1`), while `α(e_1) in {±e_i}` lies in `α(V_1)`; hence `α(V_1) = V_1`, `α<σ> = <σ>`.
By induction on i, `α(e_i) in (V_i \ V_{i-1}) ∩ {±e_1,...,±e_n} = {±e_i}`, so `α = diag(ε_i)`.
Finally `α(σ) = kσ` gives `ε_i ≡ k (mod d_i)` for all i; if `ε_i ≠ ε_j` then `d_i | k-1`,
`d_j | k+1`, so `gcd(d_i,d_j) | 2`, impossible as `d_1 ≥ 3` divides both. So `α = ±1`. ∎

The quandle has `|A| + 2n + Σ_{j<n} |A|/(d_1···d_j) + |A|/d_n` elements; for `A = C3^2` this is the
19-point quandle above. Checked by computer for `C3^2, C5^2, C3xC9, C3^3, C7^2, C3^2xC9, C5xC15`
(`family_checks.py`).

Abelian groups are C-realizable: the quandle of Corollary 3.2 of the source is `X_S` with
`S = {(∏_{i≠j}<c_i>, 1)}_j ∪ {(G, g_i)}_i`, its d-values `g_i` generate G, and the source proves
`Aut = G`. Hence: **a nilpotent group whose Sylow subgroups are C-realizable is C-realizable**, and so
is `P x A` for P C-realizable and A abelian of coprime order.

## 5. Computation (evidence; every realization below is also re-proved by Theorem C)

Scripts (all in this folder; pure Python, `python -I`):

* `groups.py`, `build_library.py`: all groups of order ≤ 32 as Cayley tables (`smallgroups_le32.json`).
  Every group of order ≤ 32 is solvable, so it is a cyclic extension `<g, N>` of a normal subgroup N of
  prime index; all triples `(N, α in Aut N, m = g^p)` are built and isomorphic copies removed by an exact
  isomorphism test. Counts obtained: 1,1,1,2,1,2,1,5,2,2,1,5,1,2,1,14,1,5,1,5,2,2,1,15,2,2,5,4,1,4,1,51
  (total 144), the known numbers of groups of these orders.
* `rack.py`: augmented racks and an exact backtracking count of `|Aut(X)|` (colour refinement + closure
  propagation, early stop above a bound). `validate.py`: brute force over all permutations for 179
  random racks with ≤ 7 points, known values (`n!` for trivial quandles, `n·φ(n)` for dihedral
  quandles), and the formula `|Aut X| = |kernel|·|Stab(S)|` of Theorem C on random generating data.
* `search.py`: for each group, the admissible types, the Theorem 2.2 test, the test of Proposition 5
  (exhaustive over admissible types), then a search for S with `|Aut(X_S)| = |G|`, first among quandle
  types; `thmc.py`: a search guided by Theorem C (computes `Aut(G)` and its action on type classes).
* `verify.py`: rebuilds every stored quandle, checks the axioms and that G acts faithfully, recounts
  `|Aut X|`, and checks the Theorem C certificate (`Stab(S) = Inn(G)` computed inside `Aut(G)`,
  independent of the rack counter).
* `make_table.py`: the table below from `search_results.jsonl`.
* `extend.py`: the same pipeline for orders 33–63 and 81 (`extend_results.jsonl`, groups cached in
  `smallgroups_extra.json`; group counts obtained: 36:14, 40:14, 48:52, 54:15, 56:13, 60:12 solvable,
  63:4, 81:15, all equal to the known numbers). There the search is Theorem-C guided first, so every
  realization stored has `Stab = Inn` checked in `Aut(G)` and `|Aut X| = |G|` counted exactly.
* `family_checks.py`: instances of Corollary 10(a) for all `m·k ≤ 80`, Heisenberg p = 3, 5, and
  Theorem 12 for seven groups A (all OK). `check81.py`: Theorem 2.2 test for 81#14 over all 23
  subgroups (no admissible type avoids either nontrivial central element).

## 6. Table

<!-- TABLE START -->
Nonabelian groups of order <= 32 (abelian ones: 55, all realized by Corollary 3.2 of the source). Totals over all orders <= 32: realized 130 (incl. abelian), excluded 14, undecided 0. `n#k` is the k-th group of order n in `smallgroups_le32.json` (local numbering, not the GAP library). 'element orders' lists order:count. 'Theorem C certificate' = Stab(S) = Inn(G) checked in Aut(G); 'n/a' = the d-values do not generate G (certificate is then the exact count only).

| group | name | Z | G' | element orders | status | quandle found (orbit sizes) | Theorem C certificate |
|---|---|---|---|---|---|---|---|
| 6#2 | D6 | 1 | 3 | 2:3 3:2 | realized | 3 = 3 | 3 pts: n/a; 3 pts: Stab=Inn |
| 8#3 | D8 | 2 | 2 | 2:5 4:2 | realized | 4 = 4 | 4 pts: n/a; 6 pts: Stab=Inn |
| 8#5 | Q8 | 2 | 2 | 2:1 4:6 | excluded (Theorem 2.2) | - | - |
| 10#2 | D10 | 1 | 5 | 2:5 5:4 | realized | 7 = 2+5 | 7 pts: n/a; 7 pts: Stab=Inn |
| 12#3 | C2xD6 | 2 | 3 | 2:7 3:2 6:2 | realized | 5 = 2+3 | 5 pts: n/a; 6 pts: Stab=Inn |
| 12#4 | C3:C4(r=2) | 2 | 3 | 2:1 3:2 4:6 6:2 | realized | 7 = 4+3 | 7 pts: Stab=Inn |
| 12#5 | A4 | 1 | 4 | 2:3 3:8 | realized | 4 = 4 | 4 pts: Stab=Inn |
| 14#2 | D14 | 1 | 7 | 2:7 7:6 | realized | 9 = 2+7 | 9 pts: n/a; 9 pts: Stab=Inn |
| 16#3 | C2xD8 | 4 | 2 | 2:11 4:4 | realized | 6 = 2+4 | 6 pts: n/a; 9 pts: Stab=Inn |
| 16#4 | C2^2:C4 | 4 | 2 | 2:7 4:8 | realized | 8 = 4+4 | 8 pts: Stab=Inn; 8 pts: Stab=Inn |
| 16#7 | C4oD8 | 4 | 2 | 2:7 4:8 | realized | 11 = 8+1+2 | 11 pts: n/a; 11 pts: Stab=Inn |
| 16#8 | M16 | 4 | 2 | 2:3 4:4 8:8 | realized | 10 = 8+2 | 10 pts: n/a; 10 pts: Stab=Inn |
| 16#9 | C2xQ8 | 4 | 2 | 2:3 4:12 | excluded (Theorem 2.2) | - | - |
| 16#10 | C4:C4(r=3) | 4 | 2 | 2:3 4:12 | realized | 8 = 4+4 | 8 pts: Stab=Inn |
| 16#11 | D16 | 2 | 4 | 2:9 4:2 8:4 | realized | 10 = 8+2 | 10 pts: n/a; 10 pts: Stab=Inn |
| 16#12 | SD16 | 2 | 4 | 2:5 4:6 8:4 | realized | 10 = 8+2 | 10 pts: n/a; 10 pts: Stab=Inn |
| 16#14 | Q16 | 2 | 4 | 2:1 4:10 8:4 | excluded (Theorem 2.2) | - | - |
| 18#2 | C3xD6 | 3 | 3 | 2:3 3:8 6:6 | realized | 6 = 6 | 6 pts: n/a; 6 pts: Stab=Inn |
| 18#3 | (C3^2):(C2) | 1 | 9 | 2:9 3:8 | realized | 19 = 9+3+3+2+2 | 19 pts: Stab=Inn |
| 18#5 | D18 | 1 | 9 | 2:9 3:2 9:6 | realized | 11 = 2+9 | 11 pts: n/a; 11 pts: Stab=Inn |
| 20#3 | C2xD10 | 2 | 5 | 2:11 5:4 10:4 | realized | 9 = 4+5 | 9 pts: n/a; 9 pts: Stab=Inn |
| 20#4 | C5:C4(r=4) | 2 | 5 | 2:1 4:10 5:4 10:4 | realized | 9 = 4+5 | 9 pts: Stab=Inn; 9 pts: Stab=Inn |
| 20#5 | C5:C4(r=2) | 1 | 5 | 2:5 4:10 5:4 | realized | 5 = 5 | 5 pts: n/a; 5 pts: Stab=Inn |
| 21#2 | C7:C3(r=2) | 1 | 7 | 3:14 7:6 | realized | 10 = 3+7 | 10 pts: n/a; 10 pts: Stab=Inn |
| 22#2 | D22 | 1 | 11 | 2:11 11:10 | realized | 13 = 2+11 | 13 pts: n/a; 13 pts: Stab=Inn |
| 24#3 | C3xD8 | 6 | 2 | 2:5 3:2 4:2 6:10 12:4 | realized | 7 = 3+4 | 7 pts: n/a; 9 pts: Stab=Inn |
| 24#4 | C2xC2xD6 | 4 | 3 | 2:15 3:2 6:6 | realized | 7 = 2+2+3 | 7 pts: n/a; 7 pts: Stab=Inn |
| 24#5 | C2xC3:C4(r=2) | 4 | 3 | 2:3 3:2 4:12 6:6 | realized | 9 = 2+4+3 | 9 pts: n/a; 9 pts: Stab=Inn |
| 24#6 | (C2^2xC3):(C2) | 2 | 6 | 2:9 3:2 4:6 6:6 | realized | 7 = 4+3 | 7 pts: n/a; 10 pts: Stab=Inn |
| 24#8 | C4xD6 | 4 | 3 | 2:7 3:2 4:8 6:2 12:4 | realized | 7 = 4+3 | 7 pts: n/a; 8 pts: Stab=Inn |
| 24#9 | C3:C8(r=2) | 4 | 3 | 2:1 3:2 4:2 6:2 8:12 12:4 | realized | 11 = 8+3 | 11 pts: Stab=Inn |
| 24#10 | C3xQ8 | 6 | 2 | 2:1 3:2 4:6 6:2 12:12 | excluded (Theorem 2.2) | - | - |
| 24#11 | D24 | 2 | 6 | 2:13 3:2 4:2 6:2 12:4 | realized | 9 = 4+2+3 | 9 pts: n/a; 12 pts: Stab=Inn |
| 24#12 | Dic6 | 2 | 6 | 2:1 3:2 4:14 6:2 12:4 | excluded (Theorem 2.2) | - | - |
| 24#13 | A4xC2 | 2 | 4 | 2:7 3:8 6:8 | realized | 6 = 6 | 6 pts: n/a; 6 pts: Stab=Inn |
| 24#14 | S4 | 1 | 12 | 2:9 3:8 4:6 | realized | 4 = 4 | 4 pts: n/a; 6 pts: Stab=Inn |
| 24#15 | SL(2,3) | 2 | 8 | 2:1 3:8 4:6 6:8 | realized | 8 = 8 | 8 pts: Stab=Inn; 8 pts: Stab=Inn |
| 26#2 | D26 | 1 | 13 | 2:13 13:12 | realized | 15 = 2+13 | 15 pts: n/a; 15 pts: Stab=Inn |
| 27#3 | (C3^2):(C3) | 3 | 3 | 3:26 | realized | 12 = 9+3 | 12 pts: Stab=Inn; 12 pts: Stab=Inn |
| 27#4 | C9:C3(r=4) | 3 | 3 | 3:8 9:18 | realized | 12 = 9+3 | 12 pts: n/a; 12 pts: Stab=Inn |
| 28#3 | C2xD14 | 2 | 7 | 2:15 7:6 14:6 | realized | 11 = 4+7 | 11 pts: n/a; 11 pts: Stab=Inn |
| 28#4 | C7:C4(r=6) | 2 | 7 | 2:1 4:14 7:6 14:6 | realized | 11 = 4+7 | 11 pts: Stab=Inn; 11 pts: Stab=Inn |
| 30#2 | C3xD10 | 3 | 5 | 2:5 3:2 5:4 6:10 15:8 | realized | 10 = 3+2+5 | 10 pts: n/a; 10 pts: Stab=Inn |
| 30#3 | C5xD6 | 5 | 3 | 2:3 3:2 5:4 10:12 15:8 | realized | 8 = 5+3 | 8 pts: n/a; 8 pts: Stab=Inn |
| 30#4 | D30 | 1 | 15 | 2:15 3:2 5:4 15:8 | realized | 10 = 2+3+5 | 10 pts: n/a; 17 pts: Stab=Inn |
| 32#3 | C2xC2xD8 | 8 | 2 | 2:23 4:8 | realized | 13 = 8+2+2+1 | 13 pts: Stab=Inn |
| 32#4 | C2xC2^2:C4 | 8 | 2 | 2:15 4:16 | realized | 13 = 8+4+1 | 13 pts: Stab=Inn |
| 32#5 | (C2^4):(C2) | 4 | 4 | 2:19 4:12 | realized | 8 = 4+4 | 8 pts: n/a; 12 pts: Stab=Inn |
| 32#8 | C2xC4oD8 | 8 | 2 | 2:15 4:16 | realized | 13 = 8+2+2+1 | 13 pts: Stab=Inn |
| 32#9 | (C4^2):(C2) | 8 | 2 | 2:7 4:24 | realized | 13 = 8+4+1 | 13 pts: Stab=Inn |
| 32#10 | C2xM16 | 8 | 2 | 2:7 4:8 8:16 | realized | 13 = 8+4+1 | 13 pts: Stab=Inn |
| 32#11 | C4xD8 | 8 | 2 | 2:11 4:20 | realized | 11 = 4+4+2+1 | 11 pts: Stab=Inn |
| 32#12 | (C2xC8):(C2) | 8 | 2 | 2:7 4:8 8:16 | realized | 12 = 8+4 | 12 pts: Stab=Inn |
| 32#13 | C2xC2xQ8 | 8 | 2 | 2:7 4:24 | excluded (Theorem 2.2) | - | - |
| 32#14 | C2xC4:C4(r=3) | 8 | 2 | 2:7 4:24 | realized | 11 = 4+4+2+1 | 11 pts: Stab=Inn |
| 32#15 | (C2^2xC4):(C2) | 4 | 4 | 2:15 4:16 | realized | 14 = 8+4+2 | 14 pts: Stab=Inn |
| 32#16 | (C2xQ8):(C2) | 4 | 4 | 2:7 4:24 | realized | 14 = 8+4+2 | 14 pts: Stab=Inn |
| 32#17 | (C2xC4):(C4) | 8 | 2 | 2:7 4:24 | realized | 12 = 4+4+4 | 12 pts: Stab=Inn; 12 pts: Stab=Inn |
| 32#18 | (C2^2xC4):(C2) | 4 | 4 | 2:11 4:20 | realized | 14 = 8+4+2 | 14 pts: Stab=Inn |
| 32#19 | (C2xD8):(C2) | 4 | 4 | 2:19 4:12 | realized | 16 = 8+4+2+2 | 16 pts: Stab=Inn |
| 32#20 | (C2^2:C4):(C2) | 4 | 4 | 2:11 4:20 | realized | 16 = 8+4+2+2 | 16 pts: Stab=Inn |
| 32#21 | C2xD16 | 4 | 4 | 2:19 4:4 8:8 | realized | 13 = 8+2+2+1 | 13 pts: Stab=Inn |
| 32#22 | C2xSD16 | 4 | 4 | 2:11 4:12 8:8 | realized | 13 = 8+2+2+1 | 13 pts: Stab=Inn |
| 32#23 | (C2xC8):(C2) | 4 | 4 | 2:11 4:12 8:8 | realized | 12 = 8+4 | 12 pts: Stab=Inn |
| 32#24 | (C2xD8):(C2) | 2 | 2 | 2:19 4:12 | realized | 10 = 8+2 | 10 pts: n/a; 14 pts: Stab=Inn |
| 32#25 | (M16):(C2) | 2 | 4 | 2:11 4:4 8:16 | realized | 10 = 8+2 | 10 pts: n/a; 12 pts: Stab=Inn |
| 32#26 | (C2xD8):(C2) | 2 | 4 | 2:15 4:8 8:8 | realized | 8 = 8 | 8 pts: n/a; 14 pts: Stab=Inn |
| 32#27 | (C2^2:C4):(C2) | 2 | 4 | 2:11 4:20 | realized | 8 = 8 | 8 pts: n/a; 12 pts: Stab=Inn |
| 32#28 | (C4^2):(C2) | 4 | 4 | 2:7 4:24 | realized | 22 = 8+8+2+2+2 | 22 pts: Stab=Inn |
| 32#30 | C8:C4(r=5) | 8 | 2 | 2:3 4:12 8:16 | realized | 12 = 4+8 | 12 pts: Stab=Inn; 12 pts: Stab=Inn |
| 32#31 | C4xQ8 | 8 | 2 | 2:3 4:28 | excluded (N*) | - | - |
| 32#32 | C4:C8(r=3) | 8 | 2 | 2:3 4:12 8:16 | realized | 12 = 4+8 | 12 pts: Stab=Inn; 12 pts: Stab=Inn |
| 32#33 | (C4^2):(C2) | 4 | 4 | 2:7 4:16 8:8 | realized | 8 = 8 | 8 pts: n/a; 12 pts: Stab=Inn |
| 32#34 | (C4):(Q8) | 4 | 4 | 2:3 4:28 | excluded (Theorem 2.2) | - | - |
| 32#35 | nonsplit[|Z|=4,|G'|=4] | 4 | 4 | 2:3 4:28 | realized | 22 = 8+8+2+2+2 | 22 pts: Stab=Inn |
| 32#37 | (C2xC8):(C2) | 8 | 2 | 2:7 4:8 8:16 | realized | 19 = 16+2+1 | 19 pts: Stab=Inn |
| 32#38 | M32 | 8 | 2 | 2:3 4:4 8:8 16:16 | realized | 18 = 16+2 | 18 pts: n/a; 18 pts: Stab=Inn |
| 32#39 | C8:C4(r=3) | 4 | 4 | 2:3 4:20 8:8 | realized | 12 = 4+8 | 12 pts: Stab=Inn; 12 pts: Stab=Inn |
| 32#40 | (C2xC8):(C2) | 4 | 4 | 2:11 4:12 8:8 | realized | 19 = 16+1+2 | 19 pts: n/a; 19 pts: Stab=Inn |
| 32#41 | <a,b|a^8,b^4=a^4,bab^-1=a^3> | 4 | 4 | 2:3 4:4 8:24 | excluded (Theorem 2.2) | - | - |
| 32#42 | C2xQ16 | 4 | 4 | 2:3 4:20 8:8 | excluded (Theorem 2.2) | - | - |
| 32#43 | C8:C4(r=7) | 4 | 4 | 2:3 4:20 8:8 | realized | 12 = 4+8 | 12 pts: Stab=Inn; 12 pts: Stab=Inn |
| 32#44 | (Q8):(C4) | 4 | 4 | 2:3 4:20 8:8 | realized | 12 = 4+8 | 12 pts: Stab=Inn; 12 pts: Stab=Inn |
| 32#45 | (C4oD8):(C2) | 2 | 2 | 2:11 4:20 | excluded (Theorem 2.2) | - | - |
| 32#46 | (M16):(C2) | 2 | 4 | 2:7 4:16 8:8 | excluded (Theorem 2.2) | - | - |
| 32#47 | nonsplit[|Z|=2,|G'|=4] | 2 | 4 | 2:3 4:12 8:16 | excluded (Theorem 2.2) | - | - |
| 32#48 | D32 | 2 | 8 | 2:17 4:2 8:4 16:8 | realized | 18 = 16+2 | 18 pts: n/a; 18 pts: Stab=Inn |
| 32#49 | SD32 | 2 | 8 | 2:9 4:10 8:4 16:8 | realized | 18 = 16+2 | 18 pts: n/a; 18 pts: Stab=Inn |
| 32#51 | Q32 | 2 | 8 | 2:1 4:18 8:4 16:8 | excluded (Theorem 2.2) | - | - |
<!-- TABLE END -->

## 7. Orders 33–63 and 81 (evidence)

Run with `extend.py` (Section 0, second replay line). Every group not listed below is realized by a
quandle with a Theorem C certificate (largest quandle used: 36 points for `Dih(C5^2)`, order 50).

| order | groups | nonabelian realized | excluded (all by Theorem 2.2 of the source) |
|---|---|---|---|
| 33–39, 42, 44, 46, 50, 52, 55, 57, 58, 62, 63 | all | all | none |
| 40 | 14 | 9 | `C5xQ8`, `Dic10` |
| 48 | 52 | 40 | `C2xC3xQ8`, `C2xDic6`, `C3xQ16`, `Dic12`, `(C4xS3):C2` (48#39), `S3xQ8`, `C3:Q16` |
| 54 | 15 | 12 (11 by search, `Dih(C3^3)` = 54#4 by Theorem 12; the search skips `|Aut(G)| > 30000`) | none |
| 56 | 13 | 8 | `C7xQ8`, `Dic14` |
| 60 | 13 | 10 solvable + `A5` (source, Prop. 3.9) | none |
| 81 | 15 | 9 of 10 | 81#14 (maximal class, presentation in Section 0) |

Notable realizations: `GL(2,3)`, the binary octahedral group `2O` (48#50, centre C2, unique
involution, Sylow 2-subgroup `Q16`; 22-point quandle), `SL(2,3)xC2`, `C2^3xS3` (19 points),
`C2^4:C3` (30 points).

## 8. What is proved, what is evidence, open points

* Proved (Sections 1–4): Lemmas 1–3, Proposition 5, Corollaries 6, 7, 10, Theorems C, 9, 11, 12 and the
  extraspecial remark, for all finite groups as quantified there.
* Computer-certified (exact, replayable): the status of each of the 144 groups of order ≤ 32 (realized:
  explicit quandle table in `search_results.jsonl`, exact count `|Aut X| = |G|`, and Theorem C
  certificate; excluded: Theorem 2.2 test or the exhaustive test of Proposition 5, which is complete
  because admissible types are finitely many and Proposition 5(c) bounds the moving orbits). Same for
  orders 33–63 and 81 with the stated exceptions handled by proofs. Trust base: `groups.py` (group
  tables, isomorphism test), `rack.py` (automorphism count; validated in `validate.py` against brute
  force on 179 racks and against the formula of Theorem C on 79 racks), and the Theorem C code path
  which does not use the rack counter.
* Not done here: order 64; order 72 (where, according to the source, Saki found the smallest centreless
  group that is not an automorphism group of a rack; `obstruction.md` treats `C3^2:Q8`). The extension
  logs are concatenated in `extend_all.log` (several partial runs; `extend_results.jsonl` keeps the
  last record per group).
* Questions suggested by the data. (1) For every group of order ≤ 63 and of order 81, realizable ⇔ the
  necessary condition of Proposition 5 holds. Is Proposition 5 sufficient for nilpotent groups? (It is
  not sufficient in general if Saki's order-72 example is correct, since for centreless groups it only
  asks for faithfulness.) (2) Every realizable group found is realizable by Theorem C, i.e. with
  `Inn(X) = G`. Is this always possible? (3) `2^{1+2k}_+`, k ≥ 3.

