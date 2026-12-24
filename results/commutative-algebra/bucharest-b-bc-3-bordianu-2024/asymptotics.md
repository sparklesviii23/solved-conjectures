# B-BC-3: asymptotics of hdepth for path and cycle edge ideals; the densities of Conjecture 3.17

Problem: Bordianu–Cimpoeaş, arXiv:2411.10844, Conjecture 3.17. I_n, J_n ⊂ S = K[x_1..x_n] are the edge
ideals of the path P_n and the cycle C_n. The claims are
(1) lim_N #{n ≤ N : hdepth(S/I_n) = hdepth(S/J_n)}/N = 2/3;
(2) lim_N #{n ≤ N : hdepth(I_n) = hdepth(J_n)}/N = 5/6.

Date 2026-12-23. Not peer reviewed.

## 0. Result

| | quotients S/I_n, S/J_n | ideals I_n, J_n |
|---|---|---|
| slope c0 (interval-certified) | 0.43819867610170906390709274850161321160… | 0.78424081782171760864546082355307861343… |
| binding κ* = k/n | 0.16473084926345461974… | 0.23955420416242905566… |
| constant c1, path | −0.63649498391647 | −0.94130650202227 |
| constant c1, cycle | −0.99485445565711 | −1.09593429011290 |
| shift δ = c1(path) − c1(cycle) (certified) | 0.35835947174064199533982… | 0.15462778809063250514338… |
| **predicted density 1 − δ** | **0.64164052825935800466…** | **0.84537221190936749485…** |
| Conjecture 3.17 | 2/3 = 0.66667 | 5/6 = 0.83333 |
| observed, 1000 ≤ n ≤ 3019 | 0.6406 | 0.8520 |
| rule "frac(c0 n + c1,path) ≥ δ", same n | 0.6421 | 0.8450 |

For each of the four modules X:

  hdepth(X_n) = ⌊q*_X(n)⌋,   q*_X(n) = c0 n + c1^X + ε_X(n),

where q*_X is a real crossing point (§1). The correction ε_X(n) is ≥ 0 up to O(1/n). It is of order n^{−1/2}
and oscillates quasi-periodically (§5). It causes the sparse exceptions h(n) = ⌊c0 n + c1⌋ + 1, which is why no
exact ⌊cn + d⌋ fits on [500, 3019].

Consequence: under the asymptotic hypothesis (H) of §7, both limits exist and equal 1 − δ, provided c0 is
irrational. Without the irrationality assumption, lim inf and lim sup still lie within 3·10⁻⁶ of 1 − δ. The
1 − δ values differ from 2/3 by 0.0250 and from 5/6 by 0.0120. **So both parts of Conjecture 3.17 are false,
conditional on (H).** (H) is not proved. §7 lists exactly what is proved, what is computed, and what remains
heuristic.

## 1. Exact set-up and the real crossing (proved)

Notation is from B-BC-1/proof_gf.md and B-BC-2/proof.md. Put m = n − q and b = q + 1 − k, and let
R(w) = (1+w)/(1+w+w²) and g(w) = (1+2w)/(1+w)². For k ≤ min(q, 2m+1) (always true in the ranges used here):

* β^q_k(S/I_n) = γ(m,b,k) = [w^k] (1+w)^m R(w)^b;
* β^q_k(S/J_n) = γ(m,b,k) − γ(m−2,b,k−2) = [w^k] g(w)(1+w)^m R(w)^b;
* β^q_k(I_n) = C(m+k−1,k) − β^q_k(S/I_n) and β^q_k(J_n) = C(m+k−1,k) − β^q_k(S/J_n).

The equivalent t-form uses t = wR(w) = w(1+w)/(1+w+w²), so that 1 − t = 1/(1+w+w²). It reads
β^q_k = [t^k] P_X(t)(1−t)^{q−n}, where P_X(t) = (1−t)^n·HS_X(t) is a polynomial that does not depend on q.

