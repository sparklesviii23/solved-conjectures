# B-BC-2: Conjecture 3.16 (1), (2) of Bordianu–Cimpoeaş (arXiv:2411.10844), for every n ≥ 3

Date 2026-12-23, updated 2026-12-24 (part (1) for n > 10⁵, §4). Not peer reviewed.

I_n and J_n are the edge ideals of the path P_n and the cycle C_n in S = K[x_1, …, x_n]. Write h_X(n) = hdepth(X_n).

## Result

| claim | statement | status |
|---|---|---|
| (2) | for every n ≥ 3: h_I(n) − h_J(n) ∈ {0, 1} | **proved for all n ≥ 3**: exact for 3 ≤ n ≤ 10⁵ (§2), explicit asymptotics for n ≥ 10⁵ (§3) |
| (1) | for every n ≥ 3: h_{S/I}(n) − h_{S/J}(n) ∈ {0, 1} | **proved for all n ≥ 3**: exact for 3 ≤ n ≤ 10⁵ (§2), explicit asymptotics for n > 10⁵ (`proof_part1_all_n.md`, Theorem B; §4) |

Compared with proof_12.md:
- the exact range grows from n ≤ 3019 to n ≤ 10⁵;
- the threshold for (2) is now explicit (10⁵), so (2) has no exceptional n.

For (1), Lemma 1 below reduces n > 10⁵ to three one-sided statements with large margins. They are proved for every
n ≥ 10⁵ in `proof_part1_all_n.md` (Theorem B), so (1) also has no exceptional n.

## 0. Notation and exact identities

β^q_k(M) = Σ_{j≤k} (−1)^{k−j} C(q−j, k−j) α_j(M), where α_j(M) counts the squarefree monomials of degree j in M. Then
hdepth(M) = max{q ≤ n : β^q_k(M) ≥ 0 for 0 ≤ k ≤ q}.

Since β^{q−1}_k = Σ_{i≤k} β^q_i, the feasible q form an initial segment (downward closure). So one negative β^q_k shows
hdepth ≤ q − 1.

Let P_n(t) = Σ_j i_j(P_n) t^j (1−t)^{n−j} be the B-polynomial of S/I_n (B-BC-1/numerics.md), and Q_n that of S/J_n.
For all integers n, q put V_{n,q}(t) = (1−t)^{q−n} P_n(t), a formal power series. Then β^q_k(S/I_n) = [t^k] V_{n,q} for k ≤ q.

* (R) P_n = (1−t)P_{n−1} + t(1−t)P_{n−2} (n ≥ 2, P_0 = P_1 = 1). Hence V_{n,q} = V_{n−1,q} + t V_{n−2,q−1}.
* (C′) Q_n = (1−t)P_{n−1} + t(1−t)² P_{n−3} (n ≥ 3).
* (C) Q_n = P_n − t²(1−t)² P_{n−4} (n ≥ 4). Hence β^q_k(S/J_n) = V_{n,q}[k] − V_{n−4,q−2}[k−2].
* (F) P_{n−1} = P_n + t²(1−t) P_{n−3} (n ≥ 3).
* (Id) The B-polynomial of an ideal is 1 minus that of its quotient. Hence, with m = n − q,
  - β^q_k(I_n) = C(m+k−1,k) − V_{n,q}[k];
  - β^q_k(J_n) = C(m+k−1,k) − V_{n,q}[k] + V_{n−4,q−2}[k−2].
* (L) V_{n,q+1} = (1−t) V_{n,q}.

Where these come from:
- (R) and (C′) are in B-BC-1/numerics.md.
- (C) follows from (C′) and (R) for P_{n−2}. It is the identity β^q_k(J_n) − β^q_k(I_n) = β^{q−2}_{k−2}(S′/I_{n−4}) of proof.md §5.
- (F) follows from (R) at n and at n − 1.

## 1. The structural route

Multiply (C′), (F) and (C) by (1−t)^{q−n}. For all q and k (a β with a negative index is 0):

    (S1)  β^q_k(S/J_n)       = β^q_k(S/I_{n−1}) + β^{q−1}_{k−1}(S/I_{n−3}),
    (S2)  β^{q−1}_k(S/I_{n−1}) = β^q_k(S/I_n)     + β^{q−2}_{k−2}(S/I_{n−3}),
    (S3)  β^q_k(S/I_n)       = β^q_k(S/J_n)     + β^{q−2}_{k−2}(S/I_{n−4}).

