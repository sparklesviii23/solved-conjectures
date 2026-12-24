# B-BC-2, Conjecture 3.16(1) of Bordianu–Cimpoeaş for every n ≥ 3

Date 2026-12-24. Not peer reviewed. Checked once by an independent second check (`check_part1/report.md`: every step upheld);
the fixes it asked for are applied here and the replay was rerun (§7).

S = K[x_1, …, x_n]; I_n and J_n are the edge ideals of the path P_n and the cycle C_n. Write A(n) = hdepth(S/I_n) and
A′(n) = hdepth(S/J_n). Notation and the exact identities are those of `proof_all_n.md` §0–§1 (not modified here).

## Result

**Theorem B.** For every n ≥ 3, A(n) − A′(n) ∈ {0, 1}.

Quantifiers: one statement per integer n ≥ 3, no exceptions and no unspecified threshold.

- 3 ≤ n ≤ 10⁵: exact computation, `proof_all_n.md` §2 (`data/low_1e5.jsonl`).
- n > 10⁵: Lemma 1 of `proof_all_n.md` §1, fed by three explicit asymptotic statements (QP), (QN1), (QN2). Each is proved
  here for **every** n ≥ 10⁵ by an interval-arithmetic certificate whose error terms are explicit and nonincreasing in n.

The proof for n > 10⁵ does not use B-BC-3 Theorem Q. It uses the threshold-free part of B-BC-3: the t-form, real-rootedness
and the small-k argument (R1, R2, Lemma Q3). So the gap 10⁵ < n < N_Q of `proof_all_n.md` §4 is closed.

## 0. Constants

`asym/qconst.py` runs a 5-dimensional Krawczyk test in the t-plane. The unknowns are (Re t_c, Im t_c, c, κ, r), and the
equations are

    F(t_c) = 0 (two real equations),   F(r) = 0,   log|t_c| = log r,   Re φ(t_c) = φ(r).

F and φ are as in §2. The test isolates a unique solution in a box of radius 10⁻³⁰. Its c- and κ-components **define** c0 and
κ*. Derived quantities:

- F_c = log|1−t_c| − log(1−t_r);
- c1^X = −L_X/F_c, where L_X = log(2|A_X(t_c)|/√|a_c|) − log(A_X(t_r)/√a_r), a = tF′(t), A_{S/I} = A_I and A_{S/J} = 1;
- θ_Q = arg(t_c)/2π.

These are the definitions of `proof_quot.md`. The enclosures overlap the w-plane enclosures of B-BC-3/qlib.py; this is
asserted.

    c0  = 0.43819867610170906390709274850161…     κ* = 0.16473084926345461974241051366959…
    t_r = 0.84961573796846843659996566595…        t_c = 0.63451667001602390932… + 0.56500928990192846546… i
    F_c = 1.49842411331482793525157387197…
    c1^{S/I} = −0.63649498391646594070724620678…   c1^{S/J} = −0.99485445565710793604706627698…
    θ_Q = 0.11578795548691420858649274489…        a_c = 0.08781… − 0.09403… i,   a_r = 0.63416…

## 1. Reduction

Put η = 0.3 and a(m) := ⌊c0 m + c1^{S/I} − η⌋. The three statements are:

- **(QP)** For every n ≥ 10⁵ and q = a(n): β^q_k(S/I_n) ≥ 0 for all 0 ≤ k ≤ q. Hence A(n) ≥ a(n).
- **(QN1)** For every n ≥ 10⁵ and q = a(n−3) + 3: β^q_k(S/I_n) < 0 for some k ∈ [⌊κ*n⌋, ⌊κ*n⌋ + 8]. Hence
  A(n) ≤ a(n−3) + 2, by downward closure.
- **(QN2)** For every n ≥ 10⁵ and q = a(n−4) + 3: β^q_k(S/J_n) < 0 for some k ∈ [⌊κ*n⌋, ⌊κ*n⌋ + 8]. Hence
  A′(n) ≤ a(n−4) + 2.

In each case x := q − c0 n lies in a fixed interval. The bounds below use the enclosures of c0 and c1^{S/I}:

| statement | x ∈ | margin in x − c1^X |
|---|---|---|
| (QP) | (c1^{S/I} − 1.3, c1^{S/I} − 0.3] ⊂ (−1.9365, −0.9364] | x − c1^{S/I} ≤ −0.3 |
| (QN1) | (c1^{S/I} + 2 − 3c0 − 0.3, c1^{S/I} + 3 − 3c0 − 0.3] ⊂ (−0.2511, 0.7490] | x − c1^{S/I} > 0.385 |
| (QN2) | (c1^{S/I} + 2 − 4c0 − 0.3, c1^{S/I} + 3 − 4c0 − 0.3] ⊂ (−0.6893, 0.3108] | x − c1^{S/J} > 0.305 |

**Derivation of (G2), (G3).** Let n > 10⁵.

(G2) says A(n) ≤ A(n−3) + 2. It follows from A(n) ≤ a(n−3) + 2 (QN1) and a(n−3) ≤ A(n−3). For n − 3 ≥ 10⁵ the latter is
(QP). For n − 3 ∈ {99998, 99999, 100000} it is read off the exact data.

(G3) says A′(n) ≤ A(n−4) + 2. It follows in the same way from (QN2) and a(n−4) ≤ A(n−4), using the data for n − 4 ≥ 99997.

`asym/edge_check.py` checks A(m) ≥ a(m) for 99997 ≤ m ≤ 10⁵, with the floors certified unambiguous. Lemma 1 of
`proof_all_n.md` then gives A(n) − A′(n) ∈ {0, 1}.

Consistency check, not used in the proof: on the exact data, (QP), (QN1) and (QN2) as inequalities between A, A′ and a hold
for every 1000 ≤ n ≤ 10⁵ (`edge_check.py`: 0 failures).

## 2. Set-up

Recall the following.
- β^q_k(S/I_n) = [t^k] V(t), with V = (1−t)^{q−n} P_n and P_n = (Λ+^N − Λ−^N)/((1−t)s), where N = n + 2,
  s = √((1−t)(1+3t)) and Λ± = ((1−t) ± s)/2.
- For the cycle, Q_n = Λ+^n + Λ−^n.
- c = q/n, κ = k/n, φ = log Λ+ − (1−c) log(1−t) − κ log t, and F = tφ′ = T0 + (1−c)T1 − κ.

**σ-coordinates.** All certificates evaluate in σ = √((1+3t)/(1−t)) (principal branch, Re σ ≥ 0). In these coordinates:
- t = (σ²−1)/(σ²+3), 1 − t = 4/(σ²+3), s = (1−t)σ, Λ± = (1−t)(1±σ)/2;
- ρ = Λ−/Λ+ = (1−σ)/(1+σ) and A_I = (1+σ)²/(4σ);
- T0 + (1−c)T1 = ((1−2c)σ² − σ + 3 + 2c − 3/σ)/8;
- t d/dt = m(σ) d/dσ, with m = (σ³ + 2σ − 3/σ)/8.

So a = tF′ = m·((2−4c)σ − 1 + 3/σ²)/8, and t(F′ + tF″) = m·da/dσ. These are rational in σ. The identity
P_n = (1−t)^n((1+σ)^N − (1−σ)^N)/(2^N σ) is even in σ, so it does not depend on the branch. `check_part1/sigma_check.py`
(run first by `verify_part1.sh`) checks the σ-formulas of `qxlib.py` against the t-plane formulas by numerical
differentiation at 200 random points with Re σ > 0 (agreement to 10⁻⁴⁰), and the Binet forms of P_n and Q_n against the
path and cycle polynomials for n = 7 and 30.

Where Re σ > 0, max(|Λ+|, |Λ−|) = |Λ+| and |ρ| < 1. On a circle |t| = r, for all θ:

    |V(t) t^{−k}| ≤ e^{nφ(r)} e^{n D(r,θ;c)} W,
    D(r,θ;c) = log M(re^{iθ}) − log Λ(r) − (1−c)(log|1−t| − log(1−r)),                              (2.1)

Here M = max|Λ±| is in branch-free form (`proof_quot.md` (1.2)) and W = M²(1 + ρ_min^N)/(|1−t|^{3/2}|1+3t|^{1/2}). Near
t = −1/3 the bound W = (n+2)M/|1−t| is used instead. For the cycle, W = 1 + ρ_min^n. The term κ log|t| cancels, so **D does
not depend on κ**. Also ∂_c D = log|1−t| − log(1−r) =: E ≥ 0.