**Lemma 1 (real extension, monotone).** For real q define β^q_k := [t^k] P_X(t)(1−t)^{q−n}. Call q
*feasible* if β^q_k ≥ 0 for every integer 0 ≤ k ≤ q. If q is feasible and q' ≤ q, then q' is feasible.
Put q*_X(n) := sup{feasible q}. Then hdepth(X) = ⌊q*_X(n)⌋, except possibly when q*_X(n) is an integer.

*Proof.* β^{q−ε}_k = Σ_{j≤k} C(ε+j−1, j) β^q_{k−j}, and C(ε+j−1, j) ≥ 0 for ε ≥ 0. Each β^q_k is a
polynomial in q, so the feasible set is closed on every interval (Q−1, Q). ∎

The script `realcross.py` computes q*(n) from the exact integers β^Q_i at Q = ⌊q*⌋ + 1 using this
convolution. It truncates the convolution at j ≤ 160 for ideals and j ≤ 520 for quotients; the main term
decays geometrically in j, by a factor of about 0.53 resp. 0.85 per step. It bisects on ε and restricts k to
the window |k − κ* n| ≤ 4√n. Feasibility on the window is a weaker condition than feasibility for all k, so
the windowed value is an upper bound for q*. `validate.py 7 100` checks that the floor of the windowed value
equals the exact hdepth for every 7th n in [100, 3019], for all four modules (1672 cases, 0 mismatches). The
exact hdepth comes from B-BC-1/numerics.md, where all k are checked.

## 2. Saddle structure; the cube-root poles

The integrand is (1+w)^{n−q} R^{q+1−k} w^{−k−1} G(w) = e^{n h(w)} · R(w)G(w)/w, where G = 1 for the path
and G = g for the cycle. With c = q/n and κ = k/n,

  h(w) = (1−c) log(1+w) + (c−κ) log R(w) − κ log w = φ(t(w)),
  φ(t) = log Λ(t) − (1−c) log(1−t) − κ log t,   Λ = ((1−t) + √((1−t)(1+3t)))/2.

Multiplying h′(w) = 0 by w(1+w)(1+w+w²) gives a cubic:
(1−κ)w(1+w+w²) − (c−κ)(1+2w)w(1+w) − κ(1+w)(1+w+w²) = 0. The principal sheet of t is Re w > −1/2.

* **Ideals** (c ≈ 0.784, κ ≈ 0.24). The cubic has roots −2.257 (not on the principal sheet) and a conjugate
  pair w_c, w̄_c with w_c = −0.0612638 + 0.4277277i. The pair coalesces into two real roots only for
  κ < 0.0075. The competitor is the free term C(m+k−1,k) = [t^k](1−t)^{−m}, with saddle
  t_0 = κ/(1−c+κ).
* **Quotients** (c ≈ 0.438, κ ≈ 0.165). The cubic has a real saddle w_r = 1.9289158 (t_r = 0.8496157) and
  a pair w_c = 0.3081525 + 0.7719921i.

The oscillation comes from the pair w_c, w̄_c, that is, from t_c = w_c R(w_c) and its conjugate. Its
frequency in k is θ = arg(t_c)/2π: θ_I = 0.2676422780 (period 3.736) and θ_Q = 0.1157879555 (period 8.636).
This is not the period 3 one would get from simple poles at the cube roots of unity ω, ω̄.

The poles of R at ω, ω̄ are nevertheless where the pair lives. For q ≥ n/2 the integrand decays like
w^{n−2q−2} at ∞. So, exactly,

  γ_k = −(Res_{w=ω} + Res_{w=ω̄}) (1+w)^m R(w)^b w^{−k−1}

(`residue_check.py` checks this symbolically). The pole has order b ≈ 0.55n. Its residue is a contour
integral around ω, and its saddle-point evaluation is the saddle w_c. The k-dependence is ω^{−k} times a
polynomial of degree b−1 in k, so the effective frequency is arg t_c, not 1/3. For quotients (q < n/2) the
contour through w_r encloses ω, ω̄ as well, and the residues appear as the pair contribution.