Write A(n) = h_{S/I}(n) and A′(n) = h_{S/J}(n). When both terms on the right are nonnegative, so is the left side. This gives

    A′(n) ≥ min(A(n−1), A(n−3)+1),
    A(n−1) ≥ min(A(n), A(n−3)+2) − 1,
    A(n) ≥ min(A′(n), A(n−4)+2).

**Lemma 1 (reduction for the quotients).** Let n ≥ 7. Suppose

- (G2) A(n) ≤ A(n−3) + 2, and
- (G3) A′(n) ≤ A(n−4) + 2.

Then A(n) − A′(n) ∈ {0, 1}.

*Proof.*
1. (S2) with q = A(n), together with (G2), gives A(n−1) ≥ A(n) − 1.
2. (S1) then gives A′(n) ≥ min(A(n) − 1, A(n−3) + 1) ≥ A(n) − 1, using (G2) again.
3. (S3) and (G3) give A(n) ≥ min(A′(n), A(n−4) + 2) = A′(n). ∎

(G2) and (G3) hold for every 7 ≤ n ≤ 10⁵ by the exact data.

Asymptotically, put a(n) := ⌊c0^Q n + c1^{S/I} − η⌋. Then (G2) and (G3) follow from three statements:
- (QP) β^{a(n)}(S/I_n) ≥ 0;
- (QN1) β^{a(n−3)+3}(S/I_n) has a negative entry;
- (QN2) β^{a(n−4)+3}(S/J_n) has a negative entry.

The margins in q − c0 n − c1 are η, 2 − 3c0 − η = 0.685 − η and 2 − 4c0 + δ_Q − η = 0.606 − η. With η = 0.3 every margin is ≥ 0.3, against
0.002 in proof_quot.md. This is the gain of the structural route.

**Why the structural route alone does not remove the threshold.** Each positive decomposition into terms t^a (1−t)^e B_{n′}
transfers feasibility from level q′ at n′ to level q′ + (n − n′) − e at n. So such identities prove upper bounds on growth
only when they are combined with one negative coefficient at n. They prove lower bounds only up to the growth that
the decomposition encodes.

For the ideals the analogue is h_J(n) ≥ min(h_I(n−1), h_I(n−3)+1), from (C′) and (Id). It implies h_J ≥ h_I − 1 only when
h_I(n) − h_I(n−3) ≤ 2. That fails for a positive proportion of n (about 35% in the data), because h_I grows at rate
c0 = 0.78424… > 2/3.

So every n needs a certificate that all coefficients are nonnegative, and one that some coefficient is negative. The exact
computation (§2) and the explicit asymptotics (§3) supply them.

## 2. Exact computation for 3 ≤ n ≤ 10⁵

`hd_chain2.c` (C with GMP) propagates V_{n,q} in n by (R).
- It keeps every coefficient 0 ≤ k ≤ K_G, with a global bound K_G = ⌊0.78425·N⌋ + 16 (ideals) or ⌊0.43820·N⌋ + 16
  (quotients). So no truncation occurs: coefficient k at step n depends only on coefficients ≤ k at steps n−1 and n−2.
- Other levels come from (L): finite differences go up a level, partial sums go down.
- For every n it finds the exact hdepth of all four modules. It tests consecutive levels with (C) and (Id) until one level
  passes and the next fails.

Each sign it needs is a signed integer combination of at most 16 stored integers, with coefficients |c| ≤ 8. It is decided
in one of three ways:
1. For the ideals, by a limb-count test. Suppose C(m′+k−1,k) has at least two more 64-bit limbs than every V-term. Since
   (M/(M+k))^j ≥ 2⁻⁸ when M/(M+k) ≥ 1/4 and j ≤ 4, the coefficient is then positive.
2. In double precision with a rigorous error bound. Each integer is read as d·2^e by `mpz_get_d_2exp` (truncation, relative
   error < 2⁻⁵²). Let A be the sum of the absolute values of the terms; the error of the sum is < A·2⁻⁴⁷. The sign is accepted
   only when |S| > A·2⁻⁴⁶ + U, where U bounds the terms dropped by underflow.
3. Otherwise exactly, in GMP.

