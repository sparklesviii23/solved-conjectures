# Second generator and emptiness of the dyadic disk

Setting as in [rank-and-disk.md](rank-and-disk.md): X is v³ = u⁵ + 2 (genus 4), J is its Jacobian, P = (−1,1), K = ℚ(α) with α⁵ = 2, e = α − 1 and f = 1 + α + α³. The earlier work gives 1 ≤ rank J(ℚ) ≤ 2 and at most one rational point in the dyadic disk v₂(u) ≤ −3.

## 1. Rank is exactly 2 (the class f lifts)

Exact identity:

    (1 + u + u²)³ + (u⁵ + 2) = (u³ + u² + 1)(u³ + 3u² + 3u + 3).

So the function g = v + 1 + u + u² cuts out the rational divisor D₁ + D₂, where

* D₁ = {u³ + u² + 1 = 0, v = −(1 + u + u²)} and
* D₂ = {u³ + 3u² + 3u + 3 = 0, v = −(1 + u + u²)}.

Both cubics are irreducible over ℚ, and D₁ + D₂ ~ 6∞. Let G₁ = [P − ∞] and G₂ = [D₁ − 3∞].

Descent image: the image of G₂ is −r(−α) ≡ 1 + α² − α³, where r = u³ + u² + 1. At p = 13 with α ↦ 6, the cubic character is trivial on e and nontrivial on this image. So the image is not in ⟨e⟩, and G₂ is independent of G₁. With 30 characters the image matches e²f, which lies in the Selmer group ⟨e,f⟩ of rank-and-disk.md. That is a consistency check on that computation. Since rank ≤ 2, rank J(ℚ) = 2, and G₁, G₂ generate a subgroup of finite index. The independence also follows from the 2-adic logs below: the (n=1,2) minor of (log G₁, log G₂) has valuation 3.

## 2. Strassmann kills the last point

Use the same disk parametrisation: u = s⁻³, v = s⁻⁵(1 + 2s¹⁵)^{1/3}, with holomorphic basis u^a du/v^b for (a,b) = (2,2), (0,1), (1,2), (0,2) and n = 5b − 3(a+1) = 1, 2, 4, 7. Up to the common factor −3:

    H_n(s) = Σ_k binom(−b/3, k) 2^k s^{n+15k} / (n+15k).

* log G₁ = H(−1).
* log G₂ = Tr_{ℚ₈/ℚ₂} H(s₁), where s₁ = u₁^{−1/3} and u₁ is a root of u³ + u² + 1. The prime 2 is inert there, so u₁ is a unit and |s₁| = 1. That puts the point inside the infinity residue disk of the good model over ℚ₂(2^{1/15}). The branch of v was checked: s₁⁻⁵(1 + 2s₁¹⁵)^{1/3} = −(1 + u₁ + u₁²).

Valuations of the log coordinates (n = 1, 2, 4, 7):

* G₁: (−2, −2, −2, 0).
* G₂: (−2, −2, −2, 0).

The annihilating space of (log G₁, log G₂) is 2-dimensional. Pick the element with c₂ = 0. Then F(s) = Σ c_n H_n(s) has v(c₁) = v(c₄) = v(c₇) = −4. With s = 2t, the values v(a_m) + m are:

| m | 1 | 4 | 7 | 16 | 19 | 22 | … |
|---|---|---|---|---|---|---|---|
| v(a_m)+m | −3 | −2 | 3 | 10 | 17 | 19 | ↑ |

The minimum −3 is attained only at m = 1, so the Strassmann index on 2ℤ₂ is 1. Hence s = 0 (the point ∞) is the only zero in the disk. The tail bound is v(c_n) + 16k + n − log₂(n+15k) > −3 for k ≥ 1. The other choice, c₁ = 0, gives index 2 with a double zero at s = 0, which is consistent.

Every rational point with v₂(u) = −3j, j ≥ 1, lies in this disk. Its log lies in span(log G₁, log G₂), so it is a zero of F. **Therefore X has no rational point with v₂(u) ≤ −3.** In particular, there are no odd A, C (of any sign) with A⁵ + 2^{15j+1} = C³ and j ≥ 1. This closes h ≡ 1 (mod 15), and so the residues 1, 31 and 46 (mod 60).

## 3. Independent check of the log machinery

D₂ lives over ℚ(∛2), where u = −1 − ∛2 and 2 is totally ramified. Computing log(D₂ − 3∞) in ℤ₂[∛2], a separate ring with a separate trace, gives log D₁ + log D₂ ≡ 0 to 2-adic valuation ≥ 256 in all four coordinates. That precision is limited only by the series truncation. This confirms the relation D₁ + D₂ ~ 6∞ inside the 2-adic logarithm.

## 4. Independent re-derivation of rank J(ℚ) ≤ 2

[independent-rank-bound.py](independent-rank-bound.py) redoes the λ = 1 − ζ₃ descent from scratch and shares no code with rank_descent.py or rank_local.py. Here E = K(ζ₃).

