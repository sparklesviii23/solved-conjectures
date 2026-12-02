# noisy auxiliary variance calibration and dose allocation

Take the ideal two-pressure receiver of [the variance-ratio note](variance-ratio.md). The independent field profiles can vary and their variance ratio θ=ν_-/ν_+ lies in a fixed guarded interval around 1 with nonempty interior. The relative science gain is calibrated. Science dose is at most S. Separately allow calibration dose at most C, where each unit of calibration measures, conditionally independently of science counts given the parameters, a Poisson rate B+Aθ with known slope A>0 and bounded positive rate (or an equivalent regular scalar monitor with the same RMS and local KL properties). No known instrument is asserted to supply this channel. For asymptotics assume both budgets large and the same profile deformation slack used in [the variance-ratio note](variance-ratio.md).

## Separate budgets: sharp result in the boundary-access band

With access to arbitrarily small positive squared inverse energy, the optimal worst-case mass RMS is
   Θ( C^(-1/2) + S^(-1/2)(log S/log log S)^2 ).
This holds even allowing adaptive interleaving and adaptive energy selection under the separate dose caps.

Upper: estimate θ from the auxiliary rate, truncate to its compact guard and take RMS O(C^(-1/2)) by the Poisson variance formula. Independently estimate the gain-corrected slope ratio R from S science dose using the [the boundary-band note](boundary-band.md) extrapolation design. Divide R by θ and invert the detuning ratio; all inversions are uniformly Lipschitz after guarding. The error decomposes as stated. No extrapolation approximation interacts with the auxiliary calibration errors.

Calibration lower: choose the local exact pressure-wise dilation family of [the variance-ratio note](variance-ratio.md) with identical science spectra and fixed gains/offsets. Its ratio θ(s)=r(s0)/r(s) varies smoothly with derivative bounded near the fixed interior point, so two masses separated by δ=κ/√C have calibration-rate difference O(δ). Adaptive joint Poisson KL is bounded by O(Cδ²), because science observations have identically the same rates in both worlds and expected accumulated calibration dose is at most C. Small κ gives a two-point Ω(C^(-1/2)) bound. Science lower: use the equal-variance hard pair of [the boundary-band note](boundary-band.md), so the calibration rate is identical. The chain rule similarly reduces to at most S science dose and gives the optimal statistical lower of [the boundary-band note](boundary-band.md). The maximum of these two lower bounds equals their sum up to constants. For fixed or moving positive bands, use the corresponding calibrated statistical envelopes of [the fixed-band note](fixed-positive-band.md) and [the moving-band note](moving-band.md) in place of the boundary rate.

## How much calibration is actually needed?

Let T be total dose and plan S=T−C. Set L=log T/log log T. In the boundary regime a calibration budget C of order at least T/L^4 is necessary and sufficient not to spoil the optimal RMS order, as long as S remains a fixed positive fraction of T. In particular C can be sublinear. For C≫T/L^4 and C=o(T), calibration noise is negligible relative to the science uncertainty scale.

For an illustrative variance proxy a L^4/S+b/C with a,b>0 and L regarded as fixed at the total T, minimizing under S+C=T gives C/S=√(b/a)/L². This is a recommended split for that proxy, not a sharp minimax constant or a mandatory optimal allocation for all hardware. In other bands the analogous sufficiency condition for negligible calibration noise is C^(-1/2) small relative to the science RMS at T−C. Assumptions of a calibrated separate sensor, comparable budgets and stable shared interpretation of θ are design requirements, not verified historical apparatus facts.

