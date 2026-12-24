# check_H.md — hostile second check report on proof_H.md (B-BC-3, Conjecture 3.17(2))

Date 2026-12-23. Not peer reviewed. Scope: proof_H.md (Theorem 1, Corollary 2), with asymptotics.md as
background and the scripts tlib.py, tform_check.py, r2_cert.py, r3_cert.py, r4_cert.py, gap_cert.py,
local_check.py and krawczyk.py. No literature search was made. proof_H.md was not edited.

## Verdict

**UPHELD, with two small certificate gaps (G1, G2).** Both are fixed, and the fixed certificates were rerun
and pass. With the fixes in place, Corollary 2 holds as stated: 0.84337 ≤ liminf E(N) ≤ limsup E(N) ≤ 0.84738.
So Conjecture 3.17(2) (limit 5/6) is false. Part (1) (quotients, 2/3) is correctly labelled conditional in §8.

`verify_H.sh` was replayed with the venv Python. It passes (ALL OK, about 90 s).

## G1 (real, fixed): sign error in the w-plane Krawczyk Jacobian

In `krawczyk.py`, function `J`, ideal mode, line 35 reads

    r4[2]+= -1/(mu+k)

The fourth equation is −log|t(w)| + log κ − log(μ+κ) with μ = 1 − c. Its c-derivative is **+1/(μ+κ)**.
A central-difference check at the solution gives J[3][2] = −2.19629 (code) against +2.19629 (true). All other
entries agree to 10⁻²⁶, and quotient mode is correct.

A Krawczyk test whose interval Jacobian does not enclose the true Jacobian proves nothing. So the
enclosures of c0, κ*, F_c, δ_I and θ_I that r4_cert.py and gap_cert.py hard-code were **not certified** as
the code stands.

Fix (run in a scratch copy): use `r4[2]+= 1/(mu+k)`. Then

- J matches finite differences to 1.0·10⁻²⁶, and K(X) ⊂ int X still holds (radius 10⁻²⁵);
- c0 ∈ [0.784240817821717608645460823553078613435913318, …613436142907] (unchanged);
- κ* ∈ [0.239554204162429055669568269327818428061951151, …8062519383] (wider than the old interval);
- θ_I ∈ [0.267642277984266212543074143188080037870989751, …871735914];
- F_c ∈ [0.912630869742600440250291740329949196610466701, …617974252];
- δ_I ∈ [0.154627788090632505143380557496153167422476823, …430110648].

Every old interval lies inside the new one, so no stated digit changes. But the hard-coded `KS` in
r4_cert.py and `TH`, `FC` in gap_cert.py must be replaced by the corrected (wider) intervals. With those
replaced, r4_cert.py and gap_cert.py were rerun and pass. The constants agree to the printed 25 digits, and
e^{F_c η_A}cos(πg) − 1 = 7.68·10⁻⁴ is unchanged.

Independent cross-check: r4_cert.py computes G and G_κ at the enclosure in the t-plane, from separate
formulas. Both are below 5·10⁻³⁰. With G_c ≈ 0.913 > 0 and G_κκ < 0 certified, an intermediate-value
argument alone already gives an exact tangency point nearby. So the result was never in doubt, but the
certificate as written was invalid.

## G2 (cosmetic, fixed): a 2.5·10⁻³² sliver between R3 and R4

r3_cert.py covers κ ≤ KS − 0.03, with KS rounded from a 40-digit string at dps 30. r4_cert.py starts at
ksm − 0.03, where ksm is the midpoint of the interval. Evaluated at dps 30:
(KS − 0.03) − (ksm − 0.03) = −2.47·10⁻³². So κ ∈ (0.2095542041624290556695682693278069, …8316) is covered by
neither certificate. The upper junction is exact (difference 0).

Fix: take EPS0 = 0.0301 in r4_cert.py. Rerun result: Krawczyk passes on all 400 boxes;
G_κκ ≤ −1.02507, so a' = 0.5125; G_cκ ∈ [3.2900, 3.6600]; G_cc ∈ [2.4149, 2.5867]; |ρ(t_c)| ≤ 0.4517;
Re(t_c²φ'') ≥ 0.2388. In §3 R4a, replace 0.513 by 0.512. The constants 1.3 and 3.7 still hold.

## Point-by-point

### 1. Reduction and density lemma

