# Keep the weak sideband, discard the ordinary daily signal

This matched synthetic test uses two receivers at opposite longitudes and 45° latitude; one simulated resolved cold-stream line near 100 MHz, 360 or 1,080 paired epochs with randomized sidereal phase; independent 1 mHz Gaussian centre noise per receiver; 4,000 trials (seed 8831). Each fit has differential offset, linear drift and both pure sidereal quadratures. Run python notch.py with NumPy.

## Why the weaker signal matters
For a circular orbit and fixed pair, the mass-bearing term at opposite longitudes is F/c² times 2 o·r, where o is orbital velocity, r is rotational velocity at one site and F is rest frequency. With velocity magnitudes A, R, obliquity epsilon, sidereal angular frequency w and annual angular frequency O, directly expanding the dot product gives coefficients proportional to 1+cos(epsilon) at w−O and cos(epsilon)−1 at w+O. Their magnitude ratio is tan²(epsilon/2), about 4.30%. The lower frequency is approximately ordinary mean solar-day frequency. Adding both quadratures at the lower frequency leaves the upper frequency as an identifying signal in the noiseless circular model whenever tilt, spin speed and orbital speed are nonzero and the sampled design resolves the frequencies. The primary simulation uses eccentricity 0.0167, so the lower notch also retains additional eccentric harmonics.

## Results
In the primary 360-pair simulation, fitting all mass-bearing frequencies gave 0.50% RMS with no extra differential drift. A 20 mHz peak differential sinusoid at the lower frequency biased that fit by 84.8%. Fitting out the lower frequency removed this modeled bias to numerical precision, but mass error rose to 10.93% RMS whether the pure injected sinusoid was present or not. Removing both primary sidebands gave 30.08% RMS and removed all mass information in the circular control.

The lower notch is not protection from seasonally varying daily drift. If the lower sinusoid has amplitude modulation at 2O, multiplication creates a component at w+O as well as at w−3O. In the example, 10% semiannual amplitude variation on a 20 mHz peak daily systematic produced a 1 mHz peak contaminant at the upper frequency and 91% absolute mass bias despite the lower notch. Phase in this example was specified, not averaged. These are synthetic model tests, not hardware or dark-matter measurements.

The analytical variance check is sqrt(2) sigma / ||q||, where q is the fractional-mass regressor after projection off all nuisance columns. With the lower notch this schedule leaves 0.695 mHz RMS mass scale; a 1% random error goal would require about 0.093 mHz independent Gaussian centre noise per site even in the absence of further differential drift.

Earth motion: McCabe (2014), https://arxiv.org/abs/1312.1355. Cold-stream forward physics: Ling, Sikivie and Wick (2004), https://arxiv.org/abs/astro-ph/0405231.

## Credit and reuse

If you use this material, please credit Vlad-Andrei Pomirleanu and cite the [result](../../) and the specific file or revision you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../../../README.md#ledger)