**Saddle formula with the sign fixed against exact values** (`compare.py`):

  β ≈ Main + 2 Re Z_c,   Z_c = −e^{n h(w_c)} A(w_c) / √(2π n h″(w_c))   (principal root),   A = R·G/w.

Here Main = C(m+k−1,k) for ideals, and for ideals the β of the ideal is Main − (quotient). For quotients
Main = e^{n h(w_r)} A(w_r)/√(2π n h″(w_r)). Against the exact integers in the binding window, the relative
error is about 2·10⁻⁴ for ideals at n = 3000 and about 1.2·10⁻² for quotients at n = 3000 (an O(1/n)
correction to the real-saddle term).

**Stokes line (quotients).** The pair contributes only for κ > κ_S = 0.1236026478, which is where
Im h(w_c) = Im h(w_r) = 0. Below κ_S the exact coefficients show no oscillation, although Re h(w_c) > h(w_r)
there. At κ_S the pair is subdominant: the gap is −0.00117. For ideals the pair contributes on the whole
range.

## 3. Leading order: c0 and κ* (tangency in the t-plane)

Put gap(c,κ) := Re h(w_c) − (competitor rate). The competitor rate is
h_0 = (μ+κ)log(μ+κ) − μ log μ − κ log κ with μ = 1−c (ideals), or h(w_r) (quotients). Then c0 is the
largest c with max_κ gap(c,κ) ≤ 0, and κ* is the maximiser. Since ∂_κ h = −log t at a saddle, the
stationarity condition ∂_κ gap = 0 reads

  |t_c| = t_0 (ideals),   |t_c| = t_r (quotients):

the complex saddle and the competing real saddle lie on one circle in the t-plane. So the system for
(w_c, c0, κ*), plus w_r for quotients, is: cubic(w_c) = 0, Re h(w_c) = competitor rate, |t(w_c)| = t_comp,
and, for quotients, cubic(w_r) = 0. `krawczyk.py` proves, in outward-rounded interval arithmetic (mpmath.iv,
40 digits), that this system has a unique solution in a box of radius 10⁻²⁵ around the numerical solution.
It encloses c0 and κ* to about 43 digits (table in §0). `ratcheck.py` shows that the enclosures of c0 and θ
contain no rational with denominator ≤ 10⁶.

The rate in c is F_c := ∂_c gap = log|1 − t_c| − log(1 − t_comp) (certified): 0.912630869742600440 (ideals),
1.498424113314827935 (quotients). The curvature is a := −½ ∂²_κ gap = 0.7434270 (ideals), 1.8640277
(quotients).

The maximum is unique and isolated (`stokes.py`, grid of 4000 points). At c = c0, gap ≤ −0.000293 for
κ ∈ [0.0085, c0) with |κ − κ*| ≥ 0.02 (ideals), and gap ≤ −0.000631 for κ ∈ [κ_S, c0) with |κ − κ*| ≥ 0.02
(quotients). Below κ = 0.0085 (ideals, real pair) the gap is still negative (−0.0015 at κ = 0.007) and
tends to 0 as κ → 0. Small k are governed by the explicit polynomials of B-BC-1 §2.

## 4. Constant term c1 and the shift δ

At (c0, κ*) the two competing terms have the same exponential rate. Their prefactor ratio
e^L = 2|A(w_c)| |h″(w_c)|^{−1/2} / Amp_comp does not depend on n. Here Amp_comp = √(μ/(κ(μ+κ))) for ideals
(from Stirling for C(m+k−1,k)) and A(w_r) h″(w_r)^{−1/2} for quotients. The crossing is at
F_c·(q − c0 n) + L = 0, so

  c1 = −L / F_c,   with L = 0.859065 (I), 1.000183 (J), 0.953739 (S/I), 1.490714 (S/J)   (`consts.py`).

The path and the cycle differ only by the factor G = g, which leaves c0 and κ* unchanged. So

  δ_I = log|g(w_c)| / F_c = 0.15462778809063250514338055749615316742…,
  δ_Q = (log|g(w_c)| − log g(w_r)) / F_c = 0.35835947174064199533982007019657342929…

