# B-BC-3 numerics to n = 10^5 (and q*(n) to n = 10^7): hdepth of path and cycle edge ideals

Problem: arXiv:2411.10844 (Bordianu, Cimpoeaş), Conjecture 3.17. I_n and J_n are the edge ideals of the path and
the cycle on n vertices. The conjecture says the density of {n : hdepth(S/I_n) = hdepth(S/J_n)} is 2/3 and the density
of {n : hdepth(I_n) = hdepth(J_n)} is 5/6.

Status (2026-12-23): numerical evidence, not a proof. All four hdepth sequences were computed for every n ≤ 100000.
The method is contour quadrature with an a posteriori error estimate. Any sign the estimate cannot settle is computed
with exact integers. Exact checks were run at sampled n (Section 2). The real crossings q*(n) were computed at 642 values
of n up to 1.024·10^7. Both densities come out away from the conjectured values:

| density of equality | Conjecture 3.17 | blocks of 10^4, n ∈ (10^4, 10^5] | limit from the crossings, 1 − δ |
|---|---|---|---|
| quotients S/I_n, S/J_n | 2/3 = 0.66667 | 0.64162 ± 0.00014 | 0.6416 ± 0.0003 |
| ideals I_n, J_n | 5/6 = 0.83333 | 0.84524 ± 0.00008 | 0.8454 ± 0.0001 |

Here δ is the limit of q*(path) − q*(cycle) (Section 4). These figures match the saddle-point predictions in
B-BC-1/numerics.md (0.6416 and 0.8454). The data contradict both statements of Conjecture 3.17. The quotient frequency
is 0.025 below 2/3 in every block of 10^4. The ideal frequency is 0.012 above 5/6 in every block.

## 1. Method

### 1.1 Single-coefficient formulas (new, checked)

Substitute t = w(w−1)/(w²−w+1) and w = 1+u in the B-BC-1 representation. This gives dt/dw = (2w−1)/(w²−w+1)², and the
factor g of S/I cancels. For integer or real q, with p = q+1−k and m = n−q:

- β^q_k(S/I_n) = [u^k] (1+u)^{n+1−k} (1+u+u²)^{−p} = [u^k] (1+u)^m (1−u²)^p (1−u³)^{−p}
- β^q_k(S/J_n) = [u^k] (1+u)^{n−1−k} (1+2u) (1+u+u²)^{−p}
- β^q_k(I_n) = C(m+k−1,k) − β^q_k(S/I_n), and β^q_k(J_n) = C(m+k−1,k) − β^q_k(S/J_n)

Checks: sympy series against the B-BC-1 polynomial recurrence for n = 7, 10, 13 and all q ≤ n−1; exact1.py self-test
(all four modules, n ∈ {5, 9, 30, 61, 79}, all q ≤ n−2, all k ≤ q). The real-q extension used for q*(n) is the same
formula with real exponent p. It agrees with Σ_j (−1)^{k−j} C(q−j,k−j) α_j, which is a polynomial in q.

Exact single coefficients (exact1.py) use the recurrence for e_j = [u^j](1+u)^M(1−u²)^p,
(j+1) e_{j+1} = M e_j − (M+2p−j+1) e_{j−1}, followed by β = Σ_i C(p+i−1,i) e_{k−3i}. Each step is exact integer arithmetic.
Cost at n = 10^5: 0.75 s (quotient) and 1.5 s (ideal) per coefficient.

### 1.2 Quadrature (quad.py)

