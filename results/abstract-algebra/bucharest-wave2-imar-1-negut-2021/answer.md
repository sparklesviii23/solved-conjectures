# WAVE2_IMAR-1 — Neguţ, Conjecture 4.5 (χ_{B_0}(z) = Exp[A_Q(1, z)])

Status: **OPEN in general. No counterexample. New partial results (proved) and exact computational evidence.**
Not peer reviewed.

Source: A. Neguţ, *Shuffle algebras for quivers and R-matrices*, arXiv:2109.14517 (local copy
`source paper 2109.14517.txt` and `.pdf`). No literature search was made; only the local text and PDF were used.

## 1. Statement and definitions (copied from the source)

Quiver Q, vertex set I, edge set E, "edge loops and multiple edges are allowed". Field F = Q(q, t_e)_{e∈E}.
n = (n_i)_{i∈I} ∈ N^I (0 ∈ N).

* (2.1) V = ⊕_{n∈N^I} F[..., z_{i1}^{±1}, ..., z_{in_i}^{±1}, ...]^{sym}, "sym" = symmetric in z_{i1},...,z_{in_i}
  for each i separately.
* (2.3) ζ_ij(x) = ((1 − x q^{-1})/(1 − x))^{δ_i^j} ∏_{e = i→j} (1/t_e − x) ∏_{e = j→i} (1 − t_e/(q x)).
* Definition 2.2. S ⊂ V is the set of Laurent polynomials F satisfying the wheel conditions
  (2.4)  F|_{z_{ia} = q z_{jb}/t_e = q z_{ic}} = F|_{z_{ja} = t_e z_{ib} = q z_{jc}} = 0
  for all edges e = i→j and all a ≠ c (and further a ≠ b ≠ c if i = j).
  (The PDF text layer drops the factor "q z_{jb}/t_e" in the first condition; it was read from the page image,
  page 3 of the PDF.)
* (2.5) deg F = (n, d): F in the n-th summand, homogeneous of degree d; hdeg F = n, vdeg F = d.
* (3.2) ⟨k, l⟩ = Σ_{i,j∈I} k_i l_j #(arrows i→j).
* Definition 3.3. F ∈ A^+ (= S) has slope ≤ m if
  (3.6)  lim_{ξ→∞} F(..., ξ z_{i1}, ..., ξ z_{ik_i}, z_{i,k_i+1}, ..., z_{in_i}, ...) / ξ^{m·k + ⟨k, n−k⟩}
  is finite for all 0 ≤ k ≤ n.
* Definition 3.6. B_m ⊂ A^+ consists of elements of slope ≤ m and naive slope = m (vdeg F = m·hdeg F);
  B_m|n = A_{≤m}|_{n, m·n}. For m = 0: **B_0|n = {F ∈ S_{n,0} : (3.6) holds with m = 0}**, i.e. symmetric
  Laurent polynomials of total degree 0 satisfying the wheel conditions and the growth conditions (3.6) — as the
  source itself says after Conjecture 4.5.
* Definition 4.4. A_{Q,n}(t) counts isomorphism classes of n-dimensional absolutely indecomposable
  representations of Q over F_t; A_Q(t, z) = Σ_{n ∈ N^I∖0} A_{Q,n}(t) z^n.
* (4.3) χ_{B_0}(z) = Σ_n dim B_0|n z^n;  Exp[Σ d_n z^n] := ∏_{n≠0} (1 − z^n)^{−d_n}.
* **Conjecture 4.5.** For any quiver Q, χ_{B_0}(z) = Exp[A_Q(1, z)]; i.e. B_0 is isomorphic (as a graded vector
  space) to the symmetric algebra of a graded vector space of graded dimension A_Q(1, z).

Quantifiers: for every quiver Q and every n ∈ N^I, dim_F B_0|n = [z^n] Exp[A_Q(1, z)].

What the source establishes: nothing is proved in general. It reports a computer verification for one vertex with
g ∈ {1,2,3} loops up to n = 5, and for two vertices with d ∈ {1,2,3,4} edges between them up to (3,3); and says
that for g = 1, d = 1, d = 2 one has B_0 = U_q(gl^_1), U_q(sl_3), U_q(sl^_2) "respectively. In these cases,
Conjecture 4.5 is easily verified." (§4.2 also recalls B_{(0,...,0)} = U_q(gl^_n) for the cyclic quiver of length n,
from the source's reference [25].)

## 2. Reformulation used in all computations and proofs

Write m_λ = ∏_i m_{λ_i}(z_{i•}) for the orbit sums, λ_i a multiset of n_i integers. Distinct monomials cannot
cancel in F(ξ z_S, z_rest), so (3.6) with m = 0 holds iff every monomial occurring in F satisfies, for every
0 ≤ k ≤ n,

  Σ_i (sum of the k_i largest exponents of colour i) ≤ ⟨k, n − k⟩.                    (★)