Checks:
* `hd_chain.c` is the same propagation with every coefficient computed exactly (no shortcuts). For n ≤ 12000 its output equals
  that of `hd_chain2.c` for all four modules (the replay checks n ≤ 6000; the ideal run to 12000 was repeated in
  check_all_n/) (hI, hJ, hSI, hSJ and the first failing k).
* For 5 ≤ n ≤ 3019, all 8 fields agree with B-BC-1's independent big-integer data (`compare_chain.py`: 24120 fields,
  0 mismatches). n = 3, 4 are in that data.

**Result** (`data/high_1e5.jsonl`, `data/low_1e5.jsonl`). For every 3 ≤ n ≤ 10⁵:
- h_I − h_J ∈ {0, 1}: the difference is 0 for 84522 n and 1 for 15474 n (5 ≤ n ≤ 10⁵);
- h_{S/I} − h_{S/J} ∈ {0, 1}: 0 for 64151 n and 1 for 35845 n;
- (G2) and (G3) hold.

Run times on one core each: 78 min (ideals) and 48 min (quotients).

## 3. The ideals for n ≥ 10⁵: proof of (2)

The set-up is that of B-BC-3/proof_H.md:
- c = q/n, κ = k/n, m = n − q;
- γ^X_k = C(m+k−1,k) − β^q_k(X_n) = [t^k] p^X(t), with p^X(t) t^{−k} = e^{nφ(t)} A_X(t)(1 ∓ ρ^N);
- real roots, so the concavity Lemma 3 applies;
- the tangency point (c0, κ*), F_c, c1^I = −0.941306502…, c1^J = −1.095934290…, δ_I = 0.154627788…,
  θ_I = 0.267642277….

The enclosures are recomputed by `asym/krawczyk.py`, a copy of B-BC-3's. Its output `asym/krawczyk_ideal.txt` is identical
to B-BC-3's file.

Put y_n = c0 n + c1^I, q1 = ⌊y_n − 0.06⌋ and q2 = ⌊y_n − δ_I − 0.40⌋. For every n ≥ 10⁵:

- (P_I) β^{q1}_k(I_n) ≥ 0 for all 0 ≤ k ≤ q1;
- (N_J) β^{q1+1}_k(J_n) < 0 for some k;
- (P_J) β^{q2}_k(J_n) ≥ 0 for all 0 ≤ k ≤ q2;
- (N_I) β^{q2+2}_k(I_n) < 0 for some k.

By downward closure these give h_J ≤ q1 ≤ h_I and h_I ≤ q2 + 1 ≤ h_J + 1. So h_I − h_J ∈ {0, 1}.

In all four cases x := q − c0 n satisfies |x| ≤ 2.50, so |c − c0| ≤ 3·10⁻⁵. The margins are:
- (P_I): x − c1^I ≤ −0.06;
- (N_J): x − c1^J > δ_I − 0.06 > 0.0946;
- (P_J): x − c1^J ≤ −0.40;
- (N_I): x − c1^I > 1 − δ_I − 0.40 > 0.445.

### 3.1 Positivity for all k

The regions are those of proof_H.md §3, and every constant is now explicit for n ≥ 10⁵. k = 0, 1 give β = 0.

