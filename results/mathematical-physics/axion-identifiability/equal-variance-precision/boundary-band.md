# Sharp boundary-band statistical speed

Keep the independent even aperture, equal-variance, calibrated relative gain model of [the fixed-band note](fixed-positive-band.md), with the same local smooth perturbation slack and nonzero bounded Poisson rates. Suppose the allowed squared inverse-energy coordinates fill (0,b] or [0,b], with arbitrarily small positive coordinates available. With dose T, even allowing adaptive measurement selection, the minimax RMS for squared mass is
        Θ( (log T / log log T)^2 / sqrt(T) ).
This is sharper than the T^(-1/2+o(1)) form, and is distinct from [the fixed-band note](fixed-positive-band.md)'s larger subpolynomial penalty for a fixed band bounded away from zero. It does not rely on an actual measurement at zero.

## Preset upper

Use m+1 shifted Chebyshev extreme nodes (including endpoints) on [a_m,b], with a_m=b/(m+1)^2. In normalized coordinates y∈[-1,1], the derivative of the interpolation polynomial at the external y0<−1 has weights l_i'(y0) of alternating signs: differentiate the product form of each cardinal polynomial; at any point to the left of all nodes the factors in each numerator derivative summand have common alternating sign, and the denominator sign alternates with node index. Since the Chebyshev T_m has alternating values at exactly these nodes (with a possible global sign), the absolute weight sum equals |T_m'(y0)|. Here −y0=cosh α with α=O(1/m); hence m sinh(mα)/sinh α=O(m²). The affine rescaling is bounded independently of m. (If zero is allowed, send a_m to zero or retain the positive choice.)

Choosing time proportional to the absolute weights gives derivative RMS O(m²/√T) before bias. The Taylor bound on the rates and reproduction of polynomials through degree m give bias ≤C m²(Kb)^(m+1)/(2m+2)!, so m=ceil(c log T/log log T), c>1/4 fixed, makes bias negligible. Use the variance-canceling relative-gain-corrected derivative ratio and guard the inversion as in [the common reduction](README.md). This uses only prescribed positive x-values.

## Matching adaptive lower

Compare s0 and s=s0+δ, starting with common smooth even f0 and passing to pressure-wise exact dilation as in [the fixed-band note](fixed-positive-band.md). It reproduces both old spectra but changes variance by O(δ). Fix a normalized even bump b0 and a translation budget inside the local positivity slack. At each pressure let B=2|s-c_j|√b, so B stays in a compact positive interval, h=h0/m, and
      Y_h(t)=(2 cos(ht)−(1+cos(hB)))/(1−cos(hB)).
This takes [0,B] to [-1,1], Y_h(0)=1 and Y_h''(0)=−2h²/(1−cos(hB)), bounded above in absolute size and away from zero. Define
      eta_hat(t)=b0_hat(t)[T_m(Y_h(t))−1]/[−m²Y_h''(0)].
Its mass is 0 and its moment of order two is 1, since T_m'(1)=m². Its absolute transform is at most C/m² on the full band. On the spatial side, the numerator polynomial corresponds to convolution of signed translation measures. Their norm is at most (C m²)^m by the Chebyshev recurrence, and after convolution with b0 the support is confined to the fixed slack interval and every fixed smoothness norm satisfies the same bound up to constants. Thus prescribing exact variance by adding O(δ) eta alters any observed rate by only O(δ/m²). Choose m=floor(c log T/log log T) with 0<c<1/4 and δ=κ m²/√T. Then δ(Cm²)^m=o(1), so both perturbed laws remain inside the class with exact equal known variance. Relative gain and offsets are kept fixed. Positive rates and the adaptive Poisson KL chain rule give total KL ≤Cκ²; two-point testing gives the stated lower bound. If derivatives of finitely many orders are bounded, smallness holds simultaneously for those prescribed bounds with slack. No lower bound is claimed under calibrated full aperture or shared shape across pressures.

## Instrument scope

The upper uses x as small as b/(m+1)^2, not x=0, but requires that increasingly small x be accessible as dose grows. A genuine instrument with a fixed maximum physical energy cannot meet this indefinitely when x is squared inverse energy. That instrument stays in the strictly positive-band setting of [the fixed-band note](fixed-positive-band.md). Nothing here demonstrates a detector response or axion signal.