## 3. (QP): positivity

**Small k.** For k ≤ 0.02n this is `asym/qr2x_cert.py`: R1 and Lemma Q3 of `proof_quot.md`, rerun with N2 = 10⁵ and
c ∈ [c0 ± 3·10⁻⁵]. The smallest log-margin is 0.441.

For n > 10⁵, R1 needs the three bounds ρ_0, ρ_s and T_0′/T_0 to be nonincreasing in n. For ρ_0 = (cn+1)k²/(m(m−k)), with
k = 0.8√n and m = (1−c)n − 3, this holds because:
- the numerator of ρ_0 = 0.64(c + 1/n)/((1−c−3/n)² − 0.8 n^{−1/2}(1−c−3/n)) decreases in n;
- its denominator increases.

The other two bounds behave in the same way.

R2 is uniform in n ≥ 10⁵, for two reasons. First, in the root-sum coefficients of `qr2x_cert.py` (X, b_lo, b_hi, c3 and
a/n), the quantity inv = 1/N2 = 10⁻⁵ enters only with favourable signs: each coefficient bound stays valid when 1/N2 is
replaced by 1/n ≤ 1/N2. Second, s_min = 0.8√n/(…) grows with n, so the range of s = rn checked at N2 contains the range
needed at every n ≥ N2. The script covers r ∈ (0, 0.045], down to r → 0 (for large n, r ≈ k/n is arbitrarily small),
and σ = s^{−1/3} down to 10⁻⁴, with the tail s ≥ 10¹² handled by its monotonicity argument.

**κ ≥ 0.02: `asym/qp_cert.py`.** Since q = a(n) and x < 0, we have c < c0, and the parameter set is c ∈ [c0 + x_lo/10⁵, c0].
The contour is the circle |t| = r, where r is a real saddle: F(r; c, κ) = 0.

The certificate is parametrised by r instead of κ. Write κ(r, c) = T0(r) + (1−c)T1(r). The script checks
κ(0.0355, c) ≤ 0.01828 < 0.02 and κ(0.9425, c) ≥ 0.4471 > c for all c in the range. Hence every κ ∈ [0.02, c] has a root r
of F in [0.0355, 0.9425], by continuity. Uniqueness is not needed; a_r = rF′(r) > 0 is certified on every box. The interval
[0.0355, 0.9425] is covered by 181 r-boxes; the widest is 0.00988 (from the 0.01 grid on r ≤ 0.826) and the narrowest
0.001. On each box:

**(P1) Main arc |θ| ≤ θ0, explicit Laplace.** Let ψ(θ) = φ(re^{iθ}), so that ψ′(0) = 0 and ψ″(0) = −a_r. Bounds:
- M3 ≥ |ψ‴| = |m da/dσ| on the arc;
- M1 ≥ |dB/dθ|, where B = A_I(1 − ρ^N);
- α = min(a_r, max(min Re a, a_r − M3 θ0/3)), so that Re(ψ(θ) − ψ(0)) ≤ −αθ²/2;
- max |ρ| < 0.91 on the arc (asserted; a θ0 for which it fails is not used; the largest value on the arcs used is 0.9051).

Then

    Re ∫_{|θ|≤θ0} g ≥ e^{nφ(r)} B(r) √(2π/(n a_r)) (1 − ε_M),
    ε_M = √(a/(2πn)) (2M3/(3α²) + 2M1/(αB)) + √(na/(2π)) · 2e^{−naθ0²/2}/(naθ0).

The proof is as in Lemma 5x of `proof_all_n.md`: |e^x − e^y| ≤ |x−y| max(|e^x|, |e^y|), and B(r) > 0 is real. θ0 is chosen
per box from {1.2, …, 0.013}.

**(P2) Rest of the circle.** On θ-pieces of [θ0, π], adaptively bisected:

    ∫_piece |g| ≤ len · W · e^{n sup D(·; c0)} · e^{nφ(r)}.

We may use c0 because E ≥ 0 and c < c0. sup D is the minimum of a plain interval value and a mean-value form in (log r, θ),
with ∂_{log r} D = Re G(t) − G(r), ∂_θ D = −Im G(t) and G = T0 + (1−c)T1. The mean-value form is used only where Re σ > 0.
Every piece has sup D < −1/(2·10⁵), and below −3/(2·10⁵) where the (n+2) form is used. Relative to the main term the
contribution is len·W·e^{n sup D}·√(na/2π)/B, which is therefore nonincreasing in n.

