# Is submarine-cable capacity concave in the launch power distribution?

Source of the gap: J. Cho et al., "Supply-Power-Constrained Cable Capacity Maximization Using Multi-Layer Neural Networks", arXiv:2002.09297, doi:10.1109/jlt.2020.2977569. The abstract conjectures "that the capacity surface is a concave function of the transmit signal power distribution". The body is more careful: nearly concave within the experimental conditions.

> This is the record of the first stage. Theorems C and D and the load-dependent examples were added later; see [PROOF.md](../PROOF.md).

## Result

In the standard linear chain model below:

1. The conjecture is true when the amplifier gain is flat.
2. It is false in general when the gain has ripple. Exact rational counterexamples exist for 2 channels and for 40 channels over 12 spans.
3. In dB power coordinates, capacity is concave on an explicit convex high-SNR region (Theorems A and B). Any local maximum in the interior of the Theorem B region (strict conditions) is the unique maximum over that region, up to common scaling. This gives a reason for the convergence the authors saw.

Item 2 does not refute the authors' statement about their own measured link, which has not been modelled here.

## Model, units, assumptions

- N identical spans, each followed by an amplifier with constant total output power P (W), signal plus ASE.
- Relative power gain of channel k per span: a_k > 0, dimensionless. **The gain shape is fixed**: it does not change with loading or pump inversion. A real EDFA's shape does change.
- Input-referred ASE per 50 GHz bin, after span loss: c = n L / P, dimensionless. Bins without signal still carry ASE.
- No Kerr nonlinearity, no Raman tilt.
- p_k = launch power / P, with sum p = 1.
- C = sum_k ln(1 + SNR_k), nats per symbol per polarisation. The factor 2 R_s / ln 2 does not affect concavity.

Provenance of numbers, from the paper: 12 spans, about 16.5 dB span loss, 40 channels of 50 GHz with 39 empty slots, 13 dBm output, noise figure 4.5 to 5 dB (4.75 used). These give c = 4.2846e-5. The paper reports single-EDFA excursions up to 2.5 dB. The smooth gain profiles used here are test shapes, not measured ones.

## Lemma 1 (exact reduction)

For all p in the simplex, SNR_k = p_k / l_k(p) with l = M p and every M_kj > 0.

Proof. Let G_i be the product of the first i common amplifier factors and s_i = 1/G_i, s_0 = sum p. After amplifier i, signal k has power G_i a_k^i p_k. ASE added before amplifier l has power c a^(i-l+1) G_i s_(l-1) in a bin of gain a. Total power equal to 1 gives

s_i = sum_k a_k^i p_k + sum_(l<=i) c [sum_bins a^(i-l+1)] s_(l-1).

By induction s_i is linear in p with positive coefficients. At the output, SNR_k = p_k / (c sum_(l=1..N) a_k^(1-l) s_(l-1)(p)). QED

As a function of p in the positive orthant, F(p) = sum ln(1 + p_k/(Mp)_k) is homogeneous of degree 0, so the constraint sum p = 1 is only a normalisation.

**Flat gain.** If all a are equal to 1, l_k(p) is a constant times sum p, so it is constant on the simplex and C is a sum of concave functions. The conjecture holds.

## Counterexamples in linear power

Concavity implies F(mid)^2 >= F(p) F(q), where F = prod(1 + SNR_k) and mid = (p+q)/2. `verify.py` computes F in exact fractions from the span-by-span recursion, not from Lemma 1.

| Case | F(mid)^2 / (F(p)F(q)) |
|---|---|
| K=2, a=(3/2, 1), N=12, c=1/500, p_1 = 1/4 and 19/20 | 0.977862 |
| K=40, N=12, c=4.2846e-5, narrow 1.5 dB gain peak, no empty slots | 0.239273 |
| Same, with ASE in 39 empty slots | 0.249316 |
| Control: flat gain, same p and q as the previous row | 24.424 (no violation) |

In the 40-channel cases the 4 channels at the gain peak have relative weight 40 in p and 300 in q; the others have 100. The gain values are rational, rounded to 1e-4.

Floating-point Hessians also show positive curvature at some points for a 1.0 dB peak. No violation was found at 0.75 dB per amplifier or below; that is sampling, not proof.

## Theorems in dB power

Let u = ln p, s_k = ln SNR_k, g_k = SNR_k/(1+SNR_k), W_kj = M_kj p_j / l_k (rows sum to 1). For a direction d, let m_k and Var_k be the mean and variance of d under row k of W. Since s_k = u_k - logsumexp, s_k is concave in u, with slope d_k - m_k and second derivative -Var_k. Hence