- proof_H does **not** use the real-q crossing of asymptotics.md Lemma 1. It works with integer q only.
  The upper bound (B) shows that the integer q = ⌊c0 n + c1 − η⌋ is feasible. The lower bound (A) shows
  that q = ⌈c0 n + c1 + η_A⌉ is infeasible. Downward closure then gives the result:
  β^{q−1}_k = Σ_{j≤k} β^q_j follows from β^q_k = [t^k](1−t)^q H(t), with H independent of q. That form is
  equivalent to the paper's β^q_k = Σ(−1)^{k−j}C(q−j,k−j)α_j, which tform_check (1) checks exactly.
  Also ⌈y⌉ − 1 ≤ ⌊y⌋ always holds. So h ≤ ⌊P + η_A⌋ follows. Correct.
- Density. Write P = c0 n + c1^I, so P_J = P − δ_I.
  - If frac P ∈ [δ+η_B, 1−η_A), then h_I = h_J = ⌊P⌋.
  - If frac P ∈ [η_B, δ−η_A), then h_I = ⌊P⌋ > ⌊P⌋ − 1 ≥ h_J.
  - The rest has measure 2(η_A + η_B).

  This gives liminf ≥ 1 − δ − η_A − η_B and limsup ≤ 1 − δ + η_A + η_B. I rechecked it case by case.
- Rational c0 = p/r with r > 10⁶. ratcheck.py confirms this for the enclosure, which is 2·10⁻⁴³ wide. The
  values frac(P_n) run periodically over r equally spaced points. So the counts in an interval of length ℓ
  are within 1/r of ℓ. With η_A = 0.002 and η_B → 0, the bounds are 0.8433712 ≥ 0.84337 and 0.8473732 ≤ 0.84738.
  Correct.
- Precision needed: c1^X is *defined* as −L_X(c0,κ*)/F_c, so the proof uses only its defining property.
  Its numerical value enters only through δ_I, which is needed to about 10⁻⁶. The t-plane value (r4_cert)
  and the w-plane value (krawczyk, after G1) agree to 25+ digits. Enough.
- Non-explicit N_A and N_B(η) are enough: density ignores finitely many n. Correct.

### 2. Concavity on circles (Lemma 3) and where it is applied

- f(c) = Σ log(1 + x_j²r² + 2x_j r c) is a sum of logs of positive affine functions of c, so it is concave.
  −f'' ≥ Σ4x_j²r²/(1+|x_j|r)⁴ holds termwise. Correct.
- It is applied to the right polynomial. γ_k = [t^k]p^X with p^X = (1−t)^{q−D}∏(1+x_l t), and x_l = 4cos²ψ_l − 1
  is real.
  - I rederived the factorisation from I(G;u) = ∏(1 − u/u_l) with u = t/(1−t).
  - I rederived both root sets from the μ± = e^{±iψ}/(2cos ψ) parametrisation.
  - q ≥ D because c ≈ 0.784 > 1/2. The (1−t) exponent is therefore nonnegative.
  - M_q ≥ n(c − 0.501)4r²/(1+r)⁴ for n ≥ 500. Correct.