| region | k | certificate (folder `asym/`) |
|---|---|---|
| R1 | 2 ≤ k ≤ 0.2√n | `r1x_ideal.py`: the ratios of the alternating sums are ≤ 0.3386 (path) and ≤ 0.6763 (cycle correction), exact rationals |
| R2 | 0.2√n < k ≤ 0.006n | `r2_cert.py` (B-BC-3's, explicit for n ≥ 10⁵): log(γ_k/C) ≤ −0.3639 |
| R3 | κ ≥ 0.006, \|κ − κ*\| ≥ 0.03 | `r3_cert.py` (boxes) and `r3x_ideal.py`, which makes explicit every O(1) term of proof_H.md R3 (log\|B(t₁)\|, the cross term 2\|X\|\|b′\|/μ̃, b′²/(nμ̃), amp₀, ½log(2πn), Robbins): log(\|γ_k\|/C) ≤ −43.3 at n = 10⁵, and the bound decreases in n |
| R4 | \|κ − κ*\| ≤ 0.0301 | `r4x_ideal.py`: Lemma 5x and the envelope bound |

**Lemma 5x (explicit local lemma).** Let n ≥ 10⁵, |q/n − c0| ≤ 3·10⁻⁵ and |k/n − κ*| ≤ 0.0301. Then

    |γ^X_k − 2 Re Z^X_k| ≤ 2 ε_X |Z^X_k|,   ε_I = 0.02602,  ε_J = 0.02188.

Here Z^X_k = (2π)⁻¹ e^{nφ(t_c)} B(t_c) √(2π/(n a)), B = A_X(1 ∓ ρ^N) and a = t_c F′(t_c), with Re a > 0.

*Proof.* Use Cauchy's formula on |t| = |t_c|, and put ψ(θ) = φ(|t_c| e^{iθ}). Then ψ′ = iF, ψ″ = −tF′ and ψ‴ = −it(F′ + tF″).

On each arc |θ ∓ θ_c| ≤ τ = 0.15, define:
- M3 = max|ψ‴|;
- α = min Re(tF′), so that Re(ψ(θ_c+s) − ψ(θ_c)) ≤ −αs²/2 by Taylor's formula with integral remainder;
- M1 = max|dB/dθ|.

Use |e^x − e^y| ≤ |x − y| max(|e^x|, |e^y|). The arc integral then differs from B(θ_c)√(2π/(na)) by at most

    |B| 2M3/(3nα²) + 2M1/(nα) + |B| 2e^{−nατ²/2}/(nατ).

Off the two arcs, Lemma 3 of proof_H.md gives the bound |p(t_c)r^{−k}| exp(|f′(c₁)|ν/2 − M_qν²/4). It uses concavity of
f(cos θ) = log|p|², with −f″ ≥ M_q ≥ n(c − 0.501)·4r²/(1+r)⁴. Here:
- f′(c₁) = 2∂_c log|B|, because the n-part vanishes at the saddle;
- ν = min|cos θ − cos θ_c| over the complement of the arcs;
- the condition M_q ν ≥ |f′| is checked.

`r4x_ideal.py` uses mpmath interval arithmetic:
- it encloses t_c on 400 κ-boxes (parametric Krawczyk, c ∈ [c0 ± 3·10⁻⁵]);
- it bounds α, M3, M1, |A_X|, |ρ| and |ρ′| on 16 sub-arc boxes per arc.

It certifies α > 0 and |ρ| ≤ 0.491 on the arcs, and the principal square root is analytic there. At n = 10⁵:
- the arc errors are ≤ 0.02602 (I) and ≤ 0.02188 (J);
- the off-arc error is ≤ 6.5·10⁻¹¹;
- the ρ^N terms are ≤ 10⁻³⁰⁸⁰⁰.

Every error term is non-increasing in n ≥ 10⁵, for these reasons: the off-arc term has negative n-derivative,
which needs 1/(2n) < M_qν²/(4n) and is asserted in `r4x_ideal.py`; in R3 the exponential rate satisfies
rate + 1/(2n) < 0, asserted in `r3x_ideal.py`; every other term is of the form C/n, C·n^{−1/2} or N|ρ|^{N−1} with
|ρ| ≤ 0.491. The last arithmetic step of `r4x_ideal.py` (combining the bounds into the four margins) uses 30-digit
floats; `check_all_n/r4x_iv.py` repeats it in outward-rounded interval arithmetic with the same margins. ∎

**Envelope.** log(2|Z_k|/C(m+k−1,k)) = nG + L_X + log|1 ∓ ρ^N(t_c)| − θ_S. Here:
- G = Re φ(t_c) − h₀ is the saddle gap;
- L_X = log(2|A_X(t_c)|/(√|a| amp₀));
- θ_S is the Robbins term, −1/(12m) − 1/(12k) < θ_S < 1/(12(m+k)).

At the tangency point G = G_κ = 0, G_c = F_c and L_X = −F_c c1^X. These are exact; they are the definitions of (c0, κ*) and
c1^X.

On the R4 region the script certifies:
- G_κκ ∈ [−1.9358, −1.0288], |G_cκ| ≤ 3.658, |G_cc| ≤ 2.587;
- |∂_κ L_X| ≤ 2.74 and |∂_c L_X| ≤ 1.11;
- |ρ(t_c)| ≤ 0.452.

Taylor's formula in c, then in κ, gives the bounds below, with every o(1) term written out (`env_up` and `env_dn`, which are
O(1/n)):

    log(2|Z_k|/C) ≤ F_c(x − c1^X) + (3.658·3 + L_κ)²/(4·0.5144·n) + 2.587·9/(2n) + 3 L_c/n + ρ^n + 0.84/n,
    log(2|Z_k|/C) ≥ F_c(x − c1^X) − [3.658·3·L + 1.936·L²/2 + 2.587·9/2 + L_κ L + 3L_c]/n − 2ρ^n − 1/(4.8 n)   (|κ − κ*| ≤ L/n).