Hence B_0|n = {F = Σ c_λ m_λ : each λ with c_λ ≠ 0 has total degree 0 and satisfies (★); F satisfies (2.4)}.
(★) with k = e_i and k = n − e_i bounds every exponent, so the space is finite-dimensional.
Wheel restriction: with two variables of colour a set to q w and w and one variable of colour b set to c w
(c = t_e for the first condition, c = q/t_e for the second; for a loop both, with three distinct variables),

  m_λ|_{...} = Σ_{(α,β,γ)} q^α c^γ w^{α+β+γ} m_{λ − {α,β,γ}}(remaining variables),

the sum running over sequences of values drawn from the multisets (α, β from λ_a, γ from λ_b). The coefficients
of w^s m_μ give the linear conditions. Conditions only arise when some n_i ≥ 2 (≥ 3 for a loop alone).

## 3. Computational results (exact linear algebra mod primes)

`b0.py` builds the basis (★) and the wheel conditions exactly, specialises q, t_e to random residues and computes
the rank mod p (two independent specialisations, p = 524287 and 524269; for bases ≤ 600 also p = 2^31 − 1 with a
second elimination routine). `kac.py` computes A_{Q,n}(t) exactly from Hua's formula (tested: Dynkin A_1, A_2,
A_3 give 1 on positive roots and 0 elsewhere; Jordan quiver gives A_n = t). `compare.py` compares.

Rigour of the B_0 column: rank can only drop under specialisation, so each computed value is a **rigorous upper
bound** for dim_F B_0|n; equality holds with high probability (both specialisations agree in every case).
See GAP 1.

### Summary (all quivers run)

| quiver | arrows | graded pieces n checked | box | largest basis | all match |
|---|---|---|---|---|---|
| 2loop_ext | [(0, 0), (0, 0)] | 6 | (6,) | 3996 | ALL MATCH |
| 2loops_arrow | [(0, 0), (0, 0), (0, 1)] | 11 | (3, 2) | 153 | ALL MATCH |
| 3kronecker | [(0, 1), (0, 1), (0, 1)] | 15 | (3, 3) | 1556 | ALL MATCH |
| 3loop | [(0, 0), (0, 0), (0, 0)] | 5 | (5,) | 2131 | ALL MATCH |
| 4kronecker | [(0, 1), (0, 1), (0, 1), (0, 1)] | 15 | (3, 3) | 5135 | ALL MATCH |
| A2 | [(0, 1)] | 24 | (4, 4) | 221 | ALL MATCH |
| A3 | [(0, 1), (1, 2)] | 26 | (2, 2, 2) | 52 | ALL MATCH |
| A3_sink | [(0, 1), (2, 1)] | 26 | (2, 2, 2) | 52 | ALL MATCH |
| cyclic2 | [(0, 1), (1, 0)] | 24 | (4, 4) | 6144 | ALL MATCH |
| cyclic3 | [(0, 1), (1, 2), (2, 0)] | 26 | (2, 2, 2) | 239 | ALL MATCH |
| double_2cycle | [(0, 1), (0, 1), (1, 0)] | 15 | (3, 3) | 1556 | ALL MATCH |
| jordan_ext | [(0, 0)] | 8 | (8,) | 5302 | ALL MATCH |
| kronecker | [(0, 1), (0, 1)] | 24 | (4, 4) | 6144 | ALL MATCH |
| loop_2cycle | [(0, 0), (0, 1), (1, 0)] | 15 | (3, 3) | 949 | ALL MATCH |
| loop_arrow_ext | [(0, 0), (0, 1)] | 24 | (4, 4) | 2251 | ALL MATCH |
| loop_loop_arrow | [(0, 0), (1, 1), (0, 1)] | 15 | (3, 3) | 586 | ALL MATCH |

Graded pieces n with n != 0 inside the box; 'largest basis' = number of admissible orbit sums before the wheel conditions.

### Detailed tables for the quivers named in the task

**jordan_ext** vertices 1, arrows [(0, 0)]

| n | A_Q,n(t) | A_Q,n(1) | [z^n] Exp | dim B0 (two specialisations) |
|---|---|---|---|---|
| (1,) | t | 1 | 1 | 1, 1 |
| (2,) | t | 1 | 2 | 2, 2 |
| (3,) | t | 1 | 3 | 3, 3 |
| (4,) | t | 1 | 5 | 5, 5 |
| (5,) | t | 1 | 7 | 7, 7 |
| (6,) | t | 1 | 11 | 11, 11 |
| (7,) | t | 1 | 15 | 15, 15 |
| (8,) | t | 1 | 22 | 22, 22 |

**2loop_ext** vertices 1, arrows [(0, 0), (0, 0)]

