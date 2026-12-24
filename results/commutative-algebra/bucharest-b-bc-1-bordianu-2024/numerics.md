# B-BC-1 numerics: hdepth of path and cycle edge ideals (arXiv:2411.10844, Section 3)

Status: exact computation (big integers) for 3 <= n <= 3019; asymptotic constants from a saddle-point
heuristic (not a proof). Date 2026-12-23.

## Method (exact)

- B_n(t) := (1-t)^n H(t), a polynomial of degree <= n. For k <= q: beta^q_k = [t^k] B_n(t) (1-t)^{q-n}
  (only alpha_j with j <= k enter, so this equals the definition sum_{j<=k} (-1)^{k-j} C(q-j,k-j) alpha_j).
- Path quotient: B^{S/I}_n = (1-t) B_{n-1} + t(1-t) B_{n-2}, B_0 = B_1 = 1.
  Cycle quotient: B^{S/J}_n = (1-t) B^{S/I}_{n-1} + t(1-t)^2 B^{S/I}_{n-3}.
  Ideals: B^{I} = 1 - B^{S/I}, B^{J} = 1 - B^{S/J}.
- beta^{q-1}_k = sum_{i<=k} beta^q_i. hdepth is found by descending q from n and stopping at the first q with
  all beta^q_k >= 0 (k <= q). Every q above the reported value is checked over all k, so the value is the true max.
- Cross-checks: identical to the direct formula (beta.py) for 3 <= n <= 60; independent full check
  (direct alpha sums, every q in [h, n]) at n = 97, 150, 211 (xcheck.py 97 150 211).

Scripts (this folder): hd_fast.py (data), analyze.py, blocks.py, beatty.py, closed_forms.py (sympy),
saddle_scan.py, saddle_delta.py. Data: hd2000.jsonl (n = 3..2000), hd4000.jsonl (n = 2001..3019; run stopped at 3019, 3 min to n = 2000, ~45 min more to 3019).
Fields: hI, hSI, hJ, hSJ; fnX = first negative k at q = hX+1; rkX, rX = argmin_k>=2 and min of
beta^q_k / C(n-q+k-1,k) at q = floor((2n+1)/3) (I) or floor(2n/3) (J); okX = all beta >= 0 there.

Replay:
```
PY=python3
$PY -I hd_fast.py 3 2000 hd2000.jsonl        # ~3 min
$PY -I hd_fast.py 2001 3019 hd4000.jsonl
$PY -I analyze.py hd2000.jsonl ; $PY -I blocks.py hd2000.jsonl hd4000.jsonl ; $PY -I beatty.py hd2000.jsonl
$PY -I closed_forms.py ; $PY -I -W ignore saddle_delta.py
```

## 1. Conjectures 3.7 and 3.16(3): true for 3 <= n <= 3019, with growing slack

- hdepth(I_n) >= floor((2n+1)/3) for all n <= 3019. Equality only at n = 3, 4, 6, 7, 8, 9, 10, 13, 16;
  hdepth(I_n) - floor((2n+1)/3) >= 2 for n >= 30.
- hdepth(J_n) >= floor(2n/3) for all n <= 3019. Equality only at n = 3, 6, 8, 9, 12.
- The bounds are far from sharp: hdepth(I_n)/n -> c_I ~ 0.78424, not 2/3 (see Section 4).
- All four sequences have steps h(n+1) - h(n) in {0,1}; h(n+3) - h(n) in {2,3} for I, J (one exception, n = 5)
  and in {1,2} for S/I, S/J.

Small n (n: hI, hJ, hSI, hSJ):
3:2,2,1,1 4:3,3,2,1 5:4,4,2,2 6:4,4,2,2 7:5,5,3,2 8:5,5,3,3 9:6,6,4,3 10:7,7,4,4 11:8,8,4,4 12:9,8,5,5
13:9,9,5,5 14:10,10,6,5 15:11,11,6,6 16:11,11,7,6 17:12,12,7,7 18:13,13,7,7 19:14,13,8,7 20:14,14,8,8.