**(P3) Pair arc, 0.826 ≤ r ≤ 0.876 only.** Here the circle has a second local maximum near the complex saddle, close to height
0. There are three steps.

1. *D(·; c0) ≤ 0 on U = [log 0.826, log 0.876] × [0.63, 0.83] in (u, θ) = (log r, θ).* The Hessian of D is
   [[Re a(t) − a(r), −Im a(t)], [−Im a(t), −Re a(t)]]. It is certified negative definite on 1172 sub-boxes of U, with
   λ_min(−Hess) ≥ λ_U = 0.00618, Re σ > 0.105 and |ρ| < 0.9 on U. So D(·; c0) is concave on the convex set U.

   The tangency point p* = (log t_r, arg t_c) lies in U, and by the defining equations of (c0, κ*):
   - D(p*; c0) = Re φ(t_c) − φ(t_r) = 0;
   - ∇D(p*) = (Re F(t_c) − F(t_r), −Im F(t_c)) = 0.

   Hence D(·; c0) ≤ 0 on U. This is what makes the bound uniform in n: n D(·; c) ≤ n D(·; c0) + xE ≤ 10⁵ D(·; c0) + x_hi E
   for every n ≥ 10⁵.
2. *Concave Laplace bound in θ.* r ranges over sub-intervals of width 10⁻⁴. For each, the maximiser θ* of D(r, ·; c) on
   I = [0.63, 0.83] is bracketed by sign changes of Im F. Then ∂²_θ D = −Re a(t) gives D(θ* + h) ≤ D* − β0h²/2 + γ|h|³/6,
   where:
   - β0 = min Re a over the bracket (mean-value enclosure);
   - γ ≥ |t a′(t)|.

   With W ≤ (A_B + A1|h|)(1 + 0.9^N) and τ = 0.05, the pair arc contributes, relative to the main term,

       (1+0.9^N)/B · [A_B(√(a/β0) + (2γ/(3β′²))√(a/(2πn))) + A1(2/β′)√(a/(2πn))] e^{f*}
       + W_I/B · √(na/(2π)) · 2e^{−nβ′τ²/2}/(n s1) · e^{f*},

   where β′ = β0 − γτ/3 and s1 = β0τ − γτ²/2. The second term comes from concavity on I outside |h| ≤ τ.
3. *f\* ≥ max of 10⁵D(·;c0) + x_hi E over the box.* This bound uses strong concavity: the modulus is
   μ ≥ 10⁵λ_U − |x_hi|(|t/(1−t)²| + r/(1−r)²), and the bound is the quadratic one built from the value and the gradient at
   the box centre.

The certificate requires, on every box,

    ε_M + 2·(rest) + 2·(pair) < 1.

Results (`asym/qp_cert.log`; 422561 θ-pieces; about 5 min):
- r ≤ 0.826: largest total 0.593;
- pair window: largest total 0.868, of which pair 0.834 and ε_M ≤ 0.038;
- r ≥ 0.876: largest total 0.519.

The largest sup D on any rest piece is −5.2·10⁻⁵.

**Uniformity in n.** Every term is nonincreasing in n ≥ 10⁵:
- ε_M is C n^{−1/2} plus a Gaussian tail; the N|ρ|^{N−1} part of M1 is nonincreasing for N ≥ 1/(−log|ρ|), and
  |ρ| < 0.91 is asserted on every main arc used, so it is nonincreasing for N ≥ 11;
- the rest pieces decrease because sup D < −1/(2n);
- the pair core is n-free apart from n^{−1/2} corrections, and f* is n-free by step 1;
- the side term decreases.

The certificate is run at n = 10⁵, so (QP) holds for every n ≥ 10⁵. ∎

## 4. (QN1), (QN2): one negative coefficient

`asym/qn_cert.py`. The parameter box is:
- c ∈ c0 + [min(x_lo, 0), max(x_hi, 0)]/10⁵;
- κ ∈ [κ* − 10⁻⁵, κ* + 8·10⁻⁵].

It contains (q/n, k/n) for all n ≥ 10⁵ and k = ⌊κ*n⌋ + j, 0 ≤ j ≤ 8.