* **Cl(K) = 1.** The Minkowski bound is 13.92. Generators: α (norm 2), 1+α (3), 1+α+α² (7) and 1+α+α²+α⁴ (13). The prime over 5 is (α−2)/(α(1+α)), since N(α−2) = −30. There is no degree-one prime over 11. The units e and f are independent mod cubes, so O_K^×/cubes = ⟨e,f⟩.
* **Cl(E)[3] = 0 by reflection, with no relation certificate.**
  * The plus part is Cl(K)[3] = 0.
  * For the minus part, Kummer theory with μ₃ ⊂ E turns a nonzero minus class into some x ∈ K^× with x O_E = I³ and E(∛x)/E unramified. Because h_K = 1, x is a unit times a cube, so x ∈ ⟨e,f⟩.
  * None of the 8 nontrivial classes e^i f^k is 3-primary (x^{q−1} ≡ 1 mod π³) at both primes over 3; e^i f^k with (i,k) = (1,2) or (2,1) is unramified at the ℚ₃(ζ) prime but not at the ℚ₈₁(ζ) prime.
  * This argument is independent of the 79-row certificate.
* **Global units.** New units of E were found by search: (−1+α+α²−α⁴) + ζ(−2+α²+α³) and (−1−α+α²+α³) + ζ(α+α²−α⁴), each normalised to N_{E/F} = −1. Together with e and f they are independent mod cubes; adding ζ gives rank 5, which is unit rank 4 plus μ₃. So they span the 4-dimensional norm-kernel unit space.
* **Local image at 3.** The local points use b = 0, ζ and 1+2ζ in degree 1, and b = η and 2η over the unramified quadratic extension. Their 5 images are independent unit classes in ℚ₈₁(ζ)^×/cubes. The cube subgroup mod π⁴ was found by brute force and has 27 elements. Schaefer's formula gives dimension 1 + 4 = 5, so these images span the local image.
* **Result.** The global unit image has dimension 4, the local image 5, and their joint span 7. So Sel^λ(J/F) ≤ 2 and rank J(ℚ) ≤ 2, matching rank-and-disk.md. The images of P and D₁ lie in the local image, as they must.

Together with §1, rank J(ℚ) = 2 and Ш(J/F)[λ] = 0.

## 5. The other residues of h mod 15

**3 ∤ h, 5 ∤ h.** [independent-residues.py](independent-residues.py) shares no code with residue_classes.py. Let θ³ = 2. Then ℤ[θ] has class number 1 (Minkowski bound < 3) and unit group ±η^ℤ with η = θ − 1. Write h = 3k + r with r ∈ {1, 2}. The equation becomes C³ − (2^k θ^r)³ = A⁵.

* 3 ∤ A. Cubes mod 9 are 0 and ±1, and 2^h ≡ ±1 (mod 9) only when 3 | h.
* C is odd.
* So the two factors are coprime, and C − 2^k θ^r = η^i γ⁵ with i ∈ {0,…,4} and γ ∈ ℤ[θ]. Since η is not a 5th power mod 31, it generates the units mod 5th powers.
* Put h = h₀ + 15j and divide by 2^{5j} at the moduli 25 and 31. Each twist then becomes a coefficient test that depends only on h₀.
* The survivors at both moduli are (h₀, i) = (1,1), (5,0), (5,1), (10,0), (10,4), the same as the harness's residue-classes.json.
* So h₀ ∈ {2, 4, 7, 8, 11, 13, 14} are excluded, which leaves only h ≡ 1 (mod 15).

**3 | h.** (C, −2^{h/3}, A) is a nontrivial primitive solution of x³ + y³ = z⁵. Bruin, *On powers as sums of two cubes*, ANTS IV, LNCS 1838 (2000), proves there is none.

**5 | h.** (A, 2^{h/5}, C) is a nontrivial primitive solution of x⁵ + y⁵ = z³. Poonen, *Some Diophantine equations of the form xⁿ + yⁿ = zᵐ*, Acta Arith. 86 (1998), proves there is none.

**h ≡ 1 (mod 15).** §2 excludes it for all j ≥ 1. Siksek–Stoll is no longer needed.

**Conclusion.** A⁵ + 2^h = C³ has no solution in odd integers A, C with h ≥ 3. This holds for either sign of A and C.

## Dependencies and scope

* rank J(ℚ) ≤ 2 has now been derived twice, by rank-and-disk.md and by §4. The only theoretical inputs are standard: Schaefer's descent and local-image formula, Hecke's criterion for unramified Kummer extensions, and Strassmann's theorem.
* The other inputs are the two published theorems in §5 and the two exact residue computations, which agree with each other.
* This is one narrow sub-family of Beal. The conjecture itself stays open.

## Replay

    python3 replay-disk-chabauty.py    # uses disk_chabauty_core.py; about 0.3 s

It checks the identity, the separating character, the logs, the annihilator and the Strassmann index. For the D₂ cross-check, run `python3 crosscheck-d2-log.py`.

    python3 independent-rank-bound.py  # about 1 s; independent rank J(Q) <= 2
    python3 independent-residues.py    # instant; h mod 15 twist table