## 2. I_n at q = f(n) = floor((2n+1)/3): which k binds, closed forms

beta^q_0 = beta^q_1 = 0. Over k >= 2 the minimum of beta^q_k / C(n-q+k-1,k) is at k = 2 for every
n >= 23 (exceptions n <= 22: argmin k = 3, 4 or 5, all ratios > 0.4). Min value = (n-1)/C(m+1,2), m = n - q
(m = r for n = 3r, 3r+1; m = r+1 for n = 3r+2), so the min ratio ~ 18/n -> 0 but stays positive.

Closed forms (sympy, exact; checked numerically), q = f(n):

| k | n = 0 mod 3 (q = 2n/3) | n = 1 mod 3 (q = (2n+1)/3) | n = 2 mod 3 (q = (2n-1)/3) |
|---|---|---|---|
| 2 | n-1 | n-1 | n-1 |
| 3 | (n^2-4n+6)/3 | (n^2-5n+7)/3 | (n^2-3n+5)/3 |
| 4 | (n^3-13n^2+72n-108)/18 | (n^3-15n^2+78n-118)/18 | (n-2)(n^2-9n+50)/18 |
| 5 | (n^4-28n^3+351n^2-1584n+2592)/162 | (n^4-31n^3+384n^2-1786n+2890)/162 | (n^4-25n^3+324n^2-1388n+2312)/162 |
| 6 | (n^5-49n^4+1185n^3-11439n^2+52110n-87480)/1944 | (n-4)(n^4-49n^3+1089n^2-8371n+24178)/1944 | (n^5-45n^4+1097n^3-10235n^2+47334n-79312)/1944 |

General pattern (verified k = 2..9, all residues, I and J): beta^q_k = n^{k-1}/(3^{k-2}(k-2)!) + O(n^{k-2}),
so beta^q_k / C(m+k-1,k) ~ 9k(k-1)/n for k << sqrt(n). This is the expansion of 1 - Lambda(t)^n ~ n t^2 at
t ~ 3k/n (Lambda below). The ratio rises to ~1 by k ~ sqrt(n)/3 and stays near 1 up to k = q.
The ratio is NOT monotone in k (it overshoots 1 for small n), so a monotonicity argument fails.

## 3. J_n at q = floor(2n/3)

Argmin over k >= 2 is k = 2 for all n >= 22 (exceptions n <= 21: k = 3, 4, 5). Min value n/C(m+1,2),
m = n - q (m = r for n = 3r; r+1 for n = 3r+1, 3r+2).

| k | n = 0 mod 3 (q = 2n/3) | n = 1 mod 3 (q = (2n-2)/3) | n = 2 mod 3 (q = (2n-1)/3) |
|---|---|---|---|
| 2 | n | n | n |
| 3 | n(n-3)/3 | n(n-1)/3 | n(n-2)/3 |
| 4 | n(n^2-12n+45)/18 | n(n^2-8n+43)/18 | n(n^2-10n+43)/18 |
| 5 | n(n^3-27n^2+288n-810)/162 | n(n^3-21n^2+246n-550)/162 | n(n^3-24n^2+264n-683)/162 |
| 6 | n(n^4-48n^3+1071n^2-8316n+23004)/1944 | n(n^4-40n^3+915n^2-6412n+19144)/1944 | n(n^4-44n^3+987n^2-7340n+20788)/1944 |

## 4. Exact structure and asymptotics of hdepth

Lambda(t) := ((1-t) + sqrt((1-t)(1+3t)))/2, the root of L^2 = (1-t)L + t(1-t) with Lambda(0) = 1.
For k < n (exact, since the conjugate root contributes only from t^n on):
- beta^q_k(S/J_n) = [t^k] Lambda(t)^n (1-t)^{q-n};
- beta^q_k(S/I_n) = [t^k] Lambda(t)^n g(t) (1-t)^{q-n}, g = Lambda^2 / ((1-t) sqrt((1-t)(1+3t)));
- beta^q_k(I_n) = C(n-q+k-1,k) - beta^q_k(S/I_n), and likewise for J_n.
Rational parametrisation: t = w(w-1)/(w^2-w+1), 1-t = 1/(w^2-w+1), Lambda = w/(w^2-w+1), g = w^2/(2w-1).
With q = cn, k = kappa n the integrand is exp(n Phi), Phi(w) = (1-kappa) log w - kappa log(w-1) - (c-kappa) log(w^2-w+1);
saddles are the roots of a cubic. Negative beta come from a complex-conjugate saddle pair (oscillation).