- (ii) d/dθ Re φ(re^{iθ}) = −Im(tφ'(t)), which vanishes at t_c. f'(cos θ_c) is the derivative of
  log|A_X| + log|1∓ρ^N| only, which is O(1) uniformly, since |ρ(t_c)| ≤ 0.452. With M_q ≍ n the excess is
  O(1/n). So the conjugate saddle pair is the maximum of its circle up to O(1). Correct, and the argument is
  clean.
- (iii) The bound 1 − cos θ ≥ 2θ²/π² gives the constant √(π/(4f'(1))). Correct.

### 3. Coverage and certificates

- Boundaries:
  - R1 is k ≤ 0.2√n and R2 is k > 0.2√n.
  - R2 is k ≤ 0.006n and R3 starts at κ = 0.006.
  - R3 runs from 0.006 to κ*−0.03, and from κ*+0.03 to c0 + 3·10⁻⁵ ≥ q/n.
  - R4 is |κ−κ*| ≤ 0.03.

  The only hole is the G2 sliver. The c-window c0 ± 3·10⁻⁵ contains every q/n for n ≥ 10⁵. Under (B),
  x ∈ [−2.1, −0.9]; under (A), x ∈ [−0.94, 0.07].
- R1. I rederived T_{s+1}/T_s exactly. (b+s)/(s+1) decreases when b ≥ 1, and (s+1)(m−s) ≥ 2m − k. The
  numbers give 0.3388 < 0.34. For the cycle, T'_1/T'_0 < 1, so γ(m−2,b,k−2) ≥ 0. Correct.
- R2.
  - I rederived the polynomial identity r³(4 + 12r − 16r² + 16r³).
  - The y < 0 bound is (6y³ + 4y⁴)/(1+y)² ≥ −6r³/(1−r)² ≥ −7.1r³.
  - Σx ≥ m − 1 and Σx² ≤ n + q + 4 hold.
  - The Stirling bookkeeping, including the (5/2)log(1−r) term, checks out.
  - n r² ≥ 0.854 holds at k = 0.2√n.

  r2_cert.py is interval arithmetic throughout. Every n-dependence enters monotonically through
  c_lo/c_hi/N2. **Presentation gap.** Part (b) of r2_cert checks the cosine sums only for n ≤ 3000, while the
  proof needs n ≥ 10⁵. The facts are exact identities, and I verified the closed forms:
  - Path: S1 = 0 (n even) or −½ (n odd), and S2 = −1 (n even) or −½ (n odd).
  - Cycle: S1' = 0 (n even) or ½ (n odd), and S2' = 0 (n even) or −½ (n odd).

  State them in §3 instead of relying on the numerical loop.
- R3.
  - Re φ(t₁) is affine in (c,κ). X = (Im T0 + (1−c)Im T1)/sin θ is affine in c.
  - u²/v is convex and increasing in u ≥ 0, so (min(X,0))²/μ̃ is convex.
  - h₀ has a Hessian with zero determinant and a negative diagonal, so it is concave.

  So the maximum over a box is at a corner. The θ = 0 branch formula X = rF'(r) matches the code
  (T0p, s'') exactly. The corners are evaluated in iv. The O(1) term is per box and finite, and the 77 boxes
  are finitely many. |ρ(t₁)| ≤ 0.615 is certified. The worst box is [0.006, 0.01], with margin −4.77·10⁻⁴.
  Correct.
- R4a.
  - I rederived G_κ = −log|t_c| + log t₀ and G_c = log|1−t_c| − log(1−t₀).
  - I rederived all three second derivatives: ∂_κt_c = 1/F', ∂_c t_c = t/((1−t)F'), and G_cκ = G_κc.
  - The complex Krawczyk in rectangular iv arithmetic is the real 2-D Krawczyk with an interval Jacobian.
    For holomorphic F the mean-value integral lies in the convex hull of F'(T), so it is valid.
  - The Taylor constants are 1.3 ≥ 2.59/2, 3.7 ≥ 3.66 and 0.513 (0.512 after G2).
  - x ≤ 0 and n^{1/5} ≫ ½ log n.

  Correct.
- R4b and Lemma 5. Compactness is used legitimately. t_c is analytic on U, a simple root with
  Re(t_c F'(t_c)) ≥ 0.2388. θ_c stays in a compact subset of (0, π), and |ρ| ≤ 0.452. So τ, ρ̄, the third-derivative
  bound and the lower bound on |A_X| are uniform by continuity on compact sets. The Laplace step with
  Re ψ'' ≤ −0.2 and a Lipschitz amplitude gives relative error O(n^{−1/2}). The off-arc part uses Lemma 3
  with c₁ = cos θ_c on the exact polynomial, and needs no Binet form there. Correct. No explicit threshold is
  needed for a density statement.
- Part (A) lower bound on 2|Z|/C. This uses G_cc > 0, which is certified, and a bound on |G_κκ| over (κ−κ*)²
  of order L²/n². A lower bound on G_κκ is not certified, but it exists by continuity and is only needed
  as O(1). Acceptable.

### 4. Phase and three-gap certificate (L = 71)

- ψ_{k₀+j} = ψ_{k₀} − 2πθ_I j + O(L²/n) follows from the envelope identity ∂_κ φ(t_c(κ);κ) = −log t_c.
  The other terms of arg Z move by O(L/n). Correct.
- gap_cert.py certifies the fractional parts and their order in iv, and it includes the wrap-around gap.
  The reflected and shifted point set {ψ_{k₀}/2π − jθ} has the same gaps. So some j gives |ψ| ≤ πg mod 2π.
- g = 0.0146342 ≥ 1/71 is consistent. e^{F_c η_A}cos(πg) − 1 = 7.6835·10⁻⁴ > 0 (after G1 too). Correct.

## Independent data check (not used by the proof)

The data files are hdL_val.jsonl and hdL_main.jsonl: 39150 values with 1000 ≤ n ≤ 40149. In every case
h_X(n) − ⌊c0 n + c1^X⌋ ∈ {0, 1}, for X = I and X = J. No case lies below, which is consistent with (B).

The size of the excess h − (c0 n + c1) at the +1 exceptions decreases with n:

| n | max excess, I | max excess, J |
|---|---|---|
| < 3020 | 0.031 | 0.037 |
| 20000 to 35000 | 0.0139 | 0.0137 |

This is consistent with ε(n) → 0, but ε is still well above η_A = 0.002 at these n. So (A) is a statement
about much larger n. That is fine for a density result. The equality density observed on [1000, 40149] is
0.84529. It lies inside [0.84337, 0.84738]. The frac-rule prediction is 0.84536.

local_check.py at n = 3000 reproduces γ_k/C from 2Re Z_k/C to about 2·10⁻⁴, with the correct signs for
both ideals.

## Required edits (for the author)

1. krawczyk.py line 35: change `r4[2]+= -1/(mu+k)` to `r4[2]+= 1/(mu+k)`. Rerun it. Paste the new κ*, θ_I
   and F_c intervals into r4_cert.py (`KS`) and gap_cert.py (`TH`, `FC`).
2. r4_cert.py: set EPS0 = 0.0301, or otherwise make R3 and R4 overlap. In proof_H §3, write a' = 0.512.
3. proof_H §3 R2: state the closed-form cosine sums listed above, instead of relying on the n ≤ 3000 loop.

## Replay of the fixes

```
PY=python3
S=$(mktemp -d); cd state/jobs/bucharest-unsolved/solve/B-BC-3; cp krawczyk.py saddle.py r4_cert.py gap_cert.py tlib.py $S; cd $S
sed -i '' 's|r4\[2\]+= -1/(mu+k)|r4[2]+= 1/(mu+k)|' krawczyk.py && $PY krawczyk.py | head -9
# then replace KS in r4_cert.py, TH and FC in gap_cert.py by the printed intervals, set EPS0 = 0.0301 in r4_cert.py
$PY r4_cert.py && $PY gap_cert.py
```

## Corrections after checking (applied 2026-12-23)

The fixes above were applied to the real files. `verify_H.sh` was then rerun and passes (exit 0, ALL OK).

1. **krawczyk.py.**
   - Fixed the Jacobian sign to `r4[2]+= 1/(mu+k)`.
   - It now asserts K(X) ⊂ int X, so a failed test stops the replay.
   - It writes the certified ideal enclosures (c0, κ*, F_c, θ_I), each widened outward by 10⁻⁴⁴, to
     `krawczyk_ideal.txt`.
2. **r4_cert.py.**
   - `KS` (and `C0`) are now the corrected krawczyk.py enclosures, widened outward by 10⁻⁴³.
   - At start-up it asserts that these intervals contain the enclosures in `krawczyk_ideal.txt`. The
     comparison runs at 80 digits.
   - EPS0 = 0.0301, so R4 overlaps R3. New bounds: G_κκ ≤ −1.02507, a' = 0.5125, G_cκ ∈ [3.2900, 3.6600],
     G_cc ∈ [2.4149, 2.5867], |ρ(t_c)| ≤ 0.4517, Re(t_c²φ'') ≥ 0.2388.
3. **gap_cert.py.** `TH` and `FC` are replaced by the corrected enclosures, widened by 10⁻⁴³, with the same
   containment assertion. The result is unchanged: L = 71, g = 0.0146342, e^{F_c η_A}cos(πg) − 1 = 7.68·10⁻⁴.
4. **r2_cert.py.** The header now states the closed-form cosine sums, which hold exactly for all n. The
   n ≤ 3000 loop is labelled as a numerical sanity check only.
5. **proof_H.md §3.**
   - R2 states the closed-form cosine sums and calls the script loop a sanity check.
   - R4a covers |κ−κ*| ≤ 0.0301 and quotes the new bounds.
   - a' = 0.512 replaces 0.513 in the Taylor bound and in the n^{1/5} exponent.
   - §6 says that the hard-coded intervals are checked against `krawczyk_ideal.txt`.
6. **verify_H.sh.**
   - krawczyk.py, r2_cert.py and r3_cert.py now write to log files and are not piped into `sed` or `tail`.
     A failing assertion therefore stops the replay under `set -e`.
   - ratcheck.py output is shown in full, including the c0 line for the ideals.

Backups of the pre-fix files are not kept in this folder. The diffs are confined to the lines listed above.