| n | A_Q,n(t) | A_Q,n(1) | [z^n] Exp | dim B0 (two specialisations) |
|---|---|---|---|---|
| (1,) | t**2 | 1 | 1 | 1, 1 |
| (2,) | t**5 + t**3 | 2 | 3 | 3, 3 |
| (3,) | t**10 + t**8 + t**7 + t**6 + t**5 + t**4 | 6 | 9 | 9, 9 |
| (4,) | t**17 + t**15 + t**14 + 2*t**13 + t**12 + 3*t**11 + 2*t**10 + 4*t**9 + 2*t**8 + 3*t**7 + t**6 + t**5 | 22 | 34 | 34, 34 |
| (5,) | t**26 + t**24 + t**23 + 2*t**22 + 2*t**21 + 3*t**20 + 3*t**19 + 5*t**18 + 5*t**17 + 7*t**16 + 7*t**15 + 9*t**14 + 9*t**13 + 10*t**12 + 9*t**11 + 8*t**10 + 6*t**9 + 4*t**8 + 2*t**7 + t**6 | 95 | 141 | 141, 141 |
| (6,) | t**37 + t**35 + t**34 + 2*t**33 + 2*t**32 + 4*t**31 + 3*t**30 + 6*t**29 + 6*t**28 + 9*t**27 + 9*t**26 + 14*t**25 + 13*t**24 + 19*t**23 + 19*t**22 + 25*t**21 + 25*t**20 + 33*t**19 + 30*t**18 + 37*t**17 + 34*t**16 + 36*t**15 + 31*t**14 + 31*t**13 + 21*t**12 + 18*t**11 + 10*t**10 + 6*t**9 + 2*t**8 + t**7 | 449 | 659 | 659, 659 |

**3loop** vertices 1, arrows [(0, 0), (0, 0), (0, 0)]

| n | A_Q,n(t) | A_Q,n(1) | [z^n] Exp | dim B0 (two specialisations) |
|---|---|---|---|---|
| (1,) | t**3 | 1 | 1 | 1, 1 |
| (2,) | t**9 + t**7 + t**5 | 3 | 4 | 4, 4 |
| (3,) | t**19 + t**17 + t**16 + t**15 + t**14 + 2*t**13 + t**12 + 2*t**11 + 2*t**10 + t**9 + t**8 + t**7 | 15 | 19 | 19, 19 |
| (4,) | t**33 + t**31 + t**30 + 2*t**29 + t**28 + 3*t**27 + 2*t**26 + 4*t**25 + 3*t**24 + 5*t**23 + 4*t**22 + 7*t**21 + 5*t**20 + 8*t**19 + 6*t**18 + 9*t**17 + 6*t**16 + 8*t**15 + 5*t**14 + 6*t**13 + 3*t**12 + 3*t**11 + t**10 + t**9 | 95 | 120 | 120, 120 |
| (5,) | t**51 + t**49 + t**48 + 2*t**47 + 2*t**46 + 3*t**45 + 3*t**44 + 5*t**43 + 5*t**42 + 7*t**41 + 7*t**40 + 10*t**39 + 10*t**38 + 13*t**37 + 14*t**36 + 17*t**35 + 18*t**34 + 22*t**33 + 23*t**32 + 27*t**31 + 28*t**30 + 32*t**29 + 33*t**28 + 37*t**27 + 38*t**26 + 40*t**25 + 40*t**24 + 41*t**23 + 39*t**22 + 38*t**21 + 34*t**20 + 31*t**19 + 26*t**18 + 21*t**17 + 16*t**16 + 11*t**15 + 7*t**14 + 4*t**13 + 2*t**12 + t**11 | 710 | 875 | 875, 875 |

**A2** vertices 2, arrows [(0, 1)]

| n | A_Q,n(t) | A_Q,n(1) | [z^n] Exp | dim B0 (two specialisations) |
|---|---|---|---|---|
| (0, 1) | 1 | 1 | 1 | 1, 1 |
| (1, 0) | 1 | 1 | 1 | 1, 1 |
| (0, 2) | 0 | 0 | 1 | 1, 1 |
| (1, 1) | 1 | 1 | 2 | 2, 2 |
| (2, 0) | 0 | 0 | 1 | 1, 1 |
| (0, 3) | 0 | 0 | 1 | 1, 1 |
| (1, 2) | 0 | 0 | 2 | 2, 2 |
| (2, 1) | 0 | 0 | 2 | 2, 2 |
| (3, 0) | 0 | 0 | 1 | 1, 1 |
| (0, 4) | 0 | 0 | 1 | 1, 1 |
| (1, 3) | 0 | 0 | 2 | 2, 2 |
| (2, 2) | 0 | 0 | 3 | 3, 3 |
| (3, 1) | 0 | 0 | 2 | 2, 2 |
| (4, 0) | 0 | 0 | 1 | 1, 1 |
| (1, 4) | 0 | 0 | 2 | 2, 2 |
| (2, 3) | 0 | 0 | 3 | 3, 3 |
| (3, 2) | 0 | 0 | 3 | 3, 3 |
| (4, 1) | 0 | 0 | 2 | 2, 2 |
| (2, 4) | 0 | 0 | 3 | 3, 3 |
| (3, 3) | 0 | 0 | 4 | 4, 4 |
| (4, 2) | 0 | 0 | 3 | 3, 3 |
| (3, 4) | 0 | 0 | 4 | 4, 4 |
| (4, 3) | 0 | 0 | 4 | 4, 4 |
| (4, 4) | 0 | 0 | 5 | 5, 5 |