Two enclosures are needed on this box:
- σ_c = σ(t_c) is enclosed by a parametric Krawczyk test in σ, where F(σ) = ((1−2c)σ² − σ + 3 + 2c − 3/σ)/8 − κ, followed by
  contraction steps;
- σ_r is enclosed by sign changes of F, with F_σ > 0 in between.

The contour is the circle |t| = R := |t_c(c, κ)|, which passes through t_c. It is split into three parts.

- *Pair arcs* |θ ∓ θ_c| ≤ τ = 0.06: the explicit complex Laplace bound of Lemma 5x. Here
  ∫_{pair+} g = Z′(1 + e), with Z′ = e^{nψ(θ_c)} B_c √(2π/(n a_c)) and |e| ≤ ε_Z. The term M1 ≥ |dB/dθ| uses
  N|ρ|^{N−1} (path, N = n+2) and n|ρ|^{n−1} (cycle). |ρ| < 0.91 is asserted on the pair arcs (the largest value is
  0.6151), so these factors are nonincreasing for n ≥ 11.
- *Main arc* |θ| ≤ θ0: a modulus bound. Re ψ(θ) − ψ(0) ≤ −α_mθ²/2, so |∫_main| ≤ e^{nφ(R)} W_m √(2π/(nα_m)).
- *Rest*: (2.1) on θ-pieces, with c in the box. D is κ-free, so only R and c enter.

**Comparison of heights.** Put D_c* = Re φ(t_c) − φ(R) = G − (φ(R) − φ(t_r)), where G is the saddle gap. At (c0, κ*) we
have G = G_κ = 0 and G_c = F_c. The second derivatives
- G_κκ = −Re(1/a_c) + 1/a_r,
- G_cκ = −Re(t_c/((1−t_c)a_c)) + t_r/((1−t_r)a_r),
- G_cc = −Re(t_c²/((1−t_c)²a_c)) + t_r²/((1−t_r)²a_r)

are bounded on the box: |G_κκ| ≤ 3.84, |G_cκ| ≤ 17.5, |G_cc| ≤ 57.3. Also φ(R) − φ(t_r) ≤ a_max G_κ²/2 with
|G_κ| ≤ (8|G_κκ| + |x||G_cκ|)/n. Together these give n D_c* ≥ F_c x − Q/n with Q ≤ 877.

So γ_k < 0 as soon as

    ε_Z + [ |main| + rest ]/(2|Z′|) < −cos ψ_k,   ψ_k = arg Z′_k.

**Phase.** At fixed (n, q), the envelope identity ∂_κ φ(t_c(κ); κ) = −log t_c gives

    |ψ_{k0+j} − ψ_{k0} + 2πθ_Q j| ≤ (A_κ j(j+1)/2 + j(A_c|x| + D))/n,

where:
- A_κ = max|Im(1/a_c)|;
- A_c = max|Im(t_c/((1−t_c)a_c))|;
- D bounds |∂_κ(arg B_c − ½ arg a_c)|.

The nine points {jθ_Q} (0 ≤ j ≤ 8) leave no gap longer than g = 0.115788. This is certified from the enclosure of θ_Q, with
the ordering certified. So some j ≤ 8 has cos ψ_{k0+j} ≤ −cos(πg + drift).

Results (`asym/qn_cert.log`):

| | ε_Z | main/(2\|Z′\|) | rest/(2\|Z′\|) | total | cos(πg + drift) | margin |
|---|---|---|---|---|---|---|
| (QN1), S/I | 0.0443 | 0.6947 | 4.6·10⁻⁵ | 0.7390 | 0.93352 | 0.194 |
| (QN2), S/J | 0.0363 | 0.7227 | 4.8·10⁻⁵ | 0.7590 | 0.93357 | 0.175 |

All terms are nonincreasing in n:
- ε_Z is C n^{−1/2} plus a Gaussian tail (the M1 factors as above);
- the main ratio is n-free, because e^{−nD_c*} ≤ e^{−F_c x_lo + Q/10⁵};
- the rest pieces have sup D < −1/(2n);
- the drift is O(1/n).

So (QN1) and (QN2) hold for every n ≥ 10⁵. ∎

## 5. Proof of Theorem B

