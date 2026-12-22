# Problem: concavity of submarine cable capacity

**Source.** J. Cho, S. Chandrasekhar, E. Sula, S. Olsson, E. Burrows, G. Raybon, R. Ryf, N. Fontaine, J.-C. Antona, S. Grubb, P. Winzer, A. Chraplyvy, *Supply-Power-Constrained Cable Capacity Maximization Using Multi-Layer Neural Networks*, Journal of Lightwave Technology (2020), [doi:10.1109/jlt.2020.2977569](https://doi.org/10.1109/jlt.2020.2977569), [arXiv:2002.09297v1](https://arxiv.org/abs/2002.09297v1).

**Location.** The abstract. The authors "conjecture that the capacity surface is a concave function of the transmit signal power distribution". The body of the paper is more careful. It calls the surface nearly concave within the experimental conditions.

## Statement examined here

Fix integers $`K\ge 2`$ (channels) and $`N\ge 1`$ (spans). Fix a gain $`a_b>0`$ for each frequency bin $`b`$, and a noise ratio $`c>0`$. Channels use $`K`$ of the bins. The other bins carry noise only.

Each amplifier has the same constant total output power. The launch profile $`p`$ gives the share of that power in each channel, so $`p_k\ge 0`$ and $`\sum_k p_k=1`$. Section 1 of [PROOF.md](PROOF.md) defines $`\mathrm{SNR}_k(p)`$ after $`N`$ spans.

> Is $`C(p)=\sum_k\log_2(1+\mathrm{SNR}_k(p))`$ concave in $`p`$, for all $`K`$, $`N`$, $`a`$ and $`c`$?

The source uses concavity to explain why a search always finds the same maximum. A second question is therefore also examined:

> Can $`C`$ have a strict local maximum that is not a global maximum?

## Scope

- The main theorems use a fixed gain shape $`a`$. A second model lets the gain shape change with the channel load.
- The model has no Kerr nonlinearity and no Raman tilt.
- The source does not state this exact model. Its experiment used a measured link and a neural network. The measured link is not modelled here.
