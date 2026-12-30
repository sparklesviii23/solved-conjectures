# Broad-spectrum two-site cold-dark-matter extension

THEOREM.md gives a global result for a reflectively symmetric class with solar gravity, with no assumption of a resolved narrow peak and no knowledge of the detailed velocity distribution. The theorem and the simulation are separate: the simulation measures performance of a fixed-waveform observer, not recovery with an unknown velocity distribution under finite sampling.

## Fixed-waveform benchmark
The same solar point-mass focusing law used for cold flows transports 432 upstream velocity components in an axisymmetric mixture; both model branches are included and density-weighted. Three speed and latitude classes and 48 azimuths are used. The same underlying local mixture is used at the two sites. Expected frequency powers assume a nominal 100 MHz line; input velocities and epochs yield a broad signal with approximately 14.36 Hz standard deviation at site A. Each spectrum is binned at 1 Hz and convolved with a symmetric 2 Hz Gaussian. The implementation checks kinetic energy conservation, agreement of numerical power centroids with analytic moments, and the reflection-based cancellation in the mean vector.

At each of 120 epochs compare two independent spectra at one site with one spectrum at each of two sites (same total spectra; both one-site reads share the one site's drift). The two sites are opposite longitudes at 45 degrees latitude, and observing times vary across the sidereal day and the year. Their differing positive, smooth frequency responses are applied before independent additive Gaussian noise in the power bins. Baseline correction divides by nominal response; for the drift stress test the actual response changes slightly after calibration. No data are from a receiver, and no coupling, SNR at achievable integration time, or blind search sensitivity is estimated.

Each verification score projects centroid time series off offset, linear drift and pure sidereal terms and then matches the known site-specific candidate template. A hypothetical instrumental broad feature of similar shape is already present in the nulls. The main null receives an unmonitored frequency shift common to both sites, partly aligned with the site-A candidate template, plus additional annual and differential daily components. This is a specified stress case, not a measured distribution of experimental backgrounds. The key positive result is immunity to this shared drift direction, not a claim that single-site searches are poor. A no-common-drift control uses separate thresholds and asks whether the comparison still matters without that particular disadvantage. A separate exact-mimic stress null shifts a nonastronomical spectrum to the exact candidate trajectory at both sites; the two simulated data distributions are then identical by construction. No level calibration based only on the ordinary null can control this exact mimic.

In each pipeline and declared noise scenario the decision cutoff is locked at the empirical upper 1% threshold using 2,400 null draws, then measured on independent groups of 1,200 draws. Response drift thresholds are kept at the values from the no-response-drift training draws. Wilson intervals are per group. The simulation uses a fixed waveform and preselected candidate, not a multiple-candidate search; the comparison is not against all possible single-detector analyses. A single instrument with an independent frequency reference or a mechanical/field veto is a different baseline.

## Replay
Requires NumPy and SciPy. Run OPENBLAS_NUM_THREADS=1 python broad.py. This regenerates model-summary.txt and results.csv. The noise and injection seed is 91321. Related prior work: Ling, Sikivie and Wick, https://arxiv.org/abs/astro-ph/0405231 and Lee et al., https://arxiv.org/abs/1308.1953 .

## Results in brief
With the declared common drift and response correction, both methods gave 12/1,200 false alarms on ordinary held-out nulls (1.0% each). Single-site acceptance of actual candidates was 149/1,200 (12.4%); two-site acceptance was 1,200/1,200. With no common drift both accepted 1,200/1,200 candidates at similar empirical false-alarm rates. In the exact-mimic stress case the two-site check also accepted 1,200/1,200 impostors. A perfect synthetic pass rate applies only to those specified draws, not hardware or arbitrary instrument backgrounds.

## Credit and reuse

If you use this material, please credit Vlad-Andrei Pomirleanu and cite the [result](../../) and the specific file or revision you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../../../README.md#ledger)