**kronecker** vertices 2, arrows [(0, 1), (0, 1)]

| n | A_Q,n(t) | A_Q,n(1) | [z^n] Exp | dim B0 (two specialisations) |
|---|---|---|---|---|
| (0, 1) | 1 | 1 | 1 | 1, 1 |
| (1, 0) | 1 | 1 | 1 | 1, 1 |
| (0, 2) | 0 | 0 | 1 | 1, 1 |
| (1, 1) | t + 1 | 2 | 3 | 3, 3 |
| (2, 0) | 0 | 0 | 1 | 1, 1 |
| (0, 3) | 0 | 0 | 1 | 1, 1 |
| (1, 2) | 1 | 1 | 4 | 4, 4 |
| (2, 1) | 1 | 1 | 4 | 4, 4 |
| (3, 0) | 0 | 0 | 1 | 1, 1 |
| (0, 4) | 0 | 0 | 1 | 1, 1 |
| (1, 3) | 0 | 0 | 4 | 4, 4 |
| (2, 2) | t + 1 | 2 | 10 | 10, 10 |
| (3, 1) | 0 | 0 | 4 | 4, 4 |
| (4, 0) | 0 | 0 | 1 | 1, 1 |
| (1, 4) | 0 | 0 | 4 | 4, 4 |
| (2, 3) | 1 | 1 | 13 | 13, 13 |
| (3, 2) | 1 | 1 | 13 | 13, 13 |
| (4, 1) | 0 | 0 | 4 | 4, 4 |
| (2, 4) | 0 | 0 | 14 | 14, 14 |
| (3, 3) | t + 1 | 2 | 27 | 27, 27 |
| (4, 2) | 0 | 0 | 14 | 14, 14 |
| (3, 4) | 1 | 1 | 36 | 36, 36 |
| (4, 3) | 1 | 1 | 36 | 36, 36 |
| (4, 4) | t + 1 | 2 | 69 | 69, 69 |

**cyclic2** vertices 2, arrows [(0, 1), (1, 0)]

| n | A_Q,n(t) | A_Q,n(1) | [z^n] Exp | dim B0 (two specialisations) |
|---|---|---|---|---|
| (0, 1) | 1 | 1 | 1 | 1, 1 |
| (1, 0) | 1 | 1 | 1 | 1, 1 |
| (0, 2) | 0 | 0 | 1 | 1, 1 |
| (1, 1) | t + 1 | 2 | 3 | 3, 3 |
| (2, 0) | 0 | 0 | 1 | 1, 1 |
| (0, 3) | 0 | 0 | 1 | 1, 1 |
| (1, 2) | 1 | 1 | 4 | 4, 4 |
| (2, 1) | 1 | 1 | 4 | 4, 4 |
| (3, 0) | 0 | 0 | 1 | 1, 1 |
| (0, 4) | 0 | 0 | 1 | 1, 1 |
| (1, 3) | 0 | 0 | 4 | 4, 4 |
| (2, 2) | t + 1 | 2 | 10 | 10, 10 |
| (3, 1) | 0 | 0 | 4 | 4, 4 |
| (4, 0) | 0 | 0 | 1 | 1, 1 |
| (1, 4) | 0 | 0 | 4 | 4, 4 |
| (2, 3) | 1 | 1 | 13 | 13, 13 |
| (3, 2) | 1 | 1 | 13 | 13, 13 |
| (4, 1) | 0 | 0 | 4 | 4, 4 |
| (2, 4) | 0 | 0 | 14 | 14, 14 |
| (3, 3) | t + 1 | 2 | 27 | 27, 27 |
| (4, 2) | 0 | 0 | 14 | 14, 14 |
| (3, 4) | 1 | 1 | 36 | 36, 36 |
| (4, 3) | 1 | 1 | 36 | 36, 36 |
| (4, 4) | t + 1 | 2 | 69 | 69, 69 |

**loop_arrow_ext** vertices 2, arrows [(0, 0), (0, 1)]