With Lemma 5x, in R4:
- (P_I): log(γ_k/C) ≤ −0.0281;
- (P_J): log(γ_k/C) ≤ −0.342.

### 3.2 One negative coefficient

Take k = ⌊κ* n⌋ + j with 0 ≤ j < 16. The 16 points {jθ_I mod 1} leave no gap longer than g = 0.070570. This is certified from
the 40-digit enclosure of θ_I, with the ordering certified.

Put ψ_k = arg Z_k. This is a continuous function of κ along the saddle branch, and by the envelope identity
∂_κ φ(t_c(κ); κ) = −log t_c,

    |ψ_{k0+j} − ψ_{k0} + 2πθ_I j| ≤ j (A_κ(j+1) + 3A_c + D)/n.

Here A_κ = 1.388 and A_c = 1.194 bound |∂ arg t_c|, and D bounds |∂_κ(arg B − ½ arg a)| (0.906 for I, 0.494 for J). So some
j < 16 has cos ψ_k ≥ cos(πg + 15(16A_κ + 3A_c + D)/n). For that k,

    γ_k ≥ 2|Z_k|(cos ψ_k − ε_X) > C(m+k−1,k).

The certified log-margins are 0.0332 for (N_J) and 0.349 for (N_I).

**Theorem A.** For every n ≥ 3, hdepth(I_n) − hdepth(J_n) ∈ {0, 1}.

*Proof.* For 3 ≤ n ≤ 10⁵ this is §2. For n ≥ 10⁵ it follows from (P_I), (N_J), (P_J) and (N_I), by §3.1 and §3.2. ∎

## 4. The quotients: part (1)