Heuristic thresholds (complex-saddle height = free term C(m+k-1,k) for ideals, = real saddle for quotients):
- ideals: c_I = 0.7842408, binding kappa = 0.2396 (first negative k at q = h+1 is ~0.223 n in the data);
- quotients: c_Q = 0.4381987, binding kappa = 0.1647 (first negative k ~0.151 n in the data).
Data agree: best linear fits (LP, 500 <= n <= 3019): c = 0.784232 (I), 0.784226 (J), 0.438191 (S/I), 0.438192 (S/J);
h(n) - c n has no log n drift (fitted coefficient |a| < 0.03 on n <= 2000).

No exact Beatty formula: h(n) = floor(cn + d) is infeasible for all four sequences on [500, 3019]
(best LP slack -0.010 (I), -0.024 (J), -0.008 (S/I), -0.016 (S/J); S/I was still feasible on [500, 2000]).
Residuals fluctuate by a few hundredths of a unit, from the oscillating phase. So the exact formula is h(n) = floor(c n + d + e(n)) with small bounded e(n);
c is defined by a transcendental saddle equation.

## 5. Conjectures 3.16(1,2) and 3.17

- hdepth(S/I_n) - hdepth(S/J_n) in {0,1} and hdepth(I_n) - hdepth(J_n) in {0,1}: true for all n <= 3019.
- Mechanism: path and cycle differ only by the factor g. At the complex saddle w_c the ideal threshold shifts by
  delta_I = log|g(w_c)| / (d gap/dc) = 0.1546 (in units of q); the quotient threshold shifts by
  delta_Q = (log|g(w_c)| - log g(w_r)) / (d gap/dc) = 0.3584. With h_X ~ floor(q*_X) and c irrational,
  h(path) - h(cycle) = floor(x + delta) - floor(x), so it is in {0,1} and equals 1 with density delta.
- Predicted equality densities: ideals 1 - 0.1546 = 0.8454; quotients 1 - 0.3584 = 0.6416.
  Conjecture 3.17 claims 5/6 = 0.8333 and 2/3 = 0.6667.

Observed equality frequencies (blocks of 500):

| n range | quotients equal | ideals equal |
|---|---|---|
| [3, 500] | 0.6446 | 0.8253 |
| [501, 1000] | 0.6520 | 0.8460 |
| [1001, 1500] | 0.6460 | 0.8380 |
| [1501, 2000] | 0.6380 | 0.8540 |
| [2001, 2500] | 0.6400 | 0.8600 |
| [2501, 3000] | 0.6380 | 0.8560 |
| all n <= 3019 | 0.6430 | 0.8465 |
| 1000 <= n <= 3019 | 0.6406 | 0.8520 |
| prediction | 0.6416 | 0.8454 |
| Conjecture 3.17 | 0.6667 | 0.8333 |

Verdict: the quotient density 2/3 is contradicted by the data (every block of 500 from n = 501 is 0.638-0.652; 2019 values with n >= 1000 give 0.6406) and by the
prediction 0.6416. The ideal density 5/6 is not supported: blocks range 0.838-0.860, n >= 1000 gives 0.8520 and the prediction is 0.8454.
Both 3.17 statements look false; the true limits are probably the transcendental constants above.
Proof gap: the saddle analysis is heuristic. A proof needs (i) the coefficient asymptotics uniformly in kappa,
(ii) the contour relevance of the complex pair, (iii) equidistribution of q*_J(n) mod 1.