| n | A_Q,n(t) | A_Q,n(1) | [z^n] Exp | dim B0 (two specialisations) |
|---|---|---|---|---|
| (0, 1) | 1 | 1 | 1 | 1, 1 |
| (1, 0) | t | 1 | 1 | 1, 1 |
| (0, 2) | 0 | 0 | 1 | 1, 1 |
| (1, 1) | t | 1 | 2 | 2, 2 |
| (2, 0) | t | 1 | 2 | 2, 2 |
| (0, 3) | 0 | 0 | 1 | 1, 1 |
| (1, 2) | 0 | 0 | 2 | 2, 2 |
| (2, 1) | t**2 + t | 2 | 5 | 5, 5 |
| (3, 0) | t | 1 | 3 | 3, 3 |
| (0, 4) | 0 | 0 | 1 | 1, 1 |
| (1, 3) | 0 | 0 | 2 | 2, 2 |
| (2, 2) | t | 1 | 7 | 7, 7 |
| (3, 1) | t**3 + t**2 + t | 3 | 10 | 10, 10 |
| (4, 0) | t | 1 | 5 | 5, 5 |
| (1, 4) | 0 | 0 | 2 | 2, 2 |
| (2, 3) | 0 | 0 | 7 | 7, 7 |
| (3, 2) | t**3 + t**2 + t | 3 | 17 | 17, 17 |
| (4, 1) | t**4 + t**3 + 2*t**2 + t | 5 | 20 | 20, 20 |
| (2, 4) | 0 | 0 | 7 | 7, 7 |
| (3, 3) | t | 1 | 20 | 20, 20 |
| (4, 2) | t**5 + t**4 + 3*t**3 + 2*t**2 + t | 8 | 43 | 43, 43 |
| (3, 4) | 0 | 0 | 20 | 20, 20 |
| (4, 3) | t**4 + t**3 + 2*t**2 + t | 5 | 58 | 58, 58 |
| (4, 4) | t | 1 | 63 | 63, 63 |


**No mismatch in any graded piece (279 graded pieces over 16 quivers; see the summary table).**

## 4. Proved results

Throughout, "Hua's formula" is the identity used in `kac.py`:
Σ_π ∏_{e:i→j} t^{⟨π^i,π^j⟩} / ∏_i (t^{⟨π^i,π^i⟩} b_{π^i}(t^{-1})) X^{|π|} = Exp((t−1)^{-1} Σ_n A_{Q,n}(t) X^n),
⟨λ,μ⟩ = Σ_k λ'_k μ'_k, b_λ(x) = ∏_k ∏_{j=1}^{m_k(λ)} (1 − x^j), Exp in both t and X. It is a published theorem
(J. Hua, 2000), cited from memory; it was checked here on Dynkin and Jordan quivers (logs/kac_tests.log).
Theorems A and B(ii) and Lemmas 1–2 do not use it.

