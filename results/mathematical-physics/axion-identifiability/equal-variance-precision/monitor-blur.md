# what spatial blur can and cannot hide

The aperture monitor of [the mask monitor](moment-monitor.md) sees the law of Y=Z+U instead of the science law of Z, with independent finite-variance blur U at each pressure. The monitor still obeys the separately certified affine mask rate transfer, and a known support envelope contains Y, allowing the same moment masks. Variances below are spatial variances, not the doubled difference variance used in the science transform.

## Independently bounded blur variance

If v_j=Var(U_j) is known, subtract it from the mask-derived Var(Y_j) to get Var(Z_j). If each v_j is known only within τ, this yields O(τ+C^(-1/2)) calibration RMS, and combining the variance-ratio note’s guarded slope inversion with the science rates gives O(τ+C^(-1/2)+r_science(S)) in the corresponding ideal model. Compact positive variance guards prevent the ratio from being singular.

The τ floor is unavoidable on a smooth compact subclass that permits independently varying blur laws. Fix an interior mass s0 and a common even smooth compact density f0. At an alternate mass s1=s0+δ, take science law f_j^1=D_(d_j) f0 (d_j=|s0−c_j|/|s1−c_j|) and original science law f_j^0=f0. This leaves both entire science spectra identical. Choose an even smooth compact extra density η_j with slack. Set the blur laws in the two worlds to
       U_j^0 ~ f_j^1 * η_j,     U_j^1 ~ f_j^0 * η_j.
The two complete observed monitor laws are identical by commutativity of convolution:
       f_j^0 * f_j^1 * η_j.
The blur variances differ by O(|δ|); take the nominal values from world 1, use δ proportional to τ and choose supports with slack. Thus absolute gains, arbitrary monitor masks, arbitrary adaptive measurement ordering and even perfect knowledge of the blurred laws cannot distinguish these two mass values when the blur variances may differ independently. This is a joint exact alias, not a modeling error bound only. Compact smooth laws and independence of blur and science draw are preserved by the construction. It does not show a floor when the blur law is calibrated or rigorously shared.

## A shared unknown blur cancels with calibrated absolute science gains

If both monitor channels have the same unknown blur variance v, their monitor variance difference W=Var(Y_−)−Var(Y_+) equals the difference of true aperture variances even when the profiles differ. Assume in addition both absolute science gains A_j are known. With exact spectra, define q_j=−R_j'(0)/(4 A_j)>0, which equals Var(Z_j)(s−c_j)^2 by the cosine expansion. The mass is the unique solution in the strict bracket of
        q_-/(s−c_-)² − q_+/(c_+−s)² = W.
The left-hand derivative is −2q_-/(s−c_-)³−2q_+/(c_+−s)³, strictly negative and uniformly bounded away from zero under compact guards. Thus the solution is uniformly Lipschitz in the measured scalars on the compact mass prior, with projection at its endpoints. Using the earlier derivative-rate upper and independent moment-mask variances gives O(r_science(S)+C^(-1/2)), now without a blur variance calibration. If the differential blur variance is merely bounded by τ an additive τ upper follows. Relative gain alone does not determine the absolute q_j scale in this argument; when W=0, equal true variances can instead be used as in [the common reduction](README.md). We do not infer a real detector PSF, a CAST capability, or any of these transfer assumptions from available data.

