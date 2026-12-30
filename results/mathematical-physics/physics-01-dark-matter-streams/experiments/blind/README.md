# Blind paired-receiver pilot calibration stress test

This is a **software-only synthetic line-centre experiment**, not a radio-frequency injection, an instrument forecast, or a dark-matter observation. It tests the prospect of subtracting an independent pilot estimate of additive receiver drift. It does not model raw spectra, line extraction, frequency-scale errors, receiver response nonlinearities, correlated science/pilot noise or a changing astronomical stream.

## Design

Two 45° latitude receivers at opposite longitudes observed the same one simulated line. There were 360 paired samples at varied sidereal phases per trial. The 2,816 trials span 11 conditions with 256 independent trials per condition. The hidden rest frequency was uniform between 60 and 140 MHz, with an unknown constant solar-frame stream velocity. The simulator used the quadratic kinetic model separately at each site and injected 1 mHz RMS independent white science noise per site. Each site observed a common 100 mHz RMS disturbance aligned with the mass-sensitive template, an additional common sidereal disturbance and one half of the prescribed differential disturbance with opposite signs between sites. The differential contamination was deliberately not benign: 80–100% of its RMS lay along the mass template, with randomized sign. Each site also had nuisance constant and linear science offsets. Pilot noise was independent, and the gains transferring drift into the pilot and science channels could differ. The blinded analyst subtracted the difference of pilot estimates assuming unit nominal gain, then removed offsets, trends and pure sidereal terms.

Raw differential fitting had 136.8% relative RMSE at 20 mHz differential drift in the 1 mHz pilot, zero transfer error case. This fell to **0.862%** with pilot subtraction; **79.3%** of trials were within 1%. At 0.1 mHz pilot noise it was **0.594%**, and at 3 mHz it was **1.813%**, assuming equal unit transfer. At 1 mHz pilot noise, a **0.5%** equal gain error produced **0.963%** RMSE; a **1.0%** equal gain error produced **1.591%**. A **0.1% half-difference of site gains** (0.2 percentage point separation) instead produced **1.692%** despite no mean gain error. Thus 1% RMS performance is conditional on reliable relative transfer, not guaranteed by stable pilot frequency alone. These are unconstrained least-squares point estimates; adversarial raw drift can be larger than the signal and even give an unphysical negative estimate. An RMSE below 1% is distinct from a high-probability guarantee.

## Why relative gain matters

Write the site drifts as u_A = c + d/2 and u_B = c - d/2, with common drift c and differential drift d. The pilot tracks these with multiplicative gains 1+g_A and 1+g_B. Let gbar = (g_A+g_B)/2 and dg = (g_A-g_B)/2. Pilot subtraction leaves -gbar*d - 2*dg*c, plus readout noise. Its dot product with the residual mass template q, divided by q's squared norm, is mass bias. Pilot mismatch can therefore introduce common-mode contamination that raw paired differencing rejected. A 1% systematic target at nominal 100 MHz, for template 14.4 mHz RMS, demands an aligned residual below about 0.144 mHz. With an aligned 100 mHz common disturbance and zero mean gain error, the half-difference must stay below **0.072%** (0.144 percentage point total separation); this tightens at lower rest frequency or when another contribution consumes part of the budget. Two independent science plus two independent pilot noises add in variance.

## Hardware follow-up protocol (not performed)

1. Feed a synthetic narrow RF signal through both actual receiver chains, not straight into their post-processed line-centre tables. Independently introduce shared and differential drift while a separately referenced, out-of-loop counter records the true injected frequencies. Avoid a pilot/reference topology that shares the unmonitored error the test is meant to expose.
2. Timestamp matched acquisition windows against a traceable common timebase; bound skew and test missing or asynchronous epochs separately. Record raw spectra, pilot estimates, timebase logs and temperature; run blind line fitting after locking a reduction script.
3. Characterize pilot-to-science transfer, including relative gain, phase lag and dependence on frequency and temperature, using independent training injections. Reserve held-back drift waveforms including solar-day, annual sidebands and deliberately mass-aligned common and differential terms. Keep held-back truth private until signed analysis outputs are frozen.
4. Preregister metrics separately: residual template-aligned drift below 0.144 mHz RMS for a 1% systematic budget at the nominal 100 MHz example; paired-line mass RMSE below 1% in matched holdouts; and separately a fraction-within-1% criterion and an uncertainty estimate. The simulation's approximately 79% within 1% with a 1 mHz pilot is not a 95% guarantee. Report all failures and confidence limits, and use out-of-loop data to establish absolute drift cancellation independently of self-consistent pilot readout.

## Audit and replay

The prepare stage uses a secret random seed unless given one for replay. It writes anonymous observation arrays plus a truth-hash commitment to the public folder, and shuffled labels plus seed to a separate private folder. The fit stage receives only the public folder and has no path to labels, seed, scenario membership or gains. It reports the SHA-256 of frozen predictions. The score stage requires the previously printed prediction digest and verifies that digest and commitments before reading hidden answers. This is protocol blinding, not independently witnessed or a holdout from human estimator tuning. The estimator was fixed to raw versus unit-gain subtraction before scoring. Seed published now; raw observation arrays and predictions are regenerated rather than bundled.

    export OPENBLAS_NUM_THREADS=1
    D=$(mktemp -d)
    python challenge.py prepare "$D/public" "$D/private" --seed "$(cat revealed-seed.txt)"
    python challenge.py fit "$D/public" "$D/pred.json"
    python challenge.py score "$D/public" "$D/private" "$D/pred.json" "$D/replica.csv" "$(awk '{print $NF}' prediction-sha.txt)"
    cmp results.csv "$D/replica.csv"

Digests reflect the exact archived Python/NumPy/BLAS numerical outputs and can differ on other platforms; compare numerical results using the fresh replica prediction digest if a replay uses a different floating-point runtime. For a new blind challenge omit --seed and retain the new fit digest before revealing. No raw RF spectra or simulated spectral arrays are in the artifact; its numerical input is synthetic tracked line centres only.

## Credit and reuse

If you use this material, please credit Vlad-Andrei Pomirleanu and cite the [result](../../) and the specific file or revision you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../../../README.md#ledger)
