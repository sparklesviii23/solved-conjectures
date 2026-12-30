# Two software receivers: dual-tone baseband injection

No RF hardware was connected. This bench extends the earlier direct line-centre simulations by synthesizing both science and pilot tones in each site's **same complex baseband waveform**, with unknown starting phase, amplitude variation, independent additive complex noise and a simulated 12-bit ADC. The nominal offsets are -3 and +3 Hz (relative to an ideal nominal 100 MHz front end). At 16 samples/s each capture lasts 16 seconds. An individual epoch's offset is constant within a capture. The receiver digitally shifts each channel to baseband, low-pass filters and decimates, then estimates frequency from the unwrapped phase slope over the central 8 seconds. The forward differential candidate is fixed in advance, evaluated on an elliptic orbit with the direct solar-focusing branch of the model in Ling, Sikivie and Wick, https://arxiv.org/abs/astro-ph/0405231.

The streams in the drift-only nulls are **nonastronomical narrow lines already present at the chosen science frequency**. This does not simulate searching empty noise for a line. The benchmark does not include an RF generator, actual clock coupling, analogue filter behavior, receiver thermal dynamics, correlated environmental noise, weak or broadened spectral-line recovery, interference or cross-site timing errors. A simplified amplitude-stable narrow tone with high enough SNR for phase fitting is assumed.

## Blind scoring and exact confounds

A 12,000-capture calibration exercise used known injected offsets, separate from the challenge, to estimate the receiver frequency errors. Science and pilot RMS errors were 1.26 and 2.14 mHz per receiver, respectively, and the per-receiver science-minus-pilot error was 2.49 mHz. There were 8 challenge conditions with 60 randomized trials each and 360 paired captures per trial. The challenge labels and decision code were hashed before generating the data, the rule took only the recovered measurements and its fixed template, and decisions were hashed before grouping by label. This is internal protocol blinding, not independent witnessing or custody separation.

Nominal pilot correction accepted 59/60 candidates with seasonal daily drift versus 0/60 without correction; it also rejected 60/60 fakes when the drift that copied the candidate was visible in the pilot. In the constructed pilot-blind case it accepted 59/60 fakes. That limitation is exact before the ADC: an identical science frequency trajectory with the same amplitudes, noise and pilot inputs induces the same distribution of raw waveforms, so digitization and better estimation cannot disambiguate these two worlds. A second deliberate counterexample used unequal pilot transfer gains to turn common drift into a fake; naive unit-gain correction accepted 60/60 despite no candidate.

The separate gain_cal.py exercise estimates the pilot-to-science frequency transfer from independently known ±0.15 Hz injected frequency offsets (96 captures per receiver), and then scores fresh held-back candidate and leakage-only waveforms. It is an exploratory follow-up to the locked comparison, not a rerun of its blind scoring. Gain correction can fix a constant transfer mismatch that is independently excited and measured; it cannot fix a disturbance outside the measured transfer path. It rejected 60 of 60 gain-leakage fakes and accepted 60 of 60 held-back candidates with pilot-visible drift. See gain-training-results.csv for all 120 outcomes.

## Replay
Requires Python, NumPy and SciPy. The revealed seed is archived; full ADC streams are generated deterministically rather than bundled.

    OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 python receiver.py "$(cat seed.txt)"
    OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 python gain_cal.py

Check results.csv and the commitment/calibration/digest JSONs. ADC hashes refer to this software stack and can differ on another platform. The real next step is to inject through two physical receiver chains with an independent, out-of-loop frequency reference and repeat both the gain-training injections and the held-back science-only perturbations. Nothing here shows that a real pilot can observe every disturbance that matters.

## Credit and reuse

If you use this material, please credit Vlad-Andrei Pomirleanu and cite the [result](../../) and the specific file or revision you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../../../README.md#ledger)