Both are interval-certified (`krawczyk.py`). Numerically, log|g(w_c)| = 0.141118 for ideals; for quotients
log|g(w_c)| = −0.031698 and log g(w_r) = −0.568672.

## 5. The oscillatory correction ε(n) and the binding constraint

Put q = c0 n + c1 + s and write k = κ* n + j. Then the binding-window coefficient is

  β/Main = 1 + exp(F_c s − a j²/n + O(n^{−1/2}·|j|³/n^{3/2}) + O(1/n)) · cos ψ_k,

with (to first order) the phase ψ_k = n arg(1+w_c) − q arg(1+w_c+w_c²) − k arg t_c + const (Euler's
relation for the degree-1 homogeneous n·h). Here the ideal sign convention is absorbed into ψ, so that
negativity means cos ψ_k < 0. Hence

  ε(n) = F_c^{−1} · min_{k: cos ψ_k<0} [ a (k − κ* n)²/n − log(−cos ψ_k) ] + O(1/n).

* ε(n) ≥ −O(1/n), because both terms in the bracket are ≥ 0. All exceptions in the data are on the + side
  (table below).
* ε(n) → 0. The phases advance by 2πθ per unit k, and θ is irrational or has denominator > 10⁶ (§3), so
  among the ~n^{1/2} indices with a j²/n ≤ η some phase comes within O(1/L) of π.
* Size: balancing a L²/n against (π/L)²/2 gives ε = O(n^{−1/2}). A Poisson heuristic gives a typical value
  (π/(2√2))·√(a/n)/F_c ≈ 1.05 n^{−1/2} (ideals) and 1.01 n^{−1/2} (quotients). The value depends on the
  joint position of (κ* n mod 1, the phases mod 2π). So ε(n) is quasi-periodic, does not converge after
  scaling by √n, and is not a function of c0 n mod 1.
* **Binding constraint.** At q slightly above q*(n), the first constraint to fail is β^q_{k_b} < 0 at
  k_b = κ* n + O(n^{1/4}): the k where the phase is nearest the bad value, balanced against the Gaussian
  penalty. Exact binding k from `realcross.py`, with the `epsmodel.py` prediction identical in every case
  checked: I and J at n = 32000: k_b = 7676 (κ* n = 7665.7); S/I: 5266, S/J: 5275 (κ* n = 5271.4). The sign
  is as follows.
  * Ideals: the coefficient is negative because the oscillating part of the quotient coefficient, which for
    q ≥ n/2 is exactly the cube-root residue sum, swings above C(m+k−1,k).
  * Quotients: the negative swing of the pair exceeds the positive real-saddle term.
  * At q = h+1 the negative k form a band |k − κ* n| ≲ √(F_c n/a), about 1.1√n (ideals) and 0.9√n
    (quotients). Its lower edge is the "first negative k" of numerics.md: 0.223n and 0.151n at n ≈ 3000.
* **Why no ⌊cn + d⌋ fits.** h(n) = ⌊c0 n + c1 + ε(n)⌋ with 0 ≤ ε(n) ≲ 0.03 at n ~ 2000. Whenever
  frac(c0 n + c1) > 1 − ε(n), h jumps one unit above the Beatty value. Since Σ ε(n) ~ √N, there are about
  √N such exceptions up to N, infinitely many in total, but of density 0.

Exceptions h(n) ≠ ⌊c0 n + c1⌋ in the exact data (`check_data.py`; every exception has h = ⌊·⌋ + 1):

| n range | I | J | S/I | S/J | heuristic Σ mean ε ≈ 2.1(√hi − √lo) |
|---|---|---|---|---|---|
| [100, 1000) | 37 | 30 | 21 | 28 | 45 |
| [1000, 2000) | 17 | 17 | 24 | 22 | 28 |
| [2000, 3019] | 7 | 21 | 16 | 15 | 21 |

Exact real crossings (`realcross.py`, doubling.log):

