# Unequal within-block timing is charged by variance and mean mismatch

Continue the ideal edge-pilot experiment with a compact broad detuning guard |delta|<=H<pi/2, common aperture and guarded G,t. Within each fine block b, the normalized observation time law is allowed to be different for different fixed frequency settings and independent pilot shares. The counts are independent Poisson with integrated rates as dictated by these exposure laws and deterministic detuning trajectory; no jitter timestamps are supplied to the estimator. This is an averaged-rate experiment with fixed sensing-time profiles, not an instrument claim.

Write mu_(b,s) and sigma_(b,s)^2 for the temporal mean and variance of the detuning under any setting/share s in block b. Fix a representative beta_b in the guard, such as the block-wide exposure-weighted temporal mean; it is only a comparison variable, not needed by the estimator. Let
    ell_b = sup_s (|mu_(b,s)-beta_b| + sigma_(b,s)^2).
For known coarse groups g of fine blocks, let m_b>=1 be exposures, N their sum, M the minimum group exposure, W_g the group exposure fraction, and d_g the range of beta_b within its group. For every fixed integer r>=1 the independent-share local-anchor estimator (Pass498) has RMS for common G,t bounded by
    C_r [ N^(-1/2) + (log N/M)^(r/2)
          + sum_g W_g min(1,d_g^r) + sum_b (m_b/N) ell_b ].
The measurement settings stay fixed and bandwidth is O_r(log N). No lower bound is claimed beyond the known exact aliases for unrestricted unresolved jitter in their own model.

**Reduction at each setting, not replacement of the count law.** For |z|<=2 and E_s meaning its actual observation time law,
    | E_s exp(i z delta) - exp(i z beta_b) |
      <= |z| |mu_(b,s)-beta_b| + z^2 sigma_(b,s)^2/2.
This follows by centering at the setting mean and using the second-order exponential Taylor bound, then comparing the two mean phases. The real nominal Fourier rate error is O(ell_b) uniformly in frequency by the fixed total variation of the signed aperture measure. An additive constant background is unaffected; its original treatment remains unchanged. Poisson means and their count variance are computed from the actual integrated rates; the uniform rate guard persists by averaging.

All linear masks with bounded Fourier l1 envelopes therefore have expectation perturbed by O(ell_b), even with timing depending on setting and share. Using independent copies with potentially different expectations in the fixed-order polynomials does not break the bound: replacing each factor mean by the representative-model factor, one at a time, changes the expected product by O_r(ell_b). Uniform mean and second moment bounds still hold because the Ahat guard and r are fixed. The same deterministic signed Fourier allocations yield block variance O_r(1/m_b) conditional on the independent anchor and modulus samples, since each actual Poisson rate is bounded. The pooled squared edge estimates similarly give Ahat RMS O(N^-1/2 + sum_b (m_b/N)ell_b), as the compact clipping and square-root transformations are Lipschitz.

In group g, the coarse anchor changes by O(bar_ell_g), where bar_ell_g is the exposure-weighted average of ell_b within the group. The high-probability concentration of the raw coarse anchors (with respect to their actual means) is unchanged because it uses only the bounded rates. If d_g+bar_ell_g and the error term are small, the estimated phase can be compared with the representative group phase at cost O(d_g+bar_ell_g+sqrt(log N/M)). Otherwise the clipped Taylor correction remains bounded and the estimate for that group has a bounded deterministic bias. Exactly as in Pass498, its Taylor bias is bounded by
    C_r [min(1,d_g^r)+min(1,bar_ell_g^r)+(log N/M)^(r/2)+exp(-cJ)].
Because min(1,u^r)<=u, averaging the new middle term costs at most sum_b (m_b/N)ell_b. Renewal or stochastic assumptions on the trajectory are not used. If all settings have the same normalized observation law within a fine block, choose beta_b as their common mean and ell_b is simply the within-block variance. Exact mean agreement suffices; identical time profiles are not required.
