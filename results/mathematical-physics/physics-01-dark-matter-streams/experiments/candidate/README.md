# Can the two-site method verify an independently specified candidate?

Protocol-blind synthetic line-centre test, not RF hardware, raw-spectrum recovery, or an astrophysical detection. The challenge contains 11,000 trials with 360 simultaneous pairs each, sites at opposite longitudes and latitude 45 degrees, one pair per sidereal day at varying sidereal times. The common candidate is a single tracked direct branch at fixed nominal rest frequency 100 MHz and a prespecified upstream flow (200 km/s, ecliptic longitude 25 degrees and latitude 40 degrees). The model uses a point Sun and Kepler orbit, and assumes the same geocentric stream at both sites. The cold-stream forward velocity is from Ling, Sikivie and Wick, https://arxiv.org/abs/astro-ph/0405231. The simulation injects the projected differential template into paired line centres, not complete candidate spectra.

## Frozen decision rule
Generate a candidate differential waveform from the known model. For each method, remove an offset, linear trend, and arbitrary pure sidereal sine/cosine. The two solar-day-notch variants also remove both quadratures at sidereal-minus-annual frequency. Pilot methods subtract the measured difference of the two pilot channels at nominal unit transfer. Assume 1 mHz independent science noise and 1 mHz independent pilot noise per site. Accept the given template only if its best-fit amplitude lies in [0.85, 1.15], the matched projection exceeds +3 nominal standard deviations, and the remaining residual chi-square does not exceed its 0.995 model quantile. No fitting of the upstream flow, mass, or detection thresholds is done on the challenge. These are acceptance rates against designed conditions, not the overall false-positive rate for candidates selected from a search, nor a detection rule for all same-mass streams.

## Findings
- Nominal pilot: accepted 99.5% of clean signals, 99.8% with randomly phased 20 mHz solar-day drift plus 10% semiannual amplitude changes, and 99.6% with pilot-visible drift deliberately identical to the template. With modest pilot transfer mismatch (0.5% mean gain error and 0.2 percentage points inter-site separation), accepted 99.6% of signals with matched drift.
- Nominal pilot falsely accepted 0/1,000 cases in each of the daily-only, monitored template-only, and modest mismatch monitored template-only nulls. Without the pilot, 993/1,000 of the nominal monitored template-only drifts passed; notching the dominant solar-day frequency without the pilot did not solve this constructed full-template alias.
- Pilot-blind template-only drift passed the pilot test 998/1,000 times. The whole predicted frequency waveform, not just the strongest component, is used for this adversarial null. The pilot-corrected test also failed outright (0/1,000 accepted) when a true candidate was combined with such unmonitored drift in the same direction, since the observed amplitude doubled. Unmonitored drift can also cancel a real signal if the sign is reversed.
- A deliberately tuned large inter-site transfer mismatch (~14.4 percentage points) with template-shaped common drift produced 992/1,000 false accepts after pilot correction, and none before. This is a constructed counterexample, not a realistic mismatch frequency estimate. The prior lower-noise mass-estimation benchmark already demonstrated smaller gain errors causing appreciable bias.
- A genuine line with the same mass but a deliberately different incoming velocity was rejected by the fixed-template check in all 1,000 trials. An independent mass estimate does not specify the whole waveform. Testing an unknown flow would require a separately constrained template bank with a new false-alarm calibration, and the paper should distinguish this from the present fixed-waveform result.

## Exact impossibility under unobserved drift
Take a possible true signal with template z. Compare (i) signal z and no extra differential error and (ii) no signal and unobserved differential drift z. In both worlds, the science channel at A receives +z/2, the science channel at B receives -z/2, and the pilots see zero of these additions. With the same other nuisances and noise laws, the joint distribution of all science and pilot samples is identical. Thus every rule has the same acceptance probability against these two worlds, regardless of sample count. This applies to the specified science-only drift class, not to drift bounded or independently observable through the actual RF chain. A credible hardware verification therefore requires demonstrating transfer and bounding the component of unmonitored drift along the candidate waveform with an out-of-loop reference, not just reducing noise in the pilot.

## Replay
Requires Python, NumPy, SciPy. Trial labels were shuffled and committed; a separate fit process received only the public arrays. The estimator and forward files were hashed before data generation, and the prediction file was hashed before the scoring process accessed labels. This is software protocol blinding, not independent external witnessing. Exact rows and hashes are intended for the software stack used to generate this bundle; floating-point outputs may vary across numerical platforms.

    export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
    D=$(mktemp -d)
    python challenge.py prepare "$D/public" "$D/private" rule-sha.txt --seed "$(cat revealed-seed.txt)"
    cmp "$D/public/commitment.json" commitment.json
    python challenge.py fit "$D/public" "$D/predictions.json" > "$D/prediction-sha.txt"
    cmp "$D/prediction-sha.txt" prediction-sha.txt
    python challenge.py score "$D/public" "$D/private" "$D/predictions.json" "$D/prediction-sha.txt" "$D/results.csv"
    cmp "$D/results.csv" results.csv

The anonymous arrays and truth are regenerable from the now-revealed seed and are not bundled. Rates use Wilson 95% intervals for each separate condition; 0/1,000 does not imply zero future false accepts.

## Credit and reuse

If you use this material, please credit Vlad-Andrei Pomirleanu and cite the [result](../../) and the specific file or revision you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../../../README.md#ledger)