d' H d = sum_k g_k [ (d_k - m_k)^2 / (1 + SNR_k) - Var_k ].

Superlevel sets {SNR_k >= t_k for all k} are convex in u.

**Theorem A.** C is concave in u on {(1 + SNR_k)^2 >= 1 + 1/M_kk for all k}.

Proof. Put w = W_kk = M_kk SNR_k. By Cauchy-Schwarz over j != k, (d_k - m_k)^2 <= (1-w) E_k(d - d_k)^2 = (1-w)[Var_k + (d_k - m_k)^2], so (d_k - m_k)^2 <= Var_k (1-w)/w. Each term is nonpositive if 1/w - 1 <= 1 + SNR_k, that is SNR_k (2 + SNR_k) >= 1/M_kk. QED

**Theorem B.** Suppose r v_k q_j <= M_kj <= v_k q_j for some positive v, q and r in (0,1]. Then C is concave in u on {SNR_k >= S for all k} whenever

- 1 + S >= 2(1-r)/r, and
- S(1+S) >= 2 / (K r^2 min_k M_kk).

Proof. Let pi_j = q_j p_j / sum(q p), with mean mu and variance V of d under pi.

1. l_k <= v_k sum(q p), so W_kj >= r pi_j. Write row k as r pi + (1-r) R. The variance of a mixture gives Var_k >= r V + (r/(1-r)) (m_k - mu)^2. For r = 1, m_k = mu.
2. (d_k - m_k)^2 <= 2(d_k - mu)^2 + 2(m_k - mu)^2. The first condition makes the total coefficient of (m_k - mu)^2 nonpositive.
3. What remains is at most 2 sum_k t_k (d_k - mu)^2 - r V sum_k g_k, with t_k = g_k/(1+SNR_k). The first sum is at most V max_k(t_k/pi_k).
4. l_k >= r v_k sum(q p) gives SNR_k <= pi_k/(r v_k q_k). So t_k/pi_k <= 1/((1+S)^2 r v_k q_k) <= 1/((1+S)^2 r min M_kk), using v_k q_k >= M_kk.
5. sum g_k >= K S/(1+S). The second condition then makes the bound nonpositive. QED

If the second condition is strict, the form vanishes only when V = 0, that is d constant, which is a common rescaling. So a critical point in the interior of the region is the unique maximiser over the region, up to scaling.

## Checks

- Lemma 1 against direct simulation: exact equality in rational arithmetic.
- Hessian formula against finite differences: 3.3e-8.
- 11,957 random points in region A and 5,944 in region B: no violations. The same run found 6,383 non-concave points outside both regions, so the test can detect failure.
- Paper-like link, `../link_table.txt`: for tilt and peak from 0 to 1.5 dB per amplifier, the numerical optimum lies in region B in all 12 cases. Tightest: 1.5 dB peak, minimum SNR 12.52 dB against a threshold of 12.34 dB. Six random starts agreed within 1e-13 bits. Region A covers the optimum only up to 0.5 dB. These are floating-point results.

## What is not proved

- Uniqueness of the maximum over the whole simplex. Theorem B covers only its region; multiple maxima were neither found nor excluded.
- Anything for gain shapes that depend on loading, or with Kerr nonlinearity.
- No proof assistant or outside reviewer has checked the proofs.

## Prior work and novelty search (2026-12-22)

- Perin, Kahn et al., arXiv:1803.07905, already state that a richer version of the problem (EDF length also optimised, gain dependent on allocation, Kerr noise) is "not convex", and argue local concavity. They give no counterexample for the fixed-gain chain. The idea that such problems can be non-convex is therefore not new.
- Roberts, Kahn, Boertjes, doi:10.1109/jlt.2016.2569073, treat channel power allocation as a convex problem. Only its metadata was checked. Log-power convexity at high SNR is a known technique.
- Yankov et al., arXiv:2106.03639 (multi-span, non-flat gain): no concavity statement found by text search.
- GitHub code, repository and issue searches: no solution found. Zenodo API, four queries: no relevant record. 21 citing papers listed by OpenAlex: titles screened, most not read. Not obtained: Bononi et al. 2021 (doi:10.1109/JLT.2021.3091286), "On Sparse Gain Flattening", and "Pump-Constrained Capacity Maximization".

So: no prior solution found, which is weaker than showing none exists.

## Failed attempts

- arXiv:2611.20479 Conjecture 1 (absorption bounds for a coated conducting sphere): already solved publicly in OpenRSI-Foundation/physics-commons issue 2053. Dropped.
- arXiv:2008.09551 (strongest column): n <= 3 already proved in Lean on GitHub. No proof found for n >= 4; numerical search for n = 4 to 6 found no counterexample. Dropped.