For 3 ≤ n ≤ 10⁵, see `proof_all_n.md` §2.

For n > 10⁵, §1 gives (G2) and (G3) from (QP), (QN1), (QN2) and the exact values A(99997), …, A(100000). Lemma 1 (n ≥ 7)
then gives A(n) − A′(n) ∈ {0, 1}. ∎

Together with Theorem A of `proof_all_n.md`, Conjecture 3.16 (1) and (2) hold for every n ≥ 3.

## 6. Replay

```
PY=python3
cd ./asym
PY=$PY sh verify_part1.sh     # sigma_check, qconst, qr2x_cert, qn_cert, edge_check, qp_cert; about 6-10 min, one core
```

The script runs, in order:
- `../check_part1/sigma_check.py`: the σ-formulas of `qxlib.py` against the t-plane formulas (§2);
- `qconst.py`: Krawczyk certificate of the tangency point and the constants (log `qconst.log`);
- `qr2x_cert.py`: (QP) for k ≤ 0.02n (log `qr2x_cert.log`);
- `qp_cert.py`: (QP) for 0.02n ≤ k ≤ q (log `qp_cert.log`, one line per r-box);
- `qn_cert.py`: (QN1) and (QN2) (log `qn_cert.log`);
- `edge_check.py`: A(m) ≥ a(m) for 99997 ≤ m ≤ 10⁵, and the consistency check on all 1000 ≤ n ≤ 10⁵ (log
  `edge_check.log`).

`verify_part1.sha256` holds the hashes of the scripts used for the logs. The shared helpers are in `qxlib.py`.

Exact data: `data/low_1e5.jsonl`, produced by `hd_chain2.c` (`proof_all_n.md` §2). `qx_cert.py` and `final_q.py` are not used.

## 7. Dependencies, caveats and gaps

- **GAP: none in the argument.** Every inequality used for n > 10⁵ is certified by the scripts above. The caveats are those
  of any computer-assisted proof.
- Correctness of mpmath interval arithmetic (outward rounding of +, −, ×, ÷, sqrt, log, exp, cos, sin, atan2). Every
  function value on a box is such an enclosure. The final combinations of the enclosure end points are also evaluated in
  iv and read off outward: in `qxlib.py` the factors W and 1 + ρ^N; in `qp_cert.py` ε_M, α, the rest sums, λ_U, the pair
  terms (core, side, f*, μ), B0 and the totals; in `qn_cert.py` the x-ranges, the parameter box, Q, lE, B_c, ε_Z, the
  main and rest terms, the drift, the gap and cos(πg + drift). The end-point helpers `lo`, `hi` round outward, including
  for the 50-digit enclosures of `qconst.py`. η = 3/10 is entered as an interval. Subdivisions keep the exact end points
  of each range, and the rest pieces run to an upper bound of π. In `qr2x_cert.py` the r-boxes reach r = 0 (an earlier
  version started at 10⁻¹², which large n need below), and the σ-range end points are rounded outward.
- The exact data for n ≤ 10⁵ (`proof_all_n.md` §2). These use the double-precision sign test of `hd_chain2.c`, cross-checked
  against the fully exact `hd_chain.c` up to n = 12000.
- Reused from B-BC-3 and unchanged:
  - the t-form and Binet identities (`tform_check.py`; here also the σ-form);
  - real-rootedness and Lemma Q3 (for R2);
  - R1.

  The n-monotonicity of the R1 bounds for n > 10⁵ is argued in §3, not computed.
- Lemma 1 and the identities S1–S3 of `proof_all_n.md` §1.
- Floating-point root finding (`mp.findroot`) is used only to place brackets and box centres. Every bracket is then
  verified in interval arithmetic.
- Margins: the tightest step is the pair window of (QP), with total 0.868 < 1. (QN1) and (QN2) have margins 0.19 and 0.17.
- Checked once by an independent second check: `check_part1/report.md` upholds every step and lists fixes, all applied here:
  B1 (|ρ| < 0.91 asserted on the main arcs of `qp_cert.py` and the pair arcs of `qn_cert.py`); F1, F2 (outward rounding
  of the final combinations, see above); F3 (cycle M1 factor n|ρ|^{n−1}); and the text corrections in §2 and §3. After
  the fixes the replay was rerun; the margins are those given in §3 and §4.