β_k = (1/2π) ∫_0^{2π} exp(G0(u) + k Z(u)) (1 − i L'(θ)) dθ on the contour u = exp(L(θ) + iθ), where
G0 = (n+1) Log(1+u) − (q+1) Log(1+u+u²) [+ Log(1+2u) − 2 Log(1+u) for the cycle] and Z = Log(1+u+u²) − Log(1+u) − Log u.
The logarithms are continued along the contour. The saddle points are the roots of a cubic.

- Ideals (q ≈ 0.784n): the circle |u| = |u_c| through the complex saddle pair. The real saddle near u = −2.27 plays no part.
- Quotients (q ≈ 0.438n): a star-shaped contour L = A + B tanh(2(cos θ − cos θ_c)). It passes through the real saddle
  u_r ≈ 1.9 (beyond |u| = 1), crosses to the inside of |u| = 1 at θ_c = arg u_c through the complex saddle u_c, and stays
  inside |u| < 1 near e^{±2πi/3}. No circle works here: the best circle loses e^{0.011n}.
- Trapezoid rule with N nodes, N doubled until resolved. Nodes below the block maximum minus 45 nats are skipped, with a
  bound. Exponentials are formed by re-anchored cumulative products in blocks of k.
- Error estimate per k: |T_N − T_{N/2}| + rounding (1e-14 + 1e-13·n relative, for exponents of size n) + skipped-node bound.
- Safeguards: a resolution test on Re d(log integrand)/dθ, which stops narrow peaks from hiding between nodes; a loss test
  (contour maximum minus the largest saddle height must be ≤ 25 nats); a test that the contour does not enclose
  e^{2πi/3}. A block that fails a safeguard gets error = ∞, and its k are computed exactly.
- Normalisation: ideals are reported as β/C(m+k−1,k), with C from an mpmath anchor plus a float cumulative sum.
  Quotients are reported as β/exp(contour maximum).

Accuracy check against exact integers (n = 3019, q = h, every k): ideals match for all 5 ≤ k ≤ q with error ≤ 2e-9
relative to C. Quotients match wherever the estimate is finite. The estimate is ∞ in two zones: κ = k/n ∈ [0.115, 0.13],
where the saddle structure changes, and k close to q. Both zones are away from the binding window.

### 1.3 hdepth per n (hd_large.py)

hdepth = max{q : β^q_k ≥ 0 for all k ≤ q}. The good set is closed downward, since β^{q−1} is the prefix sums of β^q.
For each n and module, starting from h(n−1):

- pass(h): every k in the window W(n) has β^h_k ≥ 0;
- fail(h+1): some k in W(n) has β^{h+1}_k < 0. This witness is a rigorous upper bound once its sign is exact.

W(n) = [round(κn) − w, round(κn) + w], with κ = 0.2393 (I, J) or 0.1647 (S/I, S/J), the binding κ of the saddle analysis.
The half-width is w = ⌈2.5√n⌉ + 20 for n ≤ 13157 and ⌈1.8√n⌉ + 20 above. Widening is automatic if any negative at h+1
falls in the outer 10% of W(n); it was never triggered. Undecided signs went to exact1.py: 80846 times, all at n ≤ 13157,
where W(n) reaches the κ ≈ 0.12 zone. There were none for n > 13157.

### 1.4 What is certified and what is not

- Proved by exact integers: for n ≤ 3019, all four values (B-BC-1, every k). At the 194 values n ∈ {3500, 4000, …, 100000}:
  the witness β^{h+1}_{k_w} < 0, so h(n) ≤ h exactly, and β^h_k ≥ 0 at the k of smallest quadrature margin. There were
  0 failures (verify_exact.jsonl). The closest calls for n > 13157 were also checked exactly (verify_tight.py, verify_tight.txt; Section 2).
- Full-range exact checks (every k ≤ q at q = h and h+1, B-BC-1 descent) at n = 4000, 6000, 8000, 10000, 12000, 15000
  (fullscan_exact.jsonl). Exact h equals the quadrature h for all four modules. Every negative at q = h+1 lies inside W(n),
  even with the narrower 1.8√n window. Outside W(n) the smallest margin is at k = 2 for ideals, β^h_2 = n − 1 > 0, ratio
  ≈ 43/n. For quotients, the local dip β_k/√(β_{k−20}β_{k+20}) is ≥ 1.0015 outside W(n): no oscillation is visible there.
- Full-range quadrature scans at q = h for n = 30000, 60000, 99999 (fullscan_quad.jsonl). Every decided k ∉ W(n) has
  β > 0. For ideals the smallest decided margin outside W(n) is 0.92–0.95, just outside the window. Undecided ranges:
  ideals k ≤ 0.007n and k ≥ 0.72n; quotients k ≲ 180, and κ ∈ [0.116, 0.126]. Three exact samples in each undecided
  range were all positive.
- Not proved: for general n, (a) the quadrature error estimate is a posteriori and not interval-rigorous; (b) the k outside
  W(n) are covered only by the checks above and by the saddle picture, in which the oscillating part decays like a
  Gaussian of width O(√n) around κn. So the lower bound h(n) ≥ h is not certified at every n. A rigorous version needs
  either interval quadrature with a Bernstein-strip bound, or a proof that β^h_k > 0 for k ∉ W(n), which is the
  asymptotics.md problem.

## 2. hdepth for 3 ≤ n ≤ 100000

Data: B-BC-1/hd2000.jsonl and hd4000.jsonl (n ≤ 3019, exact), hdL_main.jsonl (3020 ≤ n ≤ 100000).
Validation: hdL_val.jsonl recomputes 1000 ≤ n ≤ 3019 with hd_large.py, and all 2020 × 4 values equal the exact values.

- Steps h(n+1) − h(n) ∈ {0, 1} for all four sequences, n ≤ 10^5.
- h(I_n) − h(J_n) ∈ {0, 1} and h(S/I_n) − h(S/J_n) ∈ {0, 1} for all n ≤ 10^5: Conjecture 3.16(1,2) holds that far.
- Least-squares fits on n ≥ 10^4 (analysis_summary.txt): h + 1/2 = 0.78424076 n − 0.934 (I), 0.78424077 n − 1.089 (J),
  0.43819864 n − 0.631 (S/I), 0.43819865 n − 0.990 (S/J). The residual range is just over one unit, e.g. [−0.506, 0.514]
  for I. So h is floor(an + c) except where frac(an + c) is within the small fluctuation e(n) of Section 4.
- Closest calls for n > 13157, checked exactly (verify_tight.py). Smallest margin at q = h: I 2.1e-6 (n = 81823),
  J 2.4e-7 (n = 30427), S/I 6.5e-8 (n = 61736), S/J 4.5e-8 (n = 40509). Smallest |witness margin| at h+1: I 3.7e-6,
  J 5.2e-6, S/I 1.7e-7, S/J 2.6e-7. All exact signs agree. The estimated errors there are ≤ 1e-8.

## 3. Densities of equality

Frequencies of h(path) = h(cycle) in blocks of 10^4 (analysis_summary.txt):

| n range | quotients equal | ideals equal |
|---|---|---|
| [1, 10000] | 0.6407 | 0.8454 |
| [10001, 20000] | 0.6406 | 0.8449 |
| [20001, 30000] | 0.6420 | 0.8451 |
| [30001, 40000] | 0.6416 | 0.8449 |
| [40001, 50000] | 0.6417 | 0.8452 |
| [50001, 60000] | 0.6415 | 0.8454 |
| [60001, 70000] | 0.6420 | 0.8455 |
| [70001, 80000] | 0.6419 | 0.8455 |
| [80001, 90000] | 0.6416 | 0.8452 |
| [90001, 100000] | 0.6417 | 0.8455 |
| mean of the 9 blocks after 10^4 | 0.64162 ± 0.00014 (sd 0.00042) | 0.84524 ± 0.00008 (sd 0.00025) |
| all 10001 ≤ n ≤ 100000 | 0.64162 | 0.84525 |
| Conjecture 3.17 | 0.66667 | 0.83333 |

The error bars are the standard error of the block means. The sequences are deterministic and quasi-periodic, so this is
a scatter measure, not a probabilistic bound. There is no drift: the first and last blocks agree within 0.0011 and 0.0006.
The block spread (sd 0.0004 and 0.0003) is 60× and 40× smaller than the distance to 2/3 and 5/6.

## 4. Real crossings q*(n)

Definition (crossing_large.py): q*(n) = sup{q ∈ ℝ : β^q_k ≥ 0 for all integer k in W'(n)}, with
W'(n) = round(κn) ± (⌈1.5√n⌉ + 20) and β extended to real q by the u-form. It is found by regula falsi (Illinois) in
[h, h+1] to width ≤ 5e-10. The script also checks F < 0 on a grid of (q*, h+1].

Samples: three doubling ladders n0·2^j (n0 = 1250, 1251, 1252, j = 0..13, up to 10256384), and the runs
20000 ≤ n ≤ 20399 and 60000 ≤ n ≤ 60199. In all 642 samples, h(n) = floor(q*(n)) for all four modules. At n = 1.024·10^7
the binding k/n is 0.23955 (ideals) and 0.16473 (quotients).

Slopes, from (q*(2n) − q*(n))/n over the ladder pairs with n ≥ 6.4·10^5:

- a_I = a_J = 0.78424082 (spread 1e-9 across pairs: 0.7842408163 to 0.7842408185);
- a_SI = a_SJ = 0.43819868 (0.4381986752 to 0.4381986767).

These agree with the saddle constants c_I = 0.7842408 and c_Q = 0.4381987 of B-BC-1. The slope is the same for path
and cycle.

Offsets c, with q*(n) = a n + c + e(n). From −(q*(2n) − 2q*(n)), the mean over the 9 ladder pairs with n ≥ 1.28·10^6:
c_I = −0.9408, c_J = −1.0954, c_SI = −0.6356, c_SJ = −0.9946 (spread ±0.0013).

q*(2n) − 2q*(n) along the ladder n = 1250·2^j:

| n | I | J | S/I | S/J |
|---|---|---|---|---|
| 1250 | 0.9533 | 1.1067 | 0.6060 | 0.9522 |
| 2500 | 0.9039 | 1.0614 | 0.6157 | 0.9703 |
| 5000 | 0.9531 | 1.1111 | 0.6170 | 0.9628 |
| 10000 | 0.9230 | 1.0746 | 0.6361 | 0.9907 |
| 20000 | 0.9284 | 1.0812 | 0.6264 | 0.9932 |
| 40000 | 0.9306 | 1.0833 | 0.6328 | 0.9863 |
| 80000 | 0.9314 | 1.0832 | 0.6390 | 0.9967 |
| 160000 | 0.9325 | 1.0887 | 0.6301 | 0.9901 |
| 320000 | 0.9400 | 1.0952 | 0.6365 | 0.9900 |
| 640000 | 0.9411 | 1.0953 | 0.6348 | 0.9951 |
| 1280000 | 0.9421 | 1.0964 | 0.6370 | 0.9948 |
| 2560000 | 0.9398 | 1.0948 | 0.6348 | 0.9943 |
| 5120000 | 0.9408 | 1.0961 | 0.6362 | 0.9939 |

The doubling differences settle at about 3·10^5. For n ≥ 3·10^5 the ladders 1251·2^j and 1252·2^j give the same values to ±0.002
(crossing_summary.txt).

Fluctuation e(n) = q*(n) − a n − c (crossing_summary.txt, runs of consecutive n):

- Size: sd 0.0049 (I, J) and 0.0027 (S/I, S/J) at n ≈ 2·10^4; 0.0029 and 0.0017 at n ≈ 6·10^4. The ratio is about
  0.6 ≈ 3^{−1/2}, so e(n) = O(n^{−1/2}) is consistent. Over the ladder n ≥ 10^4, the residual sd is 0.003 or less.
- No dependence on n mod 2, 3 or 6: the class means of e(n) differ by ≤ 5e-4, and the class means of δ by ≤ 3e-4.
- It is quasi-periodic, not periodic. The largest spectral peaks are near 0.155–0.160 cycles per unit n (I, J; also
  0.315), and near 0.13, 0.265 and 0.395 (S/I, S/J); they move between n ≈ 2·10^4 and 6·10^4. Path and cycle have the
  same e(n) to within 1e-3 (same frequencies, sd of δ much smaller than sd of e).

Path − cycle shifts δ(n) = q*_path(n) − q*_cycle(n):

| sample | δ ideals (I − J) | δ quotients (S/I − S/J) |
|---|---|---|
| 20000 ≤ n ≤ 20399 | 0.15460 (sd 0.0011) | 0.35836 (sd 0.0023) |
| 60000 ≤ n ≤ 60199 | 0.15463 (sd 0.0007) | 0.35835 (sd 0.0020) |
| ladders, n ≥ 6.4·10^5 (15 values) | 0.15451 (sd 0.0002) | 0.35860 (sd 0.0008) |
| c_path − c_cycle (doubling) | 0.1546 | 0.3589 |
| saddle prediction (B-BC-1) | 0.1546 | 0.3584 |

Since 0 < δ < 1 and h = floor(q*): h(path) − h(cycle) = 1 exactly when frac(q*_cycle) ≥ 1 − δ(n). The fractional parts are
equidistributed: mean 0.505 on the runs, and the correlation of frac(q*_cycle) with δ is +0.03 (ideals) and −0.01
(quotients). The equality density is therefore 1 − lim δ:

- ideals: 1 − 0.1546 = 0.8454 ± 0.0001;
- quotients: 1 − 0.3584 = 0.6416 ± 0.0003.

The error bars cover the spread between the three samples. Both agree with the block frequencies of Section 3 within
2·10^-4. Within the samples, δ has no trend toward 1/6 or 1/3, the values Conjecture 3.17 would need.

## 5. Conclusion on Conjecture 3.17

The densities are 0.6416 (quotients) and 0.8454 (ideals), not 2/3 and 5/6. Exact data to n = 3019 had shown 0.6406 and
0.8520. Three independent pieces of evidence fix the limits to about 3·10^-4:

- block frequencies to 10^5;
- the shift δ of the real crossings, out to n = 10^7;
- the saddle constants of B-BC-1.

The proof gaps are listed in 1.4; their analytic side is the subject of asymptotics.md.

## Files and replay

PY=python3. Run from this folder. Each run is
time-limited and resumable; the full sequence is in run_chain5.sh.

```
$PY -I exact1.py                                            # self-test of the u-form, exact integers
$PY -I hd_large.py 1000 3019 hdL_val.jsonl 1500             # validation against B-BC-1 (3 min)
$PY -I hd_large.py 3020 100000 hdL_main.jsonl 1560          # repeat until n = 100000 (about 3.5 h of CPU in total)
$PY -I analyze_large.py hdL_main.jsonl > analysis_summary.txt
$PY -I verify_exact.py hdL_main.jsonl verify_exact.jsonl 500 3020 1500
$PY -I verify_tight.py
$PY -I fullscan_exact.py fullscan_exact.jsonl 4000 6000 8000 10000 12000 15000
$PY -I fullscan_quad.py fullscan_quad.jsonl hdL_main.jsonl 30000 60000 99999
$PY -I crossing_large.py cross_ladder.jsonl hdL_val.jsonl,hdL_main.jsonl <n0*2^j, n0 = 1250,1251,1252, j = 0..13>
$PY -I crossing_large.py cross_run20k.jsonl hdL_val.jsonl,hdL_main.jsonl 20000:20399
$PY -I crossing_large.py cross_run60k.jsonl hdL_val.jsonl,hdL_main.jsonl 60000:60199
$PY -I crossing_analyze.py cross_ladder.jsonl cross_run20k.jsonl cross_run60k.jsonl > crossing_summary.txt
```

hdL_main.jsonl fields per module X:

- hX: hdepth;
- wX: witness [k, margin] at h+1;
- sX: [min k, max k, count] of the negatives at h+1 in W(n);
- mX: [k, margin], the smallest margin at h;
- eX: the smallest margin on the window edges;
- xX: the number of exact fallbacks.

Logs: run_val.log, run_main*.log, run_cross.log, run_verify.log, run_fullscan_*.log. dens.py, diffs.json and run1500.log
are earlier files and were left unchanged. Machine note: the runs shared the CPU with other jobs, with load averages of
12 to 37.

Next test: interval-arithmetic quadrature (Bernstein-strip bound) for the window, plus a proof of positivity outside
W(n), would make h(n) rigorous for all n ≤ 10^5.