Part (1) holds for every n ≥ 3. For 3 ≤ n ≤ 10⁵ it is exact (§2). For n > 10⁵ it is Theorem B of
`proof_part1_all_n.md`: Lemma 1 (§4.2) fed by explicit interval certificates of (QP), (QN1) and (QN2) for every n ≥ 10⁵
(`asym/qp_cert.py`, `asym/qn_cert.py`, `asym/qr2x_cert.py`, `asym/edge_check.py`; replay `sh asym/verify_part1.sh`).
That proof was.md`), and the fixes are applied. It does not
use B-BC-3 Theorem Q. §4.1–§4.3 below record the earlier state of this section and are kept for reference.

### 4.1 Proved

* Exact, for 3 ≤ n ≤ 10⁵ (§2).
* For n > 10⁵: `proof_part1_all_n.md` Theorem B (see above).
* Independently, for n ≥ N_Q, by B-BC-3/proof_quot.md Theorem Q together with proof_12.md. The coordinating job reports that the R4 sweep of
  B-BC-3 is now complete: 4016 boxes, coverage checked. Theorem Q is therefore unconditional. N_Q exists but is not explicit:
  - Lemma Q5 uses compactness;
  - the certificates assume n ≥ 10⁸ (R3, R4);
  - the worst off-arc margin recorded in B-BC-3/qcert_R3.log is −1.5·10⁻⁹, so a numerical N_Q obtained from those
    certificates would be far larger than 10⁸.

### 4.2 Reduction (Lemma 1)

For n ≥ 10⁵ + 4 it suffices to prove (QP), (QN1) and (QN2) of §1 with η = 0.3. In all three statements |q − c0^Q n| ≤ 2.

### 4.3 Earlier partial certificate for n ≥ 10⁵ (superseded by `proof_part1_all_n.md`)

* Small k: `asym/qr2x_cert.py` is B-BC-3's qr2_cert.py rerun with N = 10⁵ and c ∈ [c0^Q ± 3·10⁻⁵]. It proves positivity of
  β^q_k(S/I_n) and β^q_k(S/J_n) for k ≤ 0.02n and every n ≥ 10⁵ (R1 and Lemma Q3; smallest log-margin 0.441).
* κ ≥ 0.02 was not done in this earlier version; it is now `asym/qp_cert.py` and `asym/qn_cert.py` of
  `proof_part1_all_n.md`. `asym/qx_cert.py` is an incomplete development version of the two-saddle certificate. It makes the
  Laplace constants explicit on the main arc and the pair arcs, and replaces the (n+2) factor of proof_quot.md (1.2) by
  W = 2|Λ_d|²/(|1−t|^{3/2}|1+3t|^{1/2}). It passed on κ ∈ [0.02, 0.028] (90 boxes, ε ≤ 0.009). It was not completed, for
  three reasons:
  - The true constants are good. A floating-point evaluation along R4 gives relative Laplace errors of about 0.02–0.04 at
    n = 10⁵ on the main arc and about 0.07 on the pair arc. The rest margins are ≥ 1.8·10⁻⁴ with a suitable arc choice.
  - The interval enclosures overestimate these constants by factors of 3–10 when |c − c0| ≤ 2·10⁻⁵, κ-boxes have width
    5·10⁻⁵, and 192–384 sub-arcs are used. Specifically: a_r = t_rF′(t_r) is enclosed in [0.36, 0.90], against 0.634; the
    Hessian of G gets the wrong sign; and |∂_c L| ≤ 3·10³. So positivity at the R3/R4 boundary and the Taylor envelope fail.
  - The finer subdivision this would need (c split into about 8 pieces, κ-width about 2·10⁻⁵) means roughly 2·10⁴ boxes at
    several seconds each, beyond this run.

  Neither script is used in any proof above.

**No remaining gap for (1).** The range 10⁵ < n < N_Q that was open here is closed by `proof_part1_all_n.md`, which proves
the explicit (QP), (QN1), (QN2) for κ ≥ 0.02 at every n ≥ 10⁵ in σ-coordinates (which removed the enclosure problems
listed above).

## 5. Replay

```
PY=python3
cd .
PY=$PY sh verify_all_n.sh          # certificates for n >= 1e5 and checks of the stored exact data (~2 min)
PY=$PY sh verify_all_n.sh part1    # also part (1) for n > 1e5: runs asym/verify_part1.sh (~6 min more)
PY=$PY sh verify_all_n.sh full     # part1, and also recomputes the exact data for n <= 1e5 (~80 + 50 min, one core each)
```

Files:
- exact data: `hd_chain2.c`, `hd_chain.c`, `compare_chain.py`, `data/{high,low}_1e5.{jsonl,log}`;
- ideal certificates, in `asym/`: `krawczyk.py`, `saddle.py`, `tlib.py`, `r1x_ideal.py`, `r2_cert.py`, `r3_cert.py`, `r3x_ideal.py`,
  `r4x_ideal.py`, with logs `r3x_ideal.log` and `r4x_ideal.log`;
- quotient certificates (part (1), `proof_part1_all_n.md`): `asym/qxlib.py`, `asym/qconst.py`, `asym/qr2x_cert.py`,
  `asym/qp_cert.py`, `asym/qn_cert.py`, `asym/edge_check.py`, run by `asym/verify_part1.sh`;
- incomplete and unused: `asym/qx_cert.py`, `asym/final_q.py`.

## 6. Dependencies and caveats

* Reused from B-BC-3 without change, and recomputed here:
  - the t-form and Binet identities (checked by `tform_check.py` for n ≤ 30);
  - real-rootedness and Lemma 3 (concavity on circles);
  - the R1, R2 arguments and Lemma Q3;
  - the Krawczyk enclosures of the tangency point.
* Standard facts used:
  - correctness of mpmath interval arithmetic and of GMP;
  - IEEE-754 double arithmetic (round to nearest) for the sign test in `hd_chain2.c`, cross-checked against the fully exact
    `hd_chain.c` up to n = 12000;
  - Robbins' Stirling bounds;
  - Cauchy's formula;
  - the three-gap ordering.
* `r1x_ideal.py` uses the decimal 0.78424081782171761 > c0 as an upper bound for c0.
* Not peer reviewed. The explicit certificates for part (2) (r1x, r3x, r4x, the exact computation and the junction at
  n = 10⁵) were.md (all steps upheld; the fixes are
  applied here). The second check also recomputed h(I_n), h(J_n) with independent exact code at 211 values of n up to 10⁵.
  The part (1) certificates of `proof_part1_all_n.md` were also
  check_part1/report.md (all steps upheld; the fixes are applied).
