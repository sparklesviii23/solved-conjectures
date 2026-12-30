# Is submarine cable capacity a concave function of launch power?

**Status: disproved as a general statement, with a proved range where its practical consequence is true.** This entry examines a conjecture of [Cho et al. (2020)](https://arxiv.org/abs/2002.09297v1) for chains of amplifiers with constant output power. Capacity can have false peaks, also when the gain shape changes with the load. If the gain is sufficiently even, there is exactly one peak. The measured link of the source paper is not modelled, because no numerical gain data for it were found. This entry therefore does not refute the results for that link.

- [Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex)
- [Problem statement](problem.md) · [Full proofs](PROOF.md)
- [Research record, with failed attempts](notes/research-record.md)

## The question

A submarine cable carries many channels, each on its own light frequency. Amplifiers along the cable have a limited power supply. The operator must divide the available power between the channels.

The capacity is the total data rate that the channels can carry. A computer can search for the best division of power. The search is safe if capacity is a **concave** function: a surface with one hill and no separate lower peaks. On such a surface, every local peak is the highest peak.

Cho et al. started a search from many different points. The searches ended at almost the same capacity. The authors therefore conjectured that the capacity surface is concave.

## Results

| Question | Answer | Evidence |
|---|---|---|
| Is capacity concave when all gains are equal? | Yes. For a given link, this stays true for sufficiently small unevenness | Written proof |
| Is capacity concave for uneven gain? | Not in general | Exact counterexamples with 2 and 40 channels |
| Can a search stop at a false peak? | Yes. For any unevenness in a simple family, some long links have a false peak (Theorem D) | Written proof and exact examples |
| Does this also occur when the gain shape depends on the load? | Yes, in four 40-channel examples | Computer-assisted proof with interval arithmetic |
| When is there exactly one peak? | When an explicit test on the link is satisfied (Theorem C) | Written proof |
| Does a 12-span link close to that of the source satisfy the test? | Yes, for the two test shapes with 0.5, 1.0 and 1.3 dB per amplifier | Exact fractions |

The last two results give a possible reason for the convergence that the authors saw.

## The false peak

Put all power in the channel with the highest gain. At each amplifier, the other channels lose some power relative to this channel. After many spans, a small signal in another channel is below the noise. A small transfer of power to that channel therefore gives almost nothing, and it harms the strong channel. Each small step makes the capacity smaller, so a search stops there.

A large step can be much better. These examples have 40 channels:

| Spans | Extra gain of one channel, per amplifier | Capacity at the false peak | Capacity with equal power in the other channels |
|---:|---:|---:|---:|
| 12 | 5 dB | 10.92 bits | 154.21 bits |
| 50 | 1 dB | 8.85 bits | 94.48 bits |
| 100 | 0.5 dB | 7.83 bits | 46.85 bits |

For 12 spans, the gain step is larger than the 2.5 dB excursion that the source reports. For long links, a small uncorrected gain difference is sufficient.

## Failure of concavity

![Capacity minus the straight chord between two launch profiles. The flat-gain curve is above zero. The curve for a 1.5 dB gain peak goes below zero.](figure.png)

*A concave function is never below its chord, so its curve is never below zero in this figure. The 40-channel curve with a 1.5 dB gain peak goes below zero. The conjecture therefore fails for that example.*

## Why uneven gain breaks concavity

Each amplifier keeps its total output power constant. A channel with high gain takes a larger share after each span. The other channels then get less power, and their SNR falls.

This loss is steep at first and then slow. A curve with that shape bends upward. For some power divisions, the upward bend is stronger than the downward bend of the logarithm. The paper shows this with numbers for two channels.

## Model and limits

- Amplifiers have constant total output power. A model with constant pump power was not studied.
- Noise from each amplifier is included, also in empty bins. Kerr nonlinearity and Raman tilt are not included.
- Theorems A to D use a fixed gain shape. The load-dependent result is a set of certified examples, not a general theorem.
- The gain profiles are test shapes. They are not measured data.
- Between the range of Theorem C and the range of the false peaks, the number of peaks is not known.
- No proof assistant, referee or other outside reader has checked the proofs.

## Prior work

[Perin et al.](https://arxiv.org/abs/1803.07905v3) already state that a more detailed form of this problem is not convex. The idea of non-convexity is therefore not new. A search of GitHub, Zenodo, arXiv and the web on 22 December 2026 found no earlier solution. Some related papers were not available in full text. The section "Prior work" of the [paper](paper.pdf) lists them. No priority is claimed.

## Replay

The exact counterexamples need Python 3 only:

```bash
python3 verify.py
python3 verify_peaks.py
```

All checks need `numpy`, `scipy` and `python-flint`, and take less than one minute:

```bash
bash verify.sh
```

`figure.py` draws the figure and also needs `matplotlib`. The recorded output and file hashes are in [verification.txt](verification.txt).

| File | Contents |
|---|---|
| `verify.py` | Exact counterexamples, and random tests of the theorems with `--numeric` |
| `verify_peaks.py` | False peaks and the one-peak test, with exact fractions; load-dependent examples with interval arithmetic (`--all`) |
| `scans.py`, `scans.txt` | Exploratory floating-point scans, and their output |
| `link_table.py`, `link_table.txt` | The 12 test links and their results |
| `sample_curvature.py` | Curvature samples for tilts and peaks from 0 to 2 dB |
| `figure.py`, `figure.png`, `figure.pdf` | The figure |
| `meta.json` | Catalog data |

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