### Lemma 1 (disjoint unions). If Q = Q' ⊔ Q'' then B_0(Q)|_{(n',n'')} ≅ B_0(Q')|_{n'} ⊗ B_0(Q'')|_{n''} and
A_Q = A_{Q'} + A_{Q''}. Hence Conjecture 4.5 for Q' and Q'' implies it for Q.

Proof. ⟨(k',k''),(l',l'')⟩ = ⟨k',l'⟩' + ⟨k'',l''⟩'' since no arrow joins the parts. Taking k = (n', 0) and
k = (0, n'') in (★) shows each part of a monomial has degree ≤ 0, so (total 0) each part has degree 0; then (★)
for (k', k'') is the sum of (★) for k' and for k'', so the admissible λ are exactly the pairs (λ', λ'') of admissible
ones and the candidate space is V' ⊗ V''. Each wheel condition involves one component only:
R_e(m_{λ'} m_{λ''}) = R_e(m_{λ'}) m_{λ''}. So B_0 = ker(W' ⊗ 1) ∩ ker(1 ⊗ W'') = ker W' ⊗ ker W''.
A representation of Q' ⊔ Q'' is the direct sum of its restrictions, so absolutely indecomposable ones live on one
part, giving A_Q = A_{Q'} + A_{Q''}; Exp turns sums into products. ∎

### Lemma 2 (opposite quiver). F(z) ↦ F(z^{-1}) is an isomorphism B_0(Q)|n → B_0(Q^op)|n (same t_e).
Hence, since A_{Q^op} = A_Q (transpose representations), the conjecture holds for Q iff it holds for Q^op.

Proof. Inversion negates exponents. For total degree 0, the sum over a k-subset of −d equals the sum of d over
the complementary (n−k)-subset, so (★) for Q (with n − k) becomes (★) for Q^op, as ⟨n−k, k⟩_Q = ⟨k, n−k⟩_{Q^op}.
For the wheel conditions: G(z) = F(z^{-1}) vanishes at z_{ia} = q w, z_{ic} = w, z_{jb} = t_e w iff F vanishes at
u_{ia} = w', u_{ic} = q w', u_{jb} = (q/t_e) w' (w' = 1/(q w)), which is the second condition (2.4) for the
reversed edge e' = j→i with t_{e'} = t_e (two variables of colour i at q w', w', one of colour j at (q/t_{e'}) w');
symmetrically for the other condition. ∎

### Theorem A (all quivers, multiplicity-free degrees). For every quiver Q and every n ∈ {0,1}^I with support T,
dim B_0|n = [z^n] Exp[A_Q(1,z)] = number of forests (acyclic edge subsets) of the underlying multigraph of Q on T,
loops ignored. Moreover A_{Q,1_T}(t) = t^{L} Σ_H (t−1)^{|H|−|T|+1} (H over connected spanning subsets of non-loop
arrows inside T, L = number of loops at vertices of T), so A_{Q,1_T}(1) = number of spanning trees.

Proof. (i) B_0 side. Each colour has at most one variable, so there are no wheel conditions and B_0|n has the basis
of monomials ∏_{i∈T} z_i^{d_i} with d ∈ Z^T, Σ d = 0 and d(S) ≤ c(S) := #{arrows S → T∖S} for all S ⊆ T (this
is (★) with k = 1_S). Let P = {d ∈ R^T : Σ d = 0, d(S) ≤ c(S) ∀S} and Z = Σ_{e} [0, v_e] (v_e = e_{tail} − e_{head},
e over non-loop arrows in T) the graphical zonotope.
P = Z: Z ⊆ P since a flow x ∈ [0,1]^E has net outflow d with d(S) ≤ Σ_{e: S→S^c} x_e ≤ c(S). Conversely, for
d ∈ P build the network s → x (capacity d_x, d_x > 0), x → sink (capacity −d_x, d_x < 0), tail → head (capacity 1
per arrow). The cut {s} ∪ S has capacity D^+ + c(S) − d(S) ≥ D^+ (D^+ = Σ_{d_x>0} d_x), so by max-flow/min-cut a
flow of value D^+ exists, i.e. d = Σ x_e v_e with x ∈ [0,1]^E.
Lattice points: L = {d ∈ Z^T : Σ d = 0}. For a non-loop arrow e, w = v_e is primitive in L and L/Zw is the lattice
of the contracted graph G/e, with v_f ↦ v_f(G/e) (arrows parallel to e become 0). Write Z(V ∪ w) = Z(V) + [0, w].
Over each point y of π(Z(V)) (π: projection along w) the fibre of Z(V) is a segment [a, b] and that of Z(V ∪ w)
is [a, b + w]; the new part (b, b + w] is half-open of length one step of the lattice line, so it contains exactly
one lattice point if y ∈ π(L) and none otherwise. Hence
|Z(G) ∩ L| = |Z(G∖e) ∩ L| + |Z(G/e) ∩ L(G/e)|, zero vectors change nothing, and |Z(∅) ∩ L| = 1. Forests obey the
same deletion–contraction recursion (forests containing e ↔ forests of G/e; loops never lie in a forest) with the
same initial value, so dim B_0|n = |P ∩ L| = #forests.
(ii) Kac side, directly from Definition 4.4. A representation of dimension 1_T is a scalar on each arrow inside T.
If the support H (non-loop arrows with nonzero scalar) does not connect T it splits along components. If it
connects T, End = scalars (an endomorphism is a tuple λ_x with λ_{tail} = λ_{head} along H), and this persists
over field extensions: absolutely indecomposable. Isomorphism is the action of (F_t^*)^T, which acts through
(F_t^*)^T/diagonal freely on representations with connected support and fixes loop scalars. Counting:
A_{Q,1_T}(t) = t^L Σ_H (t−1)^{|H|} / (t−1)^{|T|−1}; at t = 1 only |H| = |T| − 1 (spanning trees) survives.
(iii) [z^{1_T}] Exp[A(1,z)]: a 0/1 vector is a sum of a multiset of nonzero vectors only as a set partition of T
into blocks, each used once, and [z^m](1 − z^m)^{−a} = a. So the coefficient is Σ_{partitions} ∏_B τ(G[B]) =
number of spanning forests = number of forests. ∎

### Theorem B (all quivers, degree 2). For every quiver: (i) dim B_0|_{2e_i} = g_i + 1 = [z^{2e_i}] Exp, where g_i is
the number of loops at i; (ii) dim B_0|_{e_i+e_j} = m + 1 = [z^{e_i+e_j}] Exp (m = #arrows between i ≠ j, either
direction) — (ii) is the case |T| = 2 of Theorem A.
Proof of (i). F = Σ_{d≥0} c_d m_{(d,−d)}; (★) with k = e_i gives d ≤ ⟨e_i, e_i⟩ = g_i; no wheel condition (a loop
needs three variables). Hua's formula in degree 1, 2 gives A_{e_i}(t) = t^{g}, A_{2e_i}(t) = t^{2g−1}(t^{2g} − 1)/(t^2 − 1)
(done by hand; also `hua_symbolic.py`: A_{2e}(1) = g), so [z^{2e_i}] Exp = A_{2e_i}(1) + 1 = g + 1. ∎

### Theorem C (all quivers, degree 3e_i). For a vertex with g ≥ 0 loops, dim B_0|_{3e_i} = 2g² + 1 =
[z^{3e_i}] Exp[A_Q(1,z)], and A_{Q,3e_i}(1) = g(2g − 1).

Proof. Only loops at i enter. Candidates: m_λ, λ = (a ≥ b ≥ c), a + b + c = 0, a ≤ ⟨e_i, 2e_i⟩ = 2g and
a + b ≤ ⟨2e_i, e_i⟩ = 2g (i.e. c ≥ −2g). Counting (for b ≥ 0: c ∈ [−2g, −2b]; for b < 0: c ∈ [−2g − b, b])
gives N_g = (g+1)² + g² = 2g² + 2g + 1. Wheel conditions: by homogeneity and symmetry they are the 2g scalar
conditions F(q, c, 1) = 0 for c ∈ C = {t_e, q/t_e : e a loop at i}. Let Φ(F)(x) = F(q, x, 1), U = Φ(V) ⊆
W = span{x^β : |β| ≤ 2g} (dim 4g + 1).
(a) dim U ≥ 4g: Φ(1) = 1, Φ(m_{(1,0,−1)}) = (1+q^{-1})x + (q+q^{-1}) + (1+q)x^{-1}; for m = 2k ≤ 2g,
Φ(m_{(2k,−k,−k)}) = q^{-k}x^{2k} + (q^{2k}+q^{-k})x^{-k} and Φ(m_{(k,k,−2k)}) = (q^k+q^{-2k})x^k + q^k x^{-2k};
for m = 2k+1 ≤ 2g (k ≥ 1), Φ(m_{(2k+1,−k,−k−1)}) has x^{2k+1}-coefficient q^{-k} + q^{-k-1} and all other exponents
of absolute value ≤ k+1 < m, and Φ(m_{(k+1,k,−2k−1)}) likewise with leading x^{−(2k+1)}. All these λ satisfy the
bounds. Leading terms x^{±m} (2 ≤ m ≤ 2g) are distinct, so these 4g elements are independent.
(b) For symmetric homogeneous F of degree 0, F(q, q^{-1}, 1) = F(q², 1, q) = F(q, q², 1), so φ := ev_{q²} − ev_{q^{-1}}
annihilates U; with (a), Ann_W(U) = span(φ).
(c) The 2g + 2 points C ∪ {q², q^{-1}} are distinct and nonzero in F, and 2g + 2 ≤ 4g + 1 = dim W, so the
corresponding evaluations are independent on W; hence span{ev_c : c ∈ C} ∩ Ann(U) = 0 and the 2g wheel
conditions are independent on V. So dim B_0|_{3e_i} = N_g − 2g = 2g² + 1.
Kac side: `hua_symbolic.py` evaluates Hua's formula with t^g kept symbolic and expands at t = 1, giving
A_{3e}(1) = g(2g − 1) (cross-checked numerically for g ≤ 8 in check_deg3.log). Then
[z^{3e}] Exp = A_{3e}(1) + A_{2e}(1)A_{e}(1) + 1 = g(2g−1) + g + 1 = 2g² + 1. ∎

### Theorem D (all quivers, degree 2e_i + e_j). Let i ≠ j, g = #loops at i, a = #(i→j), b = #(j→i), m = a + b.
Then dim B_0|_{2e_i+e_j} = (2m+1)(g+1) + m(m−1)/2 − m = [z^{2e_i+e_j}] Exp, and A_{Q,2e_i+e_j}(1) = m(4g+m−1)/2.

Proof. Monomials x_1^α x_2^β y^γ (α ≥ β up to symmetry, α+β+γ = 0). (★): k=(1,0): α ≤ g+a; k=(2,0): γ ≥ −2a;
k=(0,1): γ ≤ 2b; k=(1,1): β ≥ −(g+b) (loops at j do not enter since n_j = 1). With s = α+β ∈ [−2b, 2a] the number of
orbits is Σ_s (min(g+a, s+g+b) − ⌈s/2⌉ + 1) = (2m+1)(g+1) + (m² − m)/2 =: N (the summation is written out after the proof;
checked on a grid in check_deg3.log). Wheel conditions: one per arrow between i and j,
F(q, 1, c) = 0 with c = t_e (e: i→j) or c = q/t_e (e: j→i); m distinct nonzero points. Each orbit maps under
F ↦ F(q,1,y) to a single monomial (q^α + q^β or q^α) y^γ, and every γ ∈ [−2a, 2b] occurs (take α = ⌈−γ/2⌉,
β = ⌊−γ/2⌋), so the image is all of span{y^γ : −2a ≤ γ ≤ 2b} (dim 2m+1 ≥ m) and the m evaluations are independent
(Vandermonde). So dim = N − m. Kac side: Hua's formula depends on a, b only through m; `hua_symbolic.py` gives
A_{2e_0+e_1}(1) = m(4g+m−1)/2, and [z^{2e_i+e_j}] Exp = A_{2e_i+e_j}(1) + A_{e_i+e_j}(1) + A_{2e_i}(1) + 1
= m(4g+m−1)/2 + m + g + 1 = N − m. ∎

Summation in Theorem D: Σ_s min(g+a, s+g+b) = (2m+1)(g+a) − m(m+1)/2 and Σ_{s=−2b}^{2a} ⌈s/2⌉ =
((2m+1)(a−b) + m)/2, so N = (2m+1) − ((2m+1)(a−b)+m)/2 + (2m+1)(g+a) − m(m+1)/2 = (2m+1)(g+1) + (m²−m)/2.

### Corollary. For every quiver Q (loops and multiple arrows allowed), (4.4) holds coefficientwise in every degree
n with |n| ≤ 3 and in every degree n ∈ {0,1}^I. (|n| = 3 splits into 3e_i, 2e_i + e_j, e_i + e_j + e_k.)
Theorems B(i), C, D use Hua's formula for the Kac side (GAP 2); Theorem A and Lemmas 1–2 are self-contained.
Combined with Lemma 1, the conjecture holds for a disjoint union whenever it holds for each part.

## 5. Gaps

* **GAP 1.** The table entries for dim B_0 are rigorous upper bounds only; equality with dim over Q(q, t_e) is
  probabilistic (random specialisation; two independent primes agree everywhere). An exact computation over
  Q(q, t_e), or an explicit spanning set in B_0, would close it.
* **GAP 2.** Hua's formula is cited from memory (not re-derived here). The Kac-side values used in Theorems B(i),
  C, D come from it (by an exact symbolic computation in `hua_symbolic.py`).
* **GAP 3.** The conjecture itself: no proof for any degree with |n| ≥ 4 that is not multiplicity-free, and no
  proof for any full quiver class beyond what Lemma 1 reduces to.

## 6. Failed attempt

The first implementation took the wheel condition from the PDF text layer, which reads F|_{z_ia = t_e z_jb = q z_ic};
the page image shows z_ia = q z_jb / t_e = q z_ic. With the wrong reading the Jordan quiver gave dim B_0|n =
1, 2, 4, 9, 21, 54 (n = 1..6) instead of the partition numbers; with the correct reading both conditions are imposed
for a loop and the values become 1, 2, 3, 5, 7, 11, matching the source's g = 1 case.

## 7. Replay

```
cd .
PY=python3
$PY -I kac.py                      # Kac polynomial tests (Dynkin, Jordan)
$PY -I compare.py jordan           # one quiver; names in compare.py QUIVERS; optional box e.g. '[4,4]'
$PY -I check_forests.py            # Theorem A on 40 random quivers
$PY -I check_deg3.py               # Theorems B, C, D on a grid
$PY -I hua_symbolic.py             # symbolic A_n(1), |n| <= 3
$PY -I make_table.py jordan        # tables from logs/
```
Largest single runs: kronecker/cyclic2 degree (4,4) (6144 orbit sums) about 6 minutes, Jordan n = 8 about 4 minutes; all under 2 GB.
logs/superseded_*.log.txt are earlier runs on smaller boxes, contained in the *_ext logs.

## 8. Handoff

* Goal: prove or refute Neguţ's Conjecture 4.5 (χ_{B_0} = Exp[A_Q(1,z)]) for new quivers; produce exact evidence.
* Assumptions: B_0|n read as in the source (wheel conditions (2.4) from the PDF image, growth conditions (3.6) with
  m = 0, total degree 0); generic q, t_e (one t_e per edge, distinct).
* Ranges beyond the source's own check (g ≤ 3 loops up to n = 5; two vertices, d ≤ 4 edges, up to (3,3)):
  Jordan to n = 8, 2-loop to n = 6, A_2 / Kronecker / 2-cycle / loop+arrow to (4,4), plus 3-vertex quivers.
* Result: no counterexample in 279 graded pieces over 16 quivers (including all quivers named in the task and the
  source's own test ranges, extended). Proved: for all quivers, all degrees with |n| ≤ 3 and all multiplicity-free
  degrees (dim = number of forests); disjoint-union and opposite-quiver reductions.
* Failed attempt: text-layer reading of (2.4) (see §6).
* Evidence: logs/*.log (compare.py tables, check_forests.log, check_deg3.log, hua_symbolic.log, kac_tests.log).
* Replay command: see §7.
* Next test: (1) degree 2e_i + e_j + e_k and 4e_i in general (the wheel conditions become polynomial identities in
  one free variable); (2) close GAP 1 by an exact computation over Q(q,t) for small bases (Singular), or by
  exhibiting shuffle products spanning B_0; (3) larger boxes: 2-loop n = 7, 3-loop n = 6 (about 2.4·10^4 basis
  elements; needs a sparse elimination).
