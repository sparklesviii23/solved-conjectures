# Can a 1% wrong mass hide in the two-site inverse experiment?

This is a finite adversarial test of the direct cold-stream branch of the [solar point-mass model](https://arxiv.org/abs/astro-ph/0405231), with an elliptic Kepler orbit (eccentricity 0.0167), opposite-longitude sites at latitude 45°, and nominal rest frequency 100 MHz. Both sites observe the same already-resolved line, evaluated at the geocentre for its heliocentric stream velocity. No hardware or astrophysical detections are involved.

## Replay
Requires Python, NumPy and SciPy. Run:
    
    OPENBLAS_NUM_THREADS=1 python profile.py
    OPENBLAS_NUM_THREADS=1 python offgrid.py
    python summary.py

The first script tries 128 true streams (four speeds, four ecliptic longitudes, eight latitudes from ±4° to ±85°), two forced rest frequencies exactly ±1%, five matched sample schedules (360 epoch pairs each), and two differential drift models. In every case the rival can try either hemisphere and change speed, incoming longitude and latitude. The constrained speed range is 80–500 km/s and ecliptic latitude has magnitude at least 3° to exclude the singular caustic. Rival search uses an initial 1008-point grid ranked by residual, three starts per hemisphere and a start at the true velocity, then nonlinear local least-squares. The follow-up jointly moves the two streams off grid using 16 seeds per schedule and model. A found rival is a constructive upper bound on separation, not a certified lower bound on the worst-case separation of a schedule. This does not conclude that the numerically best-scoring schedule is globally optimal. The fitted nuisance coefficients themselves are free; the residual drift after fitting them is analyzed separately.

Standard nuisance: arbitrary differential offset, linear trend, plus both pure-sidereal quadratures. Alternative model also fits the two ordinary solar-day quadratures (frequency sidereal minus annual in the model). Arbitrary drift shared by both sites cancels identically. The compact schedule is specifically the first 90 sidereal days from the chosen perihelion phase, not all possible 90-day windows. The balanced schedule staggers the time of day across four sidereal phases over consecutive days.

## Exact meaning of the residual
Let P be orthogonal projection off the specified differential drift columns. Let z_a and z_b be the two raw no-drift mean predictions. The optimized face-off uses d = P(z_b-z_a); the difference P(z_b-z_a) has sample RMS D. Under each hypothesis allow a residual differential drift of bounded sample RMS B. Their possible projected means overlap if and only if D <= 2B, by the triangle inequality and the midpoint witness ±d/2. This is a sharp pairwise deterministic result, not an assumption about how often nature chooses an aligned drift. If only the wrong hypothesis may have residual drift and the true one is known clean, the required budget is D instead of D/2.

With no additional drift and independent 1 mHz Gaussian line-centre noise at each site, the known-mean, equal-prior misclassification probability for this specific pair is exactly Phi(-sqrt(N) D / (2 sqrt(2) sigma)). Projection removes the fitted nuisance columns and the model difference lies in its image. This is an optimistic testing benchmark because it assumes the two competing means are already specified. With a bounded residual drift allowed under both hypotheses, the least favorable pairwise separation is max(0,D-2B), so adding readings cannot overcome overlap if the bound is on persistent template-aligned drift. Models with temporal correlations, uncertain frequency scales, branching or line misidentification, source variability, or finite width require separate validation.

## Reading the schedule comparison
The representative full-year randomized-time schedule keeps a 0.104 mHz RMS footprint for the hardest rival found when the solar-day component is protected by calibration rather than fitted away. The balanced four-phase schedule gives 0.108 mHz for the corresponding hardest numerical witness, effectively similar at this resolution. With independent 1 mHz site errors, those pairs alone have around 24% equal-prior classification error even before any unmodeled drift. A worst-aligned drift budget of about 0.052 mHz per hypothesis produces exact overlap for the randomized schedule's witness.

Once both solar-day quadratures are free, the same full-year randomized-time design has a near-polar rival on the opposite side of the orbital plane whose RMS footprint is about 0.000069 mHz (0.069 microhertz). This does not contradict noiseless identifiability for continuous observations: the footprint is nonzero, but it is too small to resolve at the simulated noise scale. Avoid interpreting the finite search's witness as a universal guarantee on every direction. For an observer with an external mass estimate, prefer the differential signal as a consistency test; if the goal is percent-level differential mass discrimination over the sampled domain, independent calibration of the daily response is better supported by these tests than fitting it away.

## Credit and reuse

If you use this material, please credit Vlad-Andrei Pomirleanu and cite the [result](../../) and the specific file or revision you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../../../README.md#ledger)
