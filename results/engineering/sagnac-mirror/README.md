# Sagnac Mirror Ambiguity

A known bias reversal identifies signed rotation, backscatter and calibration in the scalar Adler phase model with unknown gain and offset. Under compact priors with a strict reversal margin and positive visibility, a fixed finite time grid gives an inverse whose error is linear in bounded readout noise.

[Paper (PDF)](paper.pdf) · [Editable manuscript](paper.md) · [Exact replay](replay.py) · [Noise illustration](replay_stability.py) · [Lean source](lean/SagnacMirror.lean)

The Lean source concerns supporting derivative and algebraic identities, not the full ODE recovery or stability theorem. It was **not kernel-checked** here. The synthetic noise replay illustrates the theorem but is not its proof. No hardware or priority claim is made.
