# Heterogeneous block exposures and a bias-aware pooling rule

In the same ideal experiment, allow known unequal exposures m_b>=1 of total N and choose a deterministic degree P_b>=1 separately per block. Use a common independent edge-modulus estimate and sideband mask resolution J=Theta(log N). On the good common edge-modulus event, conditional block biases after extracting the common O(|Ahat-A|+N^-1/2) error are bounded by b_b=C rho^(P_b), and independent block-estimate variances are bounded by v_b=V_{P_b}(m_b) from the interpolation result. If m_b>=C_0 P_b, substitute the sharper C/m_b from Pass496. Frequencies and allocations still depend only on known times and model constants. For any deterministic weights w_b>=0 with sum one, clipped RMS is bounded by
    C N^(-1/2) + sqrt[(sum_b w_b b_b)^2 + sum_b v_b w_b^2]
with constants incorporated in b_b,v_b. The bandwidth is O(log N + max_b P_b). This is a guarantee for this design, not an optimal-experiment lower bound.

Here is a closed form minimizing the displayed squared envelope over the weights. Find the unique lambda>=0 solving
    lambda = sum_b b_b (1-lambda b_b)_+ / v_b.
The right side is continuous, nonincreasing and bounded. If all b_b are zero choose lambda=0; otherwise the root is positive. Then use
    w_b = ((1-lambda b_b)_+/v_b) / sum_d ((1-lambda b_d)_+/v_d).
The stationary conditions are v_b w_b+ b_b sum w_d b_d = kappa on active coordinates and at least kappa otherwise; substituting the defining equation gives precisely these conditions with kappa reciprocal to the denominator. The positive definite quadratic is strictly convex, so the conditions certify the optimum. The optimum squared envelope equals kappa, by multiplying the active conditions by the weights and summing. The formula can be computed without a continuous optimizer: sort b_b, try the active prefixes, and solve lambda=(sum b_b/v_b)/(1+sum b_b²/v_b) on the consistent prefix. A block with a particularly crude truncation can receive weight zero even if its raw variance bound is small.

For a simple shot-noise corollary, if blocks with m_b>=C_1 log N together supply a fixed positive fraction of N, ignore the rest and use P_b=Theta(log N) on those blocks, with weights proportional to exposure. The resulting RMS is O(N^-1/2), regardless of the shift sequence or the number of short blocks. In the original equal-exposure case this does not improve the required constant in front of log N; the gain is a controlled and reproducible tradeoff across heterogeneous exposures.
