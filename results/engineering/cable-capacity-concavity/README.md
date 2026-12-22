# Is submarine cable capacity a concave function of launch power?

**Status: partial.** This entry examines a conjecture of [Cho et al. (2020)](https://arxiv.org/abs/2002.09297v1) in a simplified model. In that model, the conjecture is true for flat gain. It is false in general when the gain is uneven. The measured cable link of the source paper is not modelled, so this entry does not refute the results for that link.

- [Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex)
- [Problem statement](problem.md) · [Full proofs](PROOF.md)
- [Research record, with failed attempts](notes/research-record.md)

## The question

A submarine cable carries many channels, each on its own light frequency. Amplifiers along the cable have a limited power supply. The operator must divide the available power between the channels.

The capacity is the total data rate that the channels can carry. A computer can search for the best division of power. The search is safe if capacity is a **concave** function: a surface with one hill and no separate lower peaks. On such a surface, every local peak is the highest peak.

Cho et al. started a search from many different points. The searches ended at almost the same capacity. The authors therefore conjectured that the capacity surface is concave.

## Results

| Case | Result | Evidence |
|---|---|---|
| Every bin has the same gain | Capacity is concave | Written proof |
| Uneven gain, power in linear units | Capacity is not concave in general | Exact counterexamples: 2 channels, and 40 channels over 12 spans |
| Uneven gain, power in dB | Capacity is concave where each SNR is above an explicit threshold | Written proof (Theorems A and B) |
| 12 test links with source-like parameters | The computed best profile is inside the region of Theorem B | Floating-point computation |

The third result is a possible reason for the behavior that the authors saw. Inside the region, there is at most one peak. The proof does not exclude other peaks outside the region.

![Capacity minus the straight chord between two launch profiles. The flat-gain curve is above zero. The curve for a 1.5 dB gain peak goes below zero.](figure.png)

*A concave function is never below its chord, so its curve is never below zero in this figure. The 40-channel curve with a 1.5 dB gain peak goes below zero. The conjecture therefore fails for that example.*

## Why uneven gain breaks concavity

Each amplifier keeps its total output power constant. A channel with high gain takes a larger share after each span. The other channels then get less power, and their SNR falls.

This loss is steep at first and then slow. A curve with that shape bends upward. For some power divisions, the upward bend is stronger than the downward bend of the logarithm. The paper shows this with numbers for two channels.

## Model and limits

- Amplifiers have constant total output power. Noise from each amplifier is included, also in empty bins.
- **The gain shape is fixed.** In a real amplifier, the gain shape changes with the load.
- Kerr nonlinearity and Raman tilt are not included.
- The gain profiles are smooth test shapes. They are not measured data.
- It is not known whether there is only one peak over all power divisions.
- For a gain peak or tilt of 0.75 dB or less, sampling found no failure of concavity. Sampling is not a proof.
- No proof assistant, referee or other outside reader has checked the proofs.

## Prior work

[Perin et al.](https://arxiv.org/abs/1803.07905v3) already state that a more detailed form of this problem is not convex. The idea of non-convexity is therefore not new. A search of GitHub, Zenodo, arXiv and the web on 22 December 2026 found no earlier counterexample or dB-region theorem for the model used here. Some related papers were not available in full text. [Section 8 of the paper](paper.pdf) lists them. No priority is claimed.

## Replay

The exact counterexamples need Python 3 only:

```bash
python3 verify.py
```

All checks need `numpy` and `scipy`, and take less than one minute:

```bash
bash verify.sh
```

`figure.py` draws the figure and also needs `matplotlib`. The recorded output and file hashes are in [verification.txt](verification.txt).

| File | Contents |
|---|---|
| `verify.py` | Exact counterexamples, and random tests of the theorems with `--numeric` |
| `link_table.py`, `link_table.txt` | The 12 test links and their results |
| `sample_curvature.py` | Curvature samples for tilts and peaks from 0 to 2 dB |
| `figure.py`, `figure.png`, `figure.pdf` | The figure |
| `meta.json` | Catalog data |