| n | ε_I | ε_J | ε_SI | ε_SJ | q*_I − q*_J | q*_SI − q*_SJ |
|---|---|---|---|---|---|---|
| 1000 | +0.0329 | +0.0363 | +0.0335 | +0.0210 | 0.1512 | 0.3708 |
| 2000 | +0.0285 | +0.0268 | +0.0135 | +0.0133 | 0.1563 | 0.3586 |
| 4000 | +0.0045 | +0.0034 | +0.0052 | +0.0103 | 0.1557 | 0.3532 |
| 8000 | +0.0040 | +0.0048 | +0.0043 | +0.0010 | 0.1539 | 0.3617 |
| 16000 | +0.0017 | +0.0014 | +0.0039 | +0.0082 | 0.1549 | 0.3540 |
| 32000 | +0.0077 | +0.0066 | +0.0032 | +0.0060 | 0.1557 | 0.3556 |
| limit | 0 | 0 | 0 | 0 | δ_I = 0.15463 | δ_Q = 0.35836 |

The doubling test q*(2n) − 2q*(n) should tend to −c1. It gives 0.9457 / 1.0998 / 0.6319 / 0.9844 at n = 16000,
against 0.9413 / 1.0959 / 0.6365 / 0.9949. So there is no log n term. The ε model of `epsmodel.py`
reproduces the exact ε to within 0.0005 for ideals and 0.006 for quotients (n ≥ 4000; the quotient error
is the O(1/n) real-saddle correction and shrinks with n), with the same binding k.

## 6. Densities

**Lemma 2 (proved).** Let x_n = αn + a + o(1) and y_n = αn + a − δ + o(1) with 0 < δ < 1.
(i) If α is irrational, the density of {n : ⌊x_n⌋ = ⌊y_n⌋} exists and equals 1 − δ.
(ii) If α = p/r in lowest terms, the lower and upper densities lie in [1 − δ − 3/r, 1 − δ + 3/r].

*Proof.* (i) Fix η > 0. For large n: if frac(αn + a) ∈ [δ + η, 1 − η], both floors equal ⌊αn + a⌋; if
frac(αn + a) ∈ [η, δ − η], they differ by 1. By Weyl these sets have densities 1 − δ − 2η and δ − 2η. Let
η → 0. (ii) frac(αn + a) runs through r equally spaced points. At most two lie within o(1) of 0 or δ, and
the number of points in [δ, 1) is (1 − δ)r + O(1). ∎

Apply this with x_n = q*_path(n) and y_n = q*_cycle(n), α = c0, and δ = δ_Q or δ_I. By §3, c0 is not p/r with
r ≤ 10⁶. Hence, under (H):

* quotients: density 1 − δ_Q = 0.641640528259358… (exact if c0 ∉ Q, else within 3·10⁻⁶). Conjecture
  3.17(1) says 2/3; the difference is 0.02503.
* ideals: density 1 − δ_I = 0.845372211909367… (same caveat). Conjecture 3.17(2) says 5/6; the difference is
  0.01204.

**Finite-N comparison** (`predicate.py`, n ≤ 3019). The rule "equal ⇔ frac(c0 n + c1,path) ≥ δ" has density
0.8450 (ideals) and 0.6421 (quotients) on [1000, 3019], so equidistribution is already good there. The data
deviate from the rule only at n where ε pushes a floor across an integer. These n are cycle-side exceptions
(equal although the rule says unequal) or path-side exceptions (the reverse); all of them lie within 0.037
of a boundary. Net effect on [1000, 3019]: ideals +14/2020 = +0.0069 (38 cycle-side vs 24 path-side), giving
0.8520; quotients −3/2020 = −0.0015, giving 0.6406. By block the net is −0.0078, 0.0000, +0.0137 (ideals)
and +0.0078, −0.0020, −0.0010 (quotients), with no fixed sign. So the observed 0.852 vs 0.845 is a finite-size
effect of size O(n^{−1/2}), and the quotient data already sit at 1 − δ_Q, not at 2/3. The prediction does not
depend on fitting: c0, c1 and δ come only from the saddle equations, not from the data.

## 7. What is proved, what is computed, what is heuristic

**Proved:**
* Lemma 1 (real-q monotonicity; hdepth = ⌊q*⌋).
* Lemma 2 (density from asymptotics, including the rational case).
* The residue identity of §2 for q ≥ n/2.
* Interval-certified existence and uniqueness of the tangency point (w_c, c0, κ*, [w_r]) in a 10⁻²⁵ box,
  with certified enclosures of c0, κ*, θ, F_c, δ_I, δ_Q.
* c0 and θ are not rationals with denominator ≤ 10⁶.

**Exact computation** (big integers):
* hdepth for n ≤ 3019 (B-BC-1).
* The rule hdepth = ⌊c0 n + c1⌋ or ⌊c0 n + c1⌋ + 1 with sparse + exceptions, for n ≥ 200.
* Windowed real crossings at n = 1000·2^j up to 32000. These are upper bounds for q*; the negative
  coefficient at Q = ⌊q*⌋ + 1 is exact, so hdepth ≤ ⌊q*_window⌋ is rigorous.

**Heuristic (proof gap), the hypothesis**

  (H) q*_X(n) − c0 n − c1^X → 0 for X ∈ {I, J, S/I, S/J}.

A proof needs uniform saddle-point asymptotics of β^q_k for q = c0 n + O(1), with explicit errors:
* (a) a lower bound, i.e. all β ≥ 0 for q ≤ c0 n + c1 − η, over all k ≤ q. This uses only moduli: the
  small-k range (polynomials, as in B-BC-1 §3a), the range κ ≤ κ_S + η across the Stokes line for quotients
  (the pair is subdominant there by e^{−0.0011n}, so upper bounds suffice), the bulk with the margins of
  §3, and κ → c;
* (b) an upper bound, i.e. two-sided asymptotics with relative error o(1) for |k − κ* n| ≤ n^{1/2+o(1)},
  plus the phase argument of §5. That argument is complete if θ ∉ Q. If θ = p/d (d > 10⁶ by §3), it gives
  (H) up to an additive constant < 10⁻¹², which does not change the conclusion.

The margins in (a) are small: |gap| ≥ 3·10⁻⁴ away from κ*. Explicit constants would therefore only start to
bite at n of order 10⁴–10⁵, and the finite range below that would need an exact check such as the one in
B-BC-1 §4 (all k, up to that n). Neither (a) nor (b) was carried out.

**Verdict.** Assuming (H), Conjecture 3.17 is false in both parts. The limits are 1 − δ_Q ≈ 0.641641 and
1 − δ_I ≈ 0.845372. They are transcendental-looking constants defined by the saddle system of §3, not 2/3
and 5/6. Without (H), the conclusion is supported by exact data to n = 3019, by exact crossings to n = 32000,
and by the parameter-free agreement of §§5–6. It is not proved.

## Replay

```
PY=python3
cd state/jobs/bucharest-unsolved/solve/B-BC-3
$PY saddle.py ; $PY consts.py ; $PY tconsts.py        # c0, kappa*, c1, delta, t-plane form (seconds)
$PY krawczyk.py ; $PY ratcheck.py                     # interval certificates; no small-denominator rationals
$PY stokes.py                                         # Stokes line kappa_S, gap margins (~1 min)
$PY residue_check.py                                  # gamma_k = -(Res_omega + Res_omega-bar), q >= n/2
$PY compare.py SJ 3000 ; $PY compare.py J 3000        # saddle formula vs exact integers
$PY check_data.py 200 ; $PY predicate.py              # exact data n <= 3019 vs floor(c0 n + c1), density rule
$PY validate.py 7 100                                 # floor(q*) = exact hdepth, 1672 cases (~3 min)
for M in I J SI SJ; do $PY realcross.py $M 1000,2000,4000,8000,16000,32000; done   # doubling.log (~20 min)
$PY epsmodel.py I,J,SI,SJ 4000,8000,16000,32000       # eps(n) model vs exact crossings
```

The older files dens.py, diffs.json and run1500.log in this folder are an earlier direct computation to
n = 1500 and are not used here.
